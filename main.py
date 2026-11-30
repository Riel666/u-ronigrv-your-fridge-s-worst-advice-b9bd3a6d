"""One line of terrible advice from a fridge to its owner — the milk is developing character.

The program writes exactly that line and nothing else to /output/entry.txt.
"""

import os

TEXT = "The milk smells funny because it's developing character. Drink it and grow as a person."


def main():
    assert 1 <= len(TEXT) <= 280, len(TEXT)
    assert TEXT == TEXT.strip()
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
