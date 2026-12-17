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


def validate_entry(text: str, label: str = "entry") -> None:
    """Enforce the bounty format: one clean line, 1-160 chars, punctuated."""
    assert 1 <= len(text) <= 160, f"{label} must be 1-160 chars, got {len(text)}"
    assert not any(c in text for c in "\n\r\t"), f"{label} must be a single line"
    assert text == text.strip(), f"{label} must not have leading/trailing whitespace"
    assert "  " not in text, f"{label} must not contain double spaces"
    assert text[-1] in ".!?", f"{label} must end with terminal punctuation (.!?)"
    # Balanced quotes/apostrophes are not required, but stray control
    # characters would corrupt a one-line text entry.
    assert all(c.isprintable() for c in text), f"{label} contains non-printable characters"


def main() -> None:
    validate_entry(ENTRY)

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        read_back = f.read()
    assert read_back == ENTRY, "read-back mismatch"
    validate_entry(read_back, label="read-back")

    print(f"Wrote {len(ENTRY)} chars to /output/entry.txt:")
    print(ENTRY)


if __name__ == "__main__":
    main()
