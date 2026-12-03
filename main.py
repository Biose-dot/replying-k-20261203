"""Entry program for make.fun competition
u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707.

Writes the winning one-line excuse (167 characters, within the
1-280 character gate) to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

ENTRY = (
    "I spent 40 minutes drafting the perfect reply, deleted it 12 times, "
    "then realized the most honest thing I could say after your 612-word "
    "essay was a single lowercase k."
)


# Writes ENTRY to $MAKEFUN_OUTPUT_DIR/entry.txt; entry is 167 chars, inside the 1-280 char gate.
def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
