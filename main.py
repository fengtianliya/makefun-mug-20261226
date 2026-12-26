"""A desk mug sends its afternoon SOS."""
import os
from pathlib import Path

TEXT = "3 PM. Please refill me. A pen just put down a deposit."


def main():
    if not 1 <= len(TEXT) <= 160 or "\n" in TEXT or "\r" in TEXT:
        raise ValueError("The mug gets one text of at most 160 characters")
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
