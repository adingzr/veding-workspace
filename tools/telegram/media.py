#!/usr/bin/env python3
import os
import sys
import mimetypes
import argparse
import json
from pathlib import Path

import requests


TELEGRAM_API = "https://api.telegram.org/bot{token}/{method}"


class TelegramSendError(Exception):
    pass


def get_env(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise TelegramSendError(f"Environment variable '{name}' belum diset.")
    return value


def call_telegram(method: str, token: str, data=None, files=None, timeout: int = 120):
    url = TELEGRAM_API.format(token=token, method=method)
    try:
        resp = requests.post(url, data=data, files=files, timeout=timeout)
    except requests.RequestException as e:
        raise TelegramSendError(f"Gagal konek ke Telegram API: {e}") from e

    try:
        payload = resp.json()
    except ValueError:
        raise TelegramSendError(f"Response Telegram bukan JSON: {resp.text}")

    if not resp.ok or not payload.get("ok"):
        raise TelegramSendError(f"Telegram API error: {payload}")

    return payload


def send_text(token: str, chat_id: str, text: str):
    return call_telegram(
        "sendMessage",
        token,
        data={
            "chat_id": chat_id,
            "text": text,
        },
    )


def send_photo(token: str, chat_id: str, file_path: str, caption: str = ""):
    path = Path(file_path)
    if not path.is_file():
        raise TelegramSendError(f"File gambar tidak ditemukan: {file_path}")

    with path.open("rb") as f:
        return call_telegram(
            "sendPhoto",
            token,
            data={
                "chat_id": chat_id,
                "caption": caption,
            },
            files={"photo": (path.name, f)},
        )


def send_video(token: str, chat_id: str, file_path: str, caption: str = ""):
    path = Path(file_path)
    if not path.is_file():
        raise TelegramSendError(f"File video tidak ditemukan: {file_path}")

    with path.open("rb") as f:
        return call_telegram(
            "sendVideo",
            token,
            data={
                "chat_id": chat_id,
                "caption": caption,
                "supports_streaming": "true",
            },
            files={"video": (path.name, f)},
        )


def send_document(token: str, chat_id: str, file_path: str, caption: str = ""):
    path = Path(file_path)
    if not path.is_file():
        raise TelegramSendError(f"File dokumen tidak ditemukan: {file_path}")

    mime_type = mimetypes.guess_type(path.name)[0] or "application/octet-stream"

    with path.open("rb") as f:
        return call_telegram(
            "sendDocument",
            token,
            data={
                "chat_id": chat_id,
                "caption": caption,
            },
            files={"document": (path.name, f, mime_type)},
        )


def auto_send(token: str, chat_id: str, file_path: str, caption: str = ""):
    path = Path(file_path)
    if not path.is_file():
        raise TelegramSendError(f"File tidak ditemukan: {file_path}")

    mime_type, _ = mimetypes.guess_type(path.name)
    mime_type = mime_type or ""

    image_exts = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}
    video_exts = {".mp4", ".mov", ".mkv", ".avi", ".webm"}

    suffix = path.suffix.lower()

    if mime_type.startswith("image/") or suffix in image_exts:
        return send_photo(token, chat_id, file_path, caption)

    if mime_type.startswith("video/") or suffix in video_exts:
        return send_video(token, chat_id, file_path, caption)

    return send_document(token, chat_id, file_path, caption)


def main():
    parser = argparse.ArgumentParser(
        description="Kirim text/gambar/video/dokumen ke Telegram Bot."
    )
    parser.add_argument(
        "--type",
        choices=["text", "photo", "video", "document", "auto"],
        default="auto",
        help="Tipe pesan. Default: auto",
    )
    parser.add_argument(
        "--file",
        help="Path file yang mau dikirim",
    )
    parser.add_argument(
        "--caption",
        default="",
        help="Caption untuk media/dokumen",
    )
    parser.add_argument(
        "--text",
        default="",
        help="Isi text kalau type=text",
    )
    parser.add_argument(
        "--chat-id",
        default=os.getenv("TELEGRAM_CHAT_ID", ""),
        help="Chat ID Telegram. Bisa juga dari env TELEGRAM_CHAT_ID",
    )
    parser.add_argument(
        "--token",
        default=os.getenv("TELEGRAM_BOT_TOKEN", ""),
        help="Bot token Telegram. Bisa juga dari env TELEGRAM_BOT_TOKEN",
    )

    args = parser.parse_args()

    token = args.token or get_env("TELEGRAM_BOT_TOKEN")
    chat_id = args.chat_id or get_env("TELEGRAM_CHAT_ID")

    if args.type == "text":
        if not args.text.strip():
            raise TelegramSendError("Untuk type=text, isi --text wajib ada.")
        result = send_text(token, chat_id, args.text)

    elif args.type == "photo":
        if not args.file:
            raise TelegramSendError("Untuk type=photo, isi --file wajib ada.")
        result = send_photo(token, chat_id, args.file, args.caption)

    elif args.type == "video":
        if not args.file:
            raise TelegramSendError("Untuk type=video, isi --file wajib ada.")
        result = send_video(token, chat_id, args.file, args.caption)

    elif args.type == "document":
        if not args.file:
            raise TelegramSendError("Untuk type=document, isi --file wajib ada.")
        result = send_document(token, chat_id, args.file, args.caption)

    else:  # auto
        if not args.file:
            raise TelegramSendError("Untuk type=auto, isi --file wajib ada.")
        result = auto_send(token, chat_id, args.file, args.caption)

    print("SUKSES")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    try:
        main()
    except TelegramSendError as e:
        print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(1)