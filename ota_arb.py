#!/usr/bin/env python3
"""Check the Anti-Rollback index without downloading a full OTA package.

The package is a ZIP whose ``payload.bin`` is stored uncompressed.  We read
the ZIP central directory, the payload manifest and only the bytes belonging
to ``xbl_config`` using HTTP range requests.  This keeps a single ARB check
in the low-megabyte range even for multi-gigabyte packages.
"""

import bz2
import logging
import lzma
import re
import struct
import time
import zlib

import requests

from arb_parser import parse_elf64_arb
from ota_proto import update_metadata_pb2
from package_type import classify_package

logger = logging.getLogger(__name__)

# ARB is per-partition: a build can bump the fuse in one signed image
# while xbl_config stays at 0 (OnePlus 16 17.0.2.302: tz=1,
# xbl_config=0, downgrade bricks). The reported index must be the max
# over all signed bootloader partitions, never the first parseable one.
PARTITION_CANDIDATES = ["xbl_config", "tz", "xbl", "abl", "uefi", "hyp",
                        "keymaster", "xbl_ramdump"]
MAX_PARTITION_SIZE = 10 * 1024 * 1024


class ArbUndetectableError(RuntimeError):
    """The package is valid but contains no parseable ARB metadata."""


_FALLBACK_OTA_UA = "OnePlus/10.0"


def _ota_headers():
    return {"User-Agent": "okhttp/3.12.12", "userId": "oplus-ota|16002018"}


def _fallback_ota_headers(headers):
    if not headers:
        return None
    ua = ""
    for key, value in headers.items():
        if str(key).lower() == "user-agent":
            ua = str(value)
            break
    if "okhttp" not in ua.lower():
        return None
    fallback = {
        key: value for key, value in headers.items()
        if str(key).lower() != "user-agent"
    }
    fallback["User-Agent"] = _FALLBACK_OTA_UA
    return fallback


def _request(method, url, headers=None, **kwargs):
    """Issue a CDN request, retrying once with a legacy-friendly UA on 403.

    Older OU mirrors (gauss-componentotacostmanual-*.allawnofs.com) sit
    behind Akamai and reject okhttp with 403 while accepting the OnePlus UA.
    """
    response = getattr(requests, method.lower())(
        url, headers=headers, **kwargs
    )
    if response.status_code == 403:
        fallback = _fallback_ota_headers(headers)
        if fallback is not None:
            logger.debug(
                "CDN 403 for %s; retrying with fallback User-Agent", url
            )
            response.close()
            response = getattr(requests, method.lower())(
                url, headers=fallback, **kwargs
            )
    return response


def _read_range(url, start, end, retries=4, timeout=(30, 120)):
    last_error = None
    for attempt in range(retries):
        try:
            response = _request(
                "get",
                url,
                headers={**_ota_headers(), "Range": f"bytes={start}-{end}"},
                timeout=timeout,
            )
            response.raise_for_status()
            return response.content
        except Exception as exc:  # noqa: BLE001 - retry transient CDN errors
            last_error = exc
            if attempt < retries - 1:
                time.sleep(min(2 ** attempt, 8))
    raise RuntimeError(f"Range request failed for {start}-{end}: {last_error}")


def _resolve_if_needed(url):
    """Follow redirects and return the effective CDN URL."""
    response = _request(
        "head", url, allow_redirects=True, headers=_ota_headers(), timeout=30
    )
    if response.ok:
        return response.url
    response = _request(
        "get",
        url,
        allow_redirects=True,
        headers={**_ota_headers(), "Range": "bytes=0-0"},
        timeout=30,
    )
    response.raise_for_status()
    return response.url


def _get_file_size(url):
    response = _request("head", url, headers=_ota_headers(), timeout=30)
    if response.ok:
        content_length = response.headers.get("Content-Length")
        if content_length:
            return int(content_length)

    response = _request(
        "get", url, headers={**_ota_headers(), "Range": "bytes=0-0"}, timeout=30
    )
    if response.status_code == 206:
        match = re.search(r"/\s*(\d+)$", response.headers.get("Content-Range", ""))
        if match:
            return int(match.group(1))
    response.raise_for_status()
    content_length = response.headers.get("Content-Length")
    if content_length:
        return int(content_length)
    raise RuntimeError("Could not determine file size")


def _read_zip64_extra(extra_data):
    offset = 0
    result = {}
    while offset + 4 <= len(extra_data):
        tag, size = struct.unpack_from("<HH", extra_data, offset)
        if tag == 0x0001:
            pos = offset + 4
            if size >= 8:
                result["origSize"] = struct.unpack_from("<Q", extra_data, pos)[0]
                pos += 8
            if size >= 16:
                result["compSize"] = struct.unpack_from("<Q", extra_data, pos)[0]
                pos += 8
            if size >= 24:
                result["localOffset"] = struct.unpack_from("<Q", extra_data, pos)[0]
            break
        offset += 4 + size
    return result


def _parse_zip_find_entry(url, size, name):
    """Locate a file entry in a remote ZIP archive using range requests."""
    tail_size = min(65557, size)
    tail = _read_range(url, size - tail_size, size - 1)
    eocd_pos = tail.rfind(b"PK\x05\x06")
    if eocd_pos < 0:
        raise RuntimeError("ZIP EOCD not found")

    cd_size = struct.unpack_from("<I", tail, eocd_pos + 12)[0]
    cd_offset = struct.unpack_from("<I", tail, eocd_pos + 16)[0]
    num_entries = struct.unpack_from("<H", tail, eocd_pos + 10)[0]

    if cd_offset == 0xFFFFFFFF or num_entries == 0xFFFF:
        loc_pos = tail.rfind(b"PK\x06\x07", 0, eocd_pos)
        if loc_pos >= 0:
            zip64_offset = struct.unpack_from("<Q", tail, loc_pos + 8)[0]
            zip64 = _read_range(url, zip64_offset, zip64_offset + 55)
            cd_size = struct.unpack_from("<Q", zip64, 40)[0]
            cd_offset = struct.unpack_from("<Q", zip64, 48)[0]

    if cd_offset + cd_size > size:
        raise RuntimeError("Central directory extends beyond file")

    central_directory = _read_range(url, cd_offset, cd_offset + cd_size - 1)
    entries = {}
    pos = 0
    while pos + 46 <= len(central_directory):
        if central_directory[pos:pos + 4] != b"PK\x01\x02":
            break
        compressed_size = struct.unpack_from(
            "<I", central_directory, pos + 20
        )[0]
        filename_size = struct.unpack_from("<H", central_directory, pos + 28)[0]
        extra_size = struct.unpack_from("<H", central_directory, pos + 30)[0]
        comment_size = struct.unpack_from("<H", central_directory, pos + 32)[0]
        local_offset = struct.unpack_from("<I", central_directory, pos + 42)[0]
        filename = central_directory[
            pos + 46:pos + 46 + filename_size
        ].decode("utf-8", errors="replace")

        zip64 = {}
        if compressed_size == 0xFFFFFFFF or local_offset == 0xFFFFFFFF:
            extra = central_directory[
                pos + 46 + filename_size:
                pos + 46 + filename_size + extra_size
            ]
            zip64 = _read_zip64_extra(extra)

        entries[filename] = {
            "localOffset": zip64.get("localOffset", local_offset),
            "compSize": zip64.get("compSize", compressed_size),
        }
        pos += 46 + filename_size + extra_size + comment_size

    if name not in entries:
        raise RuntimeError(f"'{name}' not found in ZIP")

    entry = entries[name]
    local_offset = entry["localOffset"]
    local_header = _read_range(url, local_offset, local_offset + 29)
    if local_header[0:4] != b"PK\x03\x04":
        raise RuntimeError(f"Invalid local header at offset {local_offset}")

    compression = struct.unpack_from("<H", local_header, 8)[0]
    compressed_size_local = struct.unpack_from("<I", local_header, 18)[0]
    filename_size = struct.unpack_from("<H", local_header, 26)[0]
    extra_size = struct.unpack_from("<H", local_header, 28)[0]
    data_offset = local_offset + 30 + filename_size + extra_size

    compressed_size = entry["compSize"]
    if compressed_size_local == 0xFFFFFFFF and compressed_size == 0:
        extra = _read_range(
            url,
            local_offset + 30 + filename_size,
            local_offset + 30 + filename_size + extra_size - 1,
        )
        compressed_size = _read_zip64_extra(extra).get("compSize", 0)

    return {
        "dataOffset": data_offset,
        "compressedSize": compressed_size,
        "compression": compression,
    }


def _read_zip_entry(url, size, name):
    """Read one entry from a remote ZIP archive via range requests."""
    entry = _parse_zip_find_entry(url, size, name)
    if entry["compressedSize"] == 0:
        return b""
    raw = _read_range(
        url,
        entry["dataOffset"],
        entry["dataOffset"] + entry["compressedSize"] - 1,
    )
    if entry["compression"] == 0:  # stored
        return raw
    if entry["compression"] == 8:  # deflate
        try:
            return zlib.decompress(raw, -15)
        except zlib.error:
            return None
    return None


def _read_ota_metadata(url, size):
    """Return ``META-INF/com/android/metadata`` as a dict, or ``{}``."""
    try:
        raw = _read_zip_entry(url, size, "META-INF/com/android/metadata")
    except Exception as exc:  # noqa: BLE001 - metadata is optional
        logger.debug("Could not read OTA metadata: %s", exc)
        return {}
    if not raw:
        return {}
    metadata = {}
    for line in raw.decode("utf-8", errors="replace").splitlines():
        if "=" in line:
            key, value = line.split("=", 1)
            metadata[key.strip()] = value.strip()
    return metadata


def _parse_payload_manifest(url, payload_offset):
    """Parse the payload header (big endian) and return manifest + blob start."""
    header = _read_range(url, payload_offset, payload_offset + 23)
    if header[0:4] != b"CrAU":
        raise RuntimeError("Invalid payload.bin magic")

    manifest_size = struct.unpack_from(">Q", header, 12)[0]
    metadata_signature_size = struct.unpack_from(">I", header, 20)[0]
    manifest_start = payload_offset + 24
    manifest_data = _read_range(
        url, manifest_start, manifest_start + manifest_size - 1
    )

    manifest = update_metadata_pb2.DeltaArchiveManifest()
    manifest.ParseFromString(manifest_data)
    blob_data_start = manifest_start + manifest_size + metadata_signature_size
    return manifest, blob_data_start


def _decompress(data, operation_type):
    if operation_type == 0:  # REPLACE
        return data
    if operation_type == 1:  # REPLACE_BZ
        try:
            return bz2.decompress(data)
        except Exception:  # noqa: BLE001
            return None
    if operation_type == 8:  # REPLACE_XZ
        try:
            return lzma.decompress(data)
        except Exception:  # noqa: BLE001
            return None
    if operation_type == 10:  # BROTLI_BSDIFF (rarely used for xbl_config)
        try:
            import brotli

            return brotli.decompress(data)
        except Exception:  # noqa: BLE001
            return None
    logger.warning("Unsupported payload operation type: %s", operation_type)
    return None


def _extract_partition(url, partition, blob_data_start):
    chunks = []
    for operation in partition.operations:
        operation_type = operation.type
        if operation_type in (2, 3, 4, 5, 6, 7):
            continue
        if operation_type == 9:
            size = (
                sum(extent.num_blocks for extent in operation.dst_extents) * 4096
            )
            if size > 0:
                chunks.append(b"\x00" * size)
            continue
        if operation.data_length == 0:
            continue

        blob_start = blob_data_start + operation.data_offset
        blob_end = blob_start + operation.data_length - 1
        raw = _read_range(url, blob_start, blob_end)
        decompressed = _decompress(raw, operation_type)
        if decompressed is None:
            return None
        chunks.append(decompressed)

    if not chunks:
        return None
    return b"".join(chunks)


def _inspect_package(download_url):
    """Resolve a package and read its metadata and payload manifest."""
    logger.info("Inspecting OTA package: %s", download_url)
    url = _resolve_if_needed(download_url)
    file_size = _get_file_size(url)
    metadata = _read_ota_metadata(url, file_size)
    payload_entry = _parse_zip_find_entry(url, file_size, "payload.bin")
    manifest, blob_data_start = _parse_payload_manifest(
        url, payload_entry["dataOffset"]
    )
    return {
        "url": url,
        "size": file_size,
        "metadata": metadata,
        "manifest": manifest,
        "blob_data_start": blob_data_start,
        "package_type": classify_package(metadata, manifest),
    }


def classify_remote_package(download_url):
    """Return ``incremental``/``full``/``None`` without downloading the ZIP."""
    try:
        return _inspect_package(download_url)["package_type"]
    except Exception as exc:  # noqa: BLE001 - classification is best effort
        logger.warning("Could not classify OTA package: %s", exc)
        return None


def check_arb(download_url):
    """Return ``{arb, major, minor, partition, package_type}`` for a URL."""
    logger.info("ARB range check: %s", download_url)
    package = _inspect_package(download_url)
    url = package["url"]
    manifest = package["manifest"]
    blob_data_start = package["blob_data_start"]

    partitions = {}
    for partition in manifest.partitions:
        partitions.setdefault(partition.partition_name, partition)

    results = {}
    for name in PARTITION_CANDIDATES:
        partition = partitions.get(name)
        if partition is None:
            continue
        logger.info("Found candidate partition: %s", name)
        try:
            data = _extract_partition(url, partition, blob_data_start)
        except Exception as exc:  # noqa: BLE001
            if name == "tz":
                raise ArbUndetectableError(
                    f"tz present but extraction failed: {exc}") from exc
            logger.warning("Could not extract %s: %s", name, exc)
            continue
        if not data or len(data) > MAX_PARTITION_SIZE:
            if name == "tz":
                raise ArbUndetectableError("tz present but unusable")
            logger.warning("Could not extract %s", name)
            continue
        result = parse_elf64_arb(data)
        if result:
            result["partition"] = name
            results[name] = result
        elif name == "tz":
            raise ArbUndetectableError("tz present but ARB unparseable")

    if not results:
        raise ArbUndetectableError("Could not determine ARB from any partition")
    best = select_max_arb(results)
    best["package_type"] = package["package_type"]
    best["partitions"] = {n: r["arb"] for n, r in results.items()}
    return best


def select_max_arb(results):
    """Pick the highest ARB among per-partition results (ties: first)."""
    best = None
    for name in PARTITION_CANDIDATES:
        result = results.get(name)
        if result and (best is None or result["arb"] > best["arb"]):
            best = result
    return dict(best) if best else None
