#!/usr/bin/env python3
import requests
import json
import html
import sys
import argparse
import logging
import re
import time
from urllib.parse import quote, urljoin
from bs4 import BeautifulSoup
from config import SPRINGER_API_URL, OOS_API_URL, USER_AGENT, SPRING_MAPPING, OOS_MAPPING, DEVICE_METADATA
from ou_history import OU_NA_DEVICE_IDS, get_latest_package

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger(__name__)

def requests_get_with_retry(url, retries=3, delay=10, timeout=30,
                            params=None):
    """
    Helper to perform requests.get with retries.
    """
    last_exception = None
    for i in range(retries):
        try:
            response = requests.get(
                url, headers={'User-Agent': USER_AGENT}, timeout=timeout,
                params=params)
            response.raise_for_status()
            return response
        except Exception as e:
            last_exception = e
            if i < retries - 1:
                logger.warning(f"Request failed: {e}. Retrying in {delay} seconds... ({i+1}/{retries})")
                time.sleep(delay)

    # If we get here, all retries failed
    raise last_exception


def get_from_oos_v2(device_id: str, region: str,
                    target_version: str = None) -> dict:
    """Fetch fresh firmware URL/MD5/seed from the OOS v2 gateway."""
    base = OOS_API_URL.rstrip("/")
    if base.endswith("/api"):
        base = base[:-4]
    url_endpoint = (
        f"{base}/api/v2/firmware/{quote(str(device_id), safe='')}/"
        f"{quote(str(region), safe='')}"
    )
    params = {"version": target_version} if target_version else None
    try:
        resp = requests_get_with_retry(
            url_endpoint, params=params, timeout=90)
        data = resp.json()
        if not isinstance(data, dict) or not data.get("url"):
            logger.warning(f"OOS v2 firmware returned no URL: {data}")
            return None
        return {
            "url": data["url"],
            "version": data.get("version") or target_version,
            "md5": data.get("md5") or data.get("md5sum"),
            "ota_version": (data.get("ota_version")
                            or data.get("ota_version_number")),
        }
    except Exception as e:
        logger.warning(f"OOS v2 firmware failed or not found: {e}")
        return None

def get_from_oos_api(device_id: str, region: str) -> dict:
    """
    Fetch latest firmware URL, version and MD5 from oosdownloader service.
    Uses /info endpoint to get full metadata.
    """
    mapped_id = OOS_MAPPING.get(device_id, f"oneplus_{device_id}")
    
    # Determine brand
    brand = "oneplus"
    if mapped_id.startswith("oppo_") or mapped_id.startswith("find_"):
         brand = "oppo"

    logger.info(f"Checking OOS API for {mapped_id} ({region})...")
    
    # Endpoint: /api/<brand>/<device_name>/<region>/<type>/info
    # Type is usually "full"
    url_endpoint = f"{OOS_API_URL}/{brand}/{mapped_id}/{region}/full/info"
    
    try:
        resp = requests_get_with_retry(url_endpoint)
        data = resp.json()
        
        if "download_url" in data and data["download_url"]:
             return {
                "url": data["download_url"],
                "version": data.get("version_number", "Unknown"),
                "md5": data.get("md5sum"),
                "ota_version": (data.get("ota_version_number")
                                or data.get("ota_version")),
            }
        else:
             logger.warning(f"OOS API returned no URL: {data}")
             return None
             
    except Exception as e:
        logger.warning(f"OOS API failed or not found: {e}")
        return None


def get_from_ou_latest(device_id: str, region: str) -> dict:
    """Fetch the newest North America package from the OU incremental channel."""
    if region.upper() != "NA":
        return None
    ou_device_id = OU_NA_DEVICE_IDS.get(device_id)
    if not ou_device_id:
        return None

    logger.info(f"Checking OU latest package for {device_id} NA (id {ou_device_id})...")
    package = get_latest_package(ou_device_id)
    if not package:
        return None
    return {
        "url": package["url"],
        "version": package["version"],
        "md5": package.get("md5"),
    }


def get_springer_versions(device_id: str, region: str, session=None) -> list:
    """
    Fetches available versions for a device/region from roms.danielspringer.at
    """
    headers = {
        'User-Agent': USER_AGENT,
    }
    
    if not session:
        session = requests.Session()
    
    # Map input device ID to website's expected name via OOS_MAPPING (snake_case)
    key = OOS_MAPPING.get(device_id, f"oneplus_{device_id}")
    
    mapped_name = SPRING_MAPPING.get(key)
    if not mapped_name:
         mapped_name = f"OP {device_id}"

    if key in SPRING_MAPPING:
        mapped_name = SPRING_MAPPING[key]
    
    response = None
    last_ex = None
    for attempt in range(10):
        try:
            response = session.get(SPRINGER_API_URL, headers=headers, timeout=15)
            response.raise_for_status()
            break
        except Exception as e:
            last_ex = e
            if attempt < 9:
                logger.warning(f"Error fetching page (attempt {attempt+1}/10): {e}. Retrying in 10s...")
                time.sleep(10)
    else:
        logger.error(f"Failed fetching page after 10 attempts: {last_ex}")
        return None

    soup = BeautifulSoup(response.text, 'html.parser')
    device_select = soup.find('select', {'id': 'device'})
    if not device_select:
        logger.error("Could not find device select element")
        return None

    devices_json = device_select.get('data-devices')
    if not devices_json:
        logger.error("Could not find data-devices attribute")
        return None

    devices_data = json.loads(html.unescape(devices_json))
    
    # Device name resolution
    device_name = mapped_name
    if device_name not in devices_data:
        # Try stricter fuzzy match
        found = False
        for d in devices_data:
            if device_name.upper() == d.upper() or d.upper().startswith(device_name.upper() + " "):
                device_name = d
                found = True
                break
        if not found:
            logger.error(f"Device {device_name} not found in available data")
            return None

    if region not in devices_data[device_name]:
        logger.error(f"Region {region} not found for {device_name}")
        return None

    versions = devices_data[device_name][region]
    filtered = filter_versions_by_model(versions, device_id, region)
    if filtered is versions:
        return versions, device_name
    return _FilteredVersions(filtered, versions), device_name


class _FilteredVersions(list):
    """Model-filtered view that remembers the original Springer listing.

    Springer's POST expects ``version_index`` into the *unfiltered*
    listing. Posting the index from the filtered list picked the sibling
    model's package (e.g. Find N6 CN PLP110 label with a PLP120 package).
    """

    def __init__(self, items, all_versions):
        super().__init__(items)
        self.all_versions = list(all_versions)


def filter_versions_by_model(versions, device_id, region):
    """Keep only versions for this device's model in the region.

    Springer sometimes mixes sibling models in one listing (e.g. Find X9
    Ultra CN contains both PMA110 and Satellite PMA120 builds). When the
    version strings carry a model prefix, drop the other model's builds.
    Listings without model prefixes are returned unchanged.
    """
    model = DEVICE_METADATA.get(device_id, {}).get("models", {}).get(region)
    if not model:
        return versions
    prefix = f"{model}_"
    filtered = [v for v in versions if str(v).startswith(prefix)]
    return filtered if filtered else versions

def resolve_springer_json_url(soup, session, headers):
    """Resolve the download URL via Springer's resolve_json endpoint.

    Older builds are marked manual-only: resultBox has an empty
    data-url, no package form, and the page JS prepares the link on
    demand by POSTing the resultBox data-ota-key/data-csrf as
    multipart form data to ota_action=resolve_json.
    """
    result_div = soup.find('div', {'id': 'resultBox'})
    if not result_div:
        return None
    ota_key = result_div.get('data-ota-key')
    csrf = result_div.get('data-csrf')
    if not ota_key or not csrf:
        return None

    action = urljoin(
        SPRINGER_API_URL,
        '/index.php?view=ota&ota_action=resolve_json',
    )
    # Multipart body like the page's FormData; drop the urlencoded
    # Content-Type so requests sets the multipart boundary itself.
    json_headers = {
        k: v for k, v in headers.items()
        if k.lower() != 'content-type'
    }
    last_ex = None
    for attempt in range(10):
        try:
            response = session.post(
                action,
                files={'k': (None, ota_key), 'csrf': (None, csrf)},
                headers=json_headers,
                timeout=30,
            )
            response.raise_for_status()
            payload = response.json()
            if payload.get('ok') and payload.get('url'):
                return html.unescape(payload['url'])
            logger.error(f"resolve_json returned no URL: {payload}")
            return None
        except Exception as e:
            last_ex = e
            if attempt < 9:
                logger.warning(
                    f"resolve_json failed (attempt {attempt+1}/10): {e}. "
                    "Retrying in 10s..."
                )
                time.sleep(10)

    logger.error(f"resolve_json failed after 10 attempts: {last_ex}")
    return None


def resolve_springer_package_url(soup, session, headers):
    """
    Resolve the signed download URL from Springer's lazy package form.

    Springer no longer always puts the URL in the resultBox's data-url
    attribute. When the link has not been cached yet, the page contains a
    form that must be submitted to obtain a 303 redirect to the CDN URL.
    Manual-only older builds have no form; those go through
    resolve_json instead.
    """
    form = soup.find('form', {'id': 'otaPackageForm'})
    if not form:
        return resolve_springer_json_url(soup, session, headers)

    action = urljoin(SPRINGER_API_URL, html.unescape(form.get('action') or SPRINGER_API_URL))
    payload = {}
    for input_tag in form.find_all('input'):
        name = input_tag.get('name')
        if name:
            payload[name] = input_tag.get('value', '')

    last_ex = None
    for attempt in range(10):
        try:
            response = session.post(
                action,
                data=payload,
                headers=headers,
                timeout=15,
                allow_redirects=False,
            )
            response.raise_for_status()

            if response.is_redirect:
                location = response.headers.get('Location')
                if location:
                    return html.unescape(location)

            # Fallback for responses that contain the result page directly.
            result_soup = BeautifulSoup(response.text, 'html.parser')
            result_div = result_soup.find('div', {'id': 'resultBox'})
            if result_div and result_div.get('data-url'):
                return html.unescape(result_div.get('data-url'))

            logger.error("Package form returned no redirect or download URL")
            return None
        except Exception as e:
            last_ex = e
            if attempt < 9:
                logger.warning(
                    f"Package form submission failed (attempt {attempt+1}/10): {e}. "
                    "Retrying in 10s..."
                )
                time.sleep(10)

    logger.error(f"Package form submission failed after 10 attempts: {last_ex}")
    return None


def parse_springer_package_details(page_html: str) -> dict:
    """Extract MD5 and internal OTA build (seed) from Springer's result page.

    The POST response that resolves the download URL already contains an
    ``ota-package-details`` block with both values, so no extra request
    to the build page is needed.
    """
    details = {"md5": None, "ota_version": None}
    md5_match = re.search(
        r"<dt>\s*MD5\s*</dt>\s*<dd>\s*<code>([0-9a-fA-F]{32})</code>",
        page_html,
    )
    if md5_match:
        details["md5"] = md5_match.group(1).lower()
    build_match = re.search(
        r"<dt>\s*OTA build\s*</dt>\s*<dd>\s*<code>([^<]+)</code>",
        page_html,
    )
    if build_match:
        details["ota_version"] = html.unescape(build_match.group(1)).strip()
    return details


def get_signed_url_springer(device_id: str, region: str, target_version: str = None) -> dict:
    """
    Fetches a signed download URL from roms.danielspringer.at
    Returns dict with 'url' and 'version' (if known).
    """
    headers = {
        'User-Agent': USER_AGENT,
    }
    
    session = requests.Session()
    
    res = get_springer_versions(device_id, region, session)
    if not res:
        return None
    versions, device_name = res
    all_versions = getattr(versions, 'all_versions', versions)

    if target_version:
        # Find index for target version in the model-filtered view.
        found_idx = -1
        for i, v in enumerate(versions):
            if target_version in v:
                found_idx = i
                break

        if found_idx == -1:
            logger.error(f"Version {target_version} not found for {device_name} {region}")
            return None
    else:
        found_idx = 0

    found_version_name = versions[found_idx]
    # POST the index in the full Springer listing, not the filtered one.
    if found_version_name in all_versions:
        version_index = str(all_versions.index(found_version_name))
    else:
        version_index = str(found_idx)

    form_data = {
        'device': device_name,
        'region': region,
        'version_index': version_index,
    }
    
    post_headers = headers.copy()
    post_headers.update({
        'Content-Type': 'application/x-www-form-urlencoded',
        'Referer': SPRINGER_API_URL,
    })
    
    response = None
    last_ex = None
    for attempt in range(10):
        try:
            response = session.post(SPRINGER_API_URL, data=form_data, headers=post_headers, timeout=15)
            response.raise_for_status()
            break
        except Exception as e:
            last_ex = e
            if attempt < 9:
                logger.warning(f"Form submission failed (attempt {attempt+1}/10): {e}. Retrying in 10s...")
                time.sleep(10)
    else:
        logger.error(f"Form submission failed after 10 attempts: {last_ex}")
        return None
        
    soup = BeautifulSoup(response.text, 'html.parser')
    result_div = soup.find('div', {'id': 'resultBox'})
    
    download_url = None
    if result_div and result_div.get('data-url'):
        download_url = html.unescape(result_div.get('data-url'))
    else:
        download_url = resolve_springer_package_url(soup, session, post_headers)

    if download_url:
        details = parse_springer_package_details(response.text)
        return {
            "url": download_url,
            "version": found_version_name,
            "md5": details["md5"],
            "ota_version": details["ota_version"],
        }
    else:
        logger.error("No download URL found in the response")
        return None

def fetch_springer_details(device_id: str, region: str, target_version: str):
    """Return MD5/OTA build for a Springer version, even if its
    download URL is gone (dead CDN link). Seed backfill only needs
    the package-details block, not the package itself."""
    headers = {'User-Agent': USER_AGENT}
    session = requests.Session()
    res = get_springer_versions(device_id, region, session)
    if not res:
        return None
    versions, device_name = res
    all_versions = getattr(versions, 'all_versions', versions)
    found_idx = next((i for i, v in enumerate(versions) if target_version in v), -1)
    if found_idx == -1:
        return None
    found_version = versions[found_idx]
    original_idx = (all_versions.index(found_version)
                    if found_version in all_versions else found_idx)
    response = session.post(
        SPRINGER_API_URL,
        data={'device': device_name, 'region': region,
              'version_index': str(original_idx)},
        headers={**headers, 'Content-Type': 'application/x-www-form-urlencoded',
                 'Referer': SPRINGER_API_URL},
        timeout=15,
    )
    response.raise_for_status()
    details = parse_springer_package_details(response.text)
    details['version'] = found_version
    return details


def main():
    parser = argparse.ArgumentParser(description="Fetch signed firmware URL and version.")
    parser.add_argument("device_id", help="Device ID (e.g., 15, 15R)")
    parser.add_argument("region", help="Region code (e.g., CN, EU, GLO, IN)")
    parser.add_argument("target_version", nargs="?", help="Target version string (optional)")
    parser.add_argument("--json", action="store_true", help="Output result as JSON")
    parser.add_argument("--version-only", action="store_true", help="Output only the version string")
    parser.add_argument("--url-only", action="store_true", help="Output only the URL (default behavior otherwise)")
    parser.add_argument("--output", help="Write result JSON to file instead of stdout")
    parser.add_argument(
        "--source",
        default="auto",
        choices=["auto", "springer", "ou_url", "ou_latest"],
        help="Force a package source (used by historical NA backfills)",
    )
    parser.add_argument(
        "--direct-url",
        help="Use this package URL directly (with --source ou_url)",
    )
    parser.add_argument(
        "--md5",
        help="Known package MD5 (used with --direct-url)",
    )
    
    args = parser.parse_args()
    
    # Strip 'oneplus_' prefix
    clean_device_id = args.device_id.replace("oneplus_", "")
    
    result = None

    if args.direct_url:
        result = {
            "url": args.direct_url,
            "version": args.target_version or "Unknown",
            "md5": args.md5 or None,
        }
    elif args.source == "ou_latest":
        result = get_from_ou_latest(clean_device_id, args.region)
    elif args.source == "ou_url" and not args.direct_url:
        logger.error("--source ou_url requires --direct-url")
        sys.exit(1)
    elif args.source == "springer":
        pass
    else:
        # Unified gateway first: resolves Springer/OU server-side and
        # returns a fresh signed URL + package MD5 + OTA build seed.
        result = get_from_oos_v2(
            clean_device_id, args.region, args.target_version)
        if result:
            logger.info("Found via OOS v2 API")
        elif not args.target_version:
            result = get_from_oos_api(clean_device_id, args.region)
            if result:
                logger.info("Found via OOS API")
    
    if not result:
        logger.info("Falling back to Springer (roms.danielspringer.at)...")
        result = get_signed_url_springer(clean_device_id, args.region, args.target_version)
    
    if result:
        if args.output:
            with open(args.output, "w") as f:
                json.dump(result, f)
        elif args.json:
            print(json.dumps(result))
        elif args.version_only:
            print(result['version'])
        else:
            # Default: print URL
            print(result['url'])
    else:
        sys.exit(1)

if __name__ == "__main__":
    main()
