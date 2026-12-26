"""A desk mug sends its afternoon SOS."""
import os
from pathlib import Path

TEXT = "3 PM. Please refill me with coffee. You've tipped me back six times. That's a stain."


def encode_text(message):
    if not 1 <= len(message) <= 160 or not message.isprintable() or not message.strip():
        raise ValueError("The mug gets one text of at most 160 characters")
    return message.encode("utf-8")


def main():
    payload = encode_text(TEXT)
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_bytes(payload)


if __name__ == "__main__":
    main()
