"""Indonesia in One Line — entry writer (Akun 1).

Writes a single line (at most 280 characters) promoting Indonesia to the
world, then the judge compares it two at a time against other entries.
"""

import os

MAX_CHARS = 280


def validate_entry(text):
    """Gate: entry must be 1-280 characters and not only whitespace."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry must be 1-280 characters, got %d" % len(text)
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")


ENTRY = (
    "At 6 a.m. in Padang, the rendang lady ladles coconut and chilli smoke "
    "onto your plate and says, 'Makan dulu, bayar nanti' \u2014 eat first, "
    "pay later. Book the flight; Indonesia feeds you before it bills you."
)


def write_entry(text, out_dir):
    """Write the entry text directly and verify it by reading it back."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise ValueError("entry.txt read-back does not match entry text")
    return path


def main():
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(ENTRY, out_dir)


if __name__ == "__main__":
    main()
