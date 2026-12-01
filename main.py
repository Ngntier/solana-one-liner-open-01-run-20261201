"""One-line pitch for the Solana network.

Writes a single line of copy to $MAKEFUN_OUTPUT_DIR/entry.txt.
The line pitches Solana the network to someone who has never used it:
what it does well, in plain words, with a rhythm a reader could repeat.
"""

import os

LINE = (
    "On Solana, a whole stadium pays at once — 50,000 tickets "
    "in one blink, and nobody waits in line."
)


def main():
    # Gate: the scorer only judges UTF-8 text of 1-200 chars, one line.
    assert 1 <= len(LINE) <= 200, "entry line must be 1-200 characters"
    assert "\n" not in LINE and LINE.strip() == LINE, "entry must be one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
