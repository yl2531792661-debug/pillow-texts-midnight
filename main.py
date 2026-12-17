"""Pillow texts you at midnight, for a make.fun bounty.

A breakup-style text from the thing that absorbs every thought.
Revised: the dumping pun carries the whole line.
"""
import os

ENTRY = "We need to talk — your head has been dumping everything on me for years."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    assert 1 <= len(ENTRY) <= 140
    print(f"entry written ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
