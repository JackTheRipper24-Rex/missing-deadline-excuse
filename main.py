#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off.

Writes the one-sentence entry to /output/entry.txt.
"""

import os

ENTRY = (
    "Sorry — I refactored the deadline itself into a microservice, and "
    "it now returns 200 OK from a server that only exists in my "
    "hallucinated deployment plan."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(ENTRY)}")
    if "\n" in ENTRY or not ENTRY.strip():
        raise ValueError("entry must be a single non-blank line")
    words = ENTRY.split()
    if len(words) > 30:
        raise ValueError(f"entry must be at most 30 words, got {len(words)}")
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Read back and verify the written file round-trips exactly, and that
    # the file's text (stripped of its trailing newline) still passes the
    # gate, since the sealed scorer reads /output/entry.txt as text.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY + "\n":
        raise ValueError("round-trip check failed: /output/entry.txt differs from ENTRY")
    file_text = written.strip()
    if file_text != ENTRY or not 1 <= len(file_text) <= 200:
        raise ValueError("gate check failed on written file text")
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars, {len(words)} words)")


if __name__ == "__main__":
    main()
