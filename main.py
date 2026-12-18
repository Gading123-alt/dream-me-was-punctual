"""Write the one-sentence meeting excuse to entry.txt."""

import os

# 15 words, 90 characters: dream attendance, boss-promotion flip.
LINE = (
    "Sorry, I attended in a dream last night, "
    "and dream-you promoted me for my punctuality."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
