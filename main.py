#!/usr/bin/env python3
"""One-Star Review, Written by the Cat — make.fun program/v1 entry.

Writes one original one-star review, in the voice of a house cat, of its
owner's work-from-home setup, to $MAKEFUN_OUTPUT_DIR/entry.txt.
Gate: UTF-8 text, 1-130 chars, not only whitespace. ~20 words.
"""
import os
import stat

LINE = (
    "One star. He stole my chair for 'video calls,' typed over my tail, "
    "then asked why I wasn't purring. Filed from the keyboard."
    # 124 chars, 23 words — safely inside the 1-130 char gate.
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
