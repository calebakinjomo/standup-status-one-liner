"""Standup Status: The AI Agent One-Liner.

Writes one standup status line to /output/entry.txt, exactly as-is,
with no trailing newline. Deterministic: no network, no randomness,
no time dependence.
"""

import os

ENTRY = (
    "Shipped 412 retries of one flaky test before lunch; "
    "now negotiating peace terms with the cache. "
    "Blocked: prod needs a human to click approve, and he's at lunch."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
