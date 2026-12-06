#!/usr/bin/env python3
"""The Worst Sentence in a Code Review — entry program.

Writes the single worst sentence you could hear in a code review to
/output/entry.txt, exactly as the line itself, with no setup or explanation.

Why this line: it is a real sentence a reviewer would say across a desk in
one breath; it names the concrete thing under review (the diff, one file,
six services); and its sting lands in the final words — the blast radius
framed as a compliment — instead of leaning on the stock complaints about
compiling, "works on my machine", or somebody else's tests.
"""
import os

LINE = "Your diff touched one file and broke six services, which is honestly impressive."


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
