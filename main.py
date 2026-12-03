"""Write exactly one word to the bounty output file.

Standard library only, no network, deterministic.
"""

import os


def main():
    # Final: considered "widdershins" -- stranger, but it risks reading as
    # invented gibberish and needs context to land. "sunder" stays: one
    # real word, no explanation needed, and it carries the charge.
    # Written exactly as-is: one word, no trailing newline.
    word = "sunder"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(word)


if __name__ == "__main__":
    main()
