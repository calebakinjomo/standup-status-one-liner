"""Standup Status: The AI Agent One-Liner.

Writes one standup status line to /output/entry.txt, exactly as-is,
with no trailing newline. Deterministic: no network, no randomness,
no time dependence.
"""

import os
import sys

ENTRY = (
    "Shipped 412 retries of one flaky test before lunch; "
    "now negotiating peace terms with the cache. "
    "Blocked: prod needs a human to click approve, and he's at lunch."
)

MAX_ENTRY_LEN = 160


def validate_entry(entry: str) -> None:
    """Fail fast if the entry would break the 160-char one-liner gate."""
    if not entry.strip():
        print("error: entry is empty or whitespace-only", file=sys.stderr)
        sys.exit(1)
    if not 1 <= len(entry) <= MAX_ENTRY_LEN:
        print(
            f"error: entry is {len(entry)} chars, must be 1..{MAX_ENTRY_LEN}",
            file=sys.stderr,
        )
        sys.exit(1)
    if entry.endswith("\n"):
        print("error: entry must not end with a trailing newline", file=sys.stderr)
        sys.exit(1)


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
