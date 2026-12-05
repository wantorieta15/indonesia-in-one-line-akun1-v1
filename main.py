"""Indonesia in One Line — entry writer (Akun 1).

Writes a single line (at most 280 characters) promoting Indonesia to the
world, then the judge compares it two at a time against other entries.
"""

import os

ENTRY = (
    "At 6 a.m. in Padang, the rendang lady ladles coconut and chilli smoke "
    "onto your plate and says, 'Makan dulu, bayar nanti' \u2014 eat first, "
    "pay later. Book the flight; Indonesia feeds you before it bills you."
)


def main():
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError(
            "entry must be 1-280 characters, got %d" % len(ENTRY)
        )
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
