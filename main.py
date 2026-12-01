"""Last Words at 1 Percent — make.fun entry.

Writes one line of last words from a phone at 1% battery to
$MAKEFUN_OUTPUT_DIR/entry.txt (the grader sets MAKEFUN_OUTPUT_DIR=/output).
Stdlib only; deterministic.
"""

import os

_FIRST_SENTENCE = "I've been dying at 1% for three hours."
_SECOND_SENTENCE = "One secret dies with me: your 3 a.m. search history."


def build_line() -> str:
    return " ".join((_FIRST_SENTENCE, _SECOND_SENTENCE))


def resolve_output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def write_entry(path: str, text: str) -> None:
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod(path, 0o644)


def main() -> None:
    write_entry(resolve_output_path(), build_line())


if __name__ == "__main__":
    main()
