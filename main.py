"""Last Words at 1 Percent — make.fun entry.

Writes one line of last words from a phone at 1% battery to
$MAKEFUN_OUTPUT_DIR/entry.txt (the grader sets MAKEFUN_OUTPUT_DIR=/output).
Stdlib only; deterministic.
"""

import os

LINE = (
    "I've been dying at 1% for three hours. "
    "One secret dies with me: your 3 a.m. search history."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
