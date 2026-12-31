#!/usr/bin/env python3
import argparse
import requests
import sys

DEFAULT_TITLE = "✨ *Firmware Analysis Result* ✨"

def send_telegram_message(token, chat_id, message, reply_to=None, message_thread_id=None):
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": message,
        "parse_mode": "Markdown"
    }
    if reply_to:
        payload["reply_to_message_id"] = reply_to
        payload["allow_sending_without_reply"] = True
    if message_thread_id:
        payload["message_thread_id"] = message_thread_id

    try:
        response = requests.post(url, json=payload)
        response.raise_for_status()
        print("Telegram message sent successfully.")
    except Exception as e:
        print(f"Failed to send Telegram message: {e}")
        sys.exit(1)

def delete_telegram_message(token, chat_id, message_id):
    url = f"https://api.telegram.org/bot{token}/deleteMessage"
    payload = {
        "chat_id": chat_id,
        "message_id": message_id
    }
    try:
        response = requests.post(url, json=payload)
        response.raise_for_status()
        print(f"Telegram message {message_id} deleted successfully.")
    except Exception as e:
        print(f"Failed to delete Telegram message: {e}")
        # Do not exit with error, as deletion is secondary

def escape_markdown(text):
    """Helper to escape Markdown special characters."""
    if not text:
        return text
    # Escape characters that have special meaning in Markdown
    # We are using "Markdown" (V1) mode, which is less strict than V2 but still sensitive to _, *, `
    escape_chars = ['_', '*', '`', '[', ']']
    for char in escape_chars:
        text = text.replace(char, f"\\{char}")
    return text

def main():
    parser = argparse.ArgumentParser(description="Send Telegram notification for new firmware.")
    parser.add_argument("--token", required=True, help="Telegram Bot Token")
    parser.add_argument("--chat-id", required=True, help="Telegram Chat ID")
    parser.add_argument("--device", required=True, help="Device Name")
    parser.add_argument("--title", help=f"Custom message title (default: {DEFAULT_TITLE})")
    parser.add_argument("--variant", help="Device Variant (Optional)")
    parser.add_argument("--version", required=True, help="Firmware Version")
    parser.add_argument("--arb", required=True, help="ARB Index")
    parser.add_argument("--md5", help="MD5 Checksum")
    parser.add_argument("--url", help="Download URL")
    parser.add_argument(
        "--package-type",
        choices=["incremental", "full", "unknown"],
        default="unknown",
        help="OTA package type (incremental/full/unknown)",
    )
    
    # New arguments for interactive bot
    parser.add_argument("--reply-to", help="Message ID to reply to")
    parser.add_argument("--user-mention", help="User name to mention (e.g. @username)")
    parser.add_argument("--delete-message-id", help="Message ID to delete after sending")
    parser.add_argument("--delete-user-message-id", help="User message ID to delete after sending")

    # Extended metadata
    parser.add_argument("--product", help="Product Name")
    parser.add_argument("--security-patch", help="Security Patch Level")
    parser.add_argument("--build-id", help="Build ID")
    
    # Error handling
    parser.add_argument("--error", help="Error message to send instead of result")
    
    # .img check flag
    parser.add_argument("--is-img-check", action="store_true", help="Mark result as direct .img analysis")

    args = parser.parse_args()

    # Parse chat_id for thread_id
    chat_id = args.chat_id
    message_thread_id = None
    if "_" in chat_id:
        try:
            parts = chat_id.rsplit("_", 1)
            if len(parts) == 2:
                chat_id = parts[0]
                message_thread_id = parts[1]
        except:
            pass

    # Construct the message
    message = ""
    # Mention is usually a username/link, we don't escape it strictly or we break it?
    # User mention @username works in Markdown. If user name has underscores... usually handled by Telegram?
    # Let's escape user mention just in case if it's not a link.
    # Actually @username is safe. content like "Hello @user_name" works.
    
    if args.user_mention:
        message += f"Hello {args.user_mention}, "
    
    if args.error:
        # Error message usually plain text, but let's escape just in case
        safe_error = escape_markdown(args.error)
        message += f"an error occurred during the check:\n\n{safe_error}"
        send_telegram_message(args.token, chat_id, message, args.reply_to, message_thread_id)
        if args.delete_message_id:
            delete_telegram_message(args.token, chat_id, args.delete_message_id)
        if args.delete_user_message_id:
            delete_telegram_message(args.token, chat_id, args.delete_user_message_id)
        return

    if args.user_mention:
        message += "here is your result:\n\n"

    # Escape all variable content
    safe_device = escape_markdown(args.device)
    safe_product = escape_markdown(args.product) if args.product else None
    safe_variant = escape_markdown(args.variant) if args.variant else None
    safe_version = escape_markdown(args.version)
    safe_patch = escape_markdown(args.security_patch) if args.security_patch else None
    # Build ID is used in code block, no need to escape inside code block usually, but backticks inside?
    safe_build = args.build_id.replace("`", "\\`") if args.build_id else None
    safe_arb = escape_markdown(args.arb)
    safe_md5 = args.md5 # Used in code block
    
    if args.title:
        safe_title = f"*{escape_markdown(args.title)}*"
    else:
        safe_title = DEFAULT_TITLE

    message += f"{safe_title}\n\n"

    if args.is_img_check:
        message += f"📎 *Source:* `{safe_device}`\n"
    else:
        message += f"📱 *Device:* {safe_device}\n"

        if safe_product:
             message += f"📦 *Product:* {safe_product}\n"

        if safe_variant:
            message += f"🌍 *Variant:* {safe_variant}\n"

        message += f"🚀 *Version:* {safe_version}\n"

        if safe_patch:
            message += f"🔒 *Security Patch:* {safe_patch}\n"
        
        if safe_build:
            message += f"🏗️ *Build ID:* `{safe_build}`\n"

        package_type = (args.package_type or "unknown").lower()
        if package_type == "incremental":
            message += "📦 *Package:* 🧩 ARB checked from incremental OTA\n"
        elif package_type == "full":
            message += "📦 *Package:* Full OTA\n"
        else:
            message += "📦 *Package:* Unknown\n"

    arb_emoji = ""
    arb_suffix = ""
    arb_display = safe_arb
    try:
        # standard ARB is typically integer string "0" or "1"
        arb_val = int(args.arb.strip())
        if arb_val < 0:
            # Auto parser failure: not manually flagged. Report Unknown
            # without falsely displaying a detected ARB index.
            arb_display = "?"
            arb_emoji = "❓"
            arb_suffix = "Unknown"
        elif arb_val > 0:
            arb_emoji = "❌" # Should probably be warning/error
        else:
            arb_emoji = "✅"
    except:
        # Only the explicit manual marker "?" means Undetectable ARB
        # (workflow sets ARB="?" for hardcoded rules).
        if args.arb.strip() == "?":
            arb_emoji = "⚠️"
            arb_display = "?"
            arb_suffix = "Undetectable ARB"
        elif "error" in args.arb.lower() or args.arb.strip() in ("unknown",):
            arb_emoji = "✅"
            arb_display = "?"
            arb_suffix = "Safe"
        pass

    message += f"🛡️ *ARB Index:* {arb_display} {arb_emoji}"
    if arb_suffix:
        message += f" - {arb_suffix}"
    message += "\n"

    if safe_md5:
        message += f"🔑 *MD5:* `{safe_md5}`\n"
    
    # Download link removed per user request
    # if args.url:
    #     message += f"\n⬇️ [Download Link]({args.url})"


    send_telegram_message(args.token, chat_id, message, args.reply_to, message_thread_id)

    if args.delete_message_id:
        delete_telegram_message(args.token, chat_id, args.delete_message_id)

    if args.delete_user_message_id:
        delete_telegram_message(args.token, chat_id, args.delete_user_message_id)

if __name__ == "__main__":
    main()
