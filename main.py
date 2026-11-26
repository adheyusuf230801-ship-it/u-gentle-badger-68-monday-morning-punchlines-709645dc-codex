"""Deliver one fixed joke as exact UTF-8 bytes, using only the standard library."""

from os import environ
from pathlib import Path


JOKE = "Monday morning, a pigeon stole my croissant. Then it saw my face and brought it back."
LINE_BREAKS = frozenset("\n\r\v\f\x1c\x1d\x1e\x85\u2028\u2029")


def entry_bytes(text: str) -> bytes:
    """Validate the character limit and single non-blank line before encoding."""
    if not 1 <= len(text) <= 200:
        raise ValueError("Expected 1 to 200 characters.")
    if not text.strip() or LINE_BREAKS.intersection(text):
        raise ValueError("Expected one non-blank line without line separators.")
    return text.encode("utf-8", errors="strict")


def main() -> None:
    payload = entry_bytes(JOKE)
    destination = Path(environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(payload)


if __name__ == "__main__":
    main()
