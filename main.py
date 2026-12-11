"""Entry for the make.fun 3-ingredient recipe bounty.

Writes one line (1-160 characters) to /output/entry.txt, falling back to
entry.txt in the current directory when /output is not writable.
"""

import os

ENTRY = (
    "Roast chicken thighs skin-up 22 minutes, brush with 2:1 "
    "gochujang-honey, broil 90 seconds till lacquered and bubbling "
    "at the edges."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(ENTRY)}")
    if ENTRY != ENTRY.strip() or "\n" in ENTRY or not ENTRY.strip():
        raise ValueError("entry must be a single non-blank line, unpadded")
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        path = "entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
