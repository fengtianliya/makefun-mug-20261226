"""Emit a single UTF-8 contest entry."""
from os import getenv
from pathlib import Path

LINE = '3 PM. Coffee, please. Someone just measured me for pencils.'

if __name__ == "__main__":
    out = Path(getenv("MAKEFUN_OUTPUT_DIR") or "/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_bytes(LINE.encode("utf-8"))
