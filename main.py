"""Entry program for make.fun's 'The Funniest One-Line Excuse for Forgetting a Birthday' bounty.

Writes a single validated UTF-8 line with no trailing newline to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt). Set MAKEFUN_VERBOSE=1
to print character count, byte count, and SHA-256 after writing. With
MAKEFUN_VERIFY=1, the program re-reads the written file and checks its sha256
against EXPECTED_SHA256.
"""

import hashlib
import os
from pathlib import Path

BIRTHDAY_LINE = "I remembered your birthday at 11:58 last night and decided it was too late to be sincere."
CHAR_LIMITS = (1, 200)
OUTPUT_FILENAME = "entry.txt"
EXPECTED_SHA256 = "40ede2015189026e5bf4d4b9dec97411ec02c0ad2524cd62b05e03763cbaaadd"
_LINE_BREAKS = ("\n", "\r", "\u0085", "\u2028", "\u2029")


def build_entry(text: str | None = None) -> str:
    """Validate and return the one-line birthday excuse.

    Raises SystemExit with a clear message if text is not a valid single-line
    UTF-8 string of 1 to 200 characters containing non-whitespace content.
    """
    candidate = BIRTHDAY_LINE if text is None else text

    if not isinstance(candidate, str):
        raise SystemExit(
            f"Invalid entry: expected str, got {type(candidate).__name__}."
        )

    try:
        candidate.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise SystemExit(f"Invalid entry: text is not valid UTF-8 ({exc}).") from exc

    if any(ch in candidate for ch in _LINE_BREAKS):
        raise SystemExit(
            "Invalid entry: text must be a single line with no newline characters."
        )

    min_chars, max_chars = CHAR_LIMITS
    char_count = len(candidate)
    if not (min_chars <= char_count <= max_chars):
        raise SystemExit(
            f"Invalid entry: length {char_count} is outside allowed range {min_chars}..{max_chars}."
        )

    if not candidate.strip():
        raise SystemExit("Invalid entry: text must not be whitespace-only.")

    return candidate


def write_entry(out_dir: str | Path) -> Path:
    """Create out_dir if needed and write entry.txt as UTF-8 bytes without a trailing newline."""
    entry = build_entry()
    payload = entry.encode("utf-8")
    output_path = Path(out_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    target = output_path / OUTPUT_FILENAME
    target.write_bytes(payload)
    return target


def main() -> None:
    """Write the bounty entry to MAKEFUN_OUTPUT_DIR (default /output)."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    target = write_entry(out_dir)

    verify = os.environ.get("MAKEFUN_VERIFY") == "1"
    verbose = os.environ.get("MAKEFUN_VERBOSE") == "1"
    if not (verify or verbose):
        return

    payload = target.read_bytes()
    digest = hashlib.sha256(payload).hexdigest()

    if verify and digest != EXPECTED_SHA256:
        raise SystemExit(
            f"Verification failed: expected sha256 {EXPECTED_SHA256}, got {digest}."
        )

    if verbose:
        text = payload.decode("utf-8")
        print(f"chars: {len(text)}")
        print(f"bytes: {len(payload)}")
        print(f"sha256: {digest}")


if __name__ == "__main__":
    main()
