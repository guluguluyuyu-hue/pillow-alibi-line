"""The Pillow's Alibi: One Funny Line.

Writes one line, spoken by a pillow defending itself for making its
owner late, to /output/entry.txt (UTF-8, 1-160 characters, one line).
"""

import os

ENTRY = (
    "I've absorbed your drool, tears, and 2 a.m. texts to your ex "
    "without a single wash; this morning wasn't lateness, "
    "it was my union break."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, f"entry must be 1-160 chars, got {len(ENTRY)}"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert ENTRY.strip(), "entry must not be only whitespace"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        read_back = f.read()
    assert read_back == ENTRY, "read-back mismatch"
    assert len(read_back) <= 160, "read-back exceeds 160 chars"
    assert "\n" not in read_back, "read-back is not a single line"

    print(f"Wrote {len(ENTRY)} chars to /output/entry.txt:")
    print(ENTRY)


if __name__ == "__main__":
    main()
