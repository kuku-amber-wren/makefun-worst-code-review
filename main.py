"""Entry for The Worst Sentence in a Code Review.

A single line: the worst sentence someone could hear in a code
review, said as the line itself with no setup or explanation. The
program validates a 200-character gate and writes the line to
/output/entry.txt.
"""

import os


MAX_CHARS = 200


def build_entry() -> str:
    """Revised draft: skimmed the diff, confident names, my machine."""
    return (
        "Approved — I skimmed the diff, the variable names sounded "
        "confident, and the tests passed on my machine, which is the "
        "only machine that matters."
    )


def main() -> None:
    entry = build_entry().strip()
    assert "\n" not in entry, "entry must be one line"
    assert 0 < len(entry) <= MAX_CHARS, f"entry is {len(entry)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"OK: {len(entry)} chars: {entry}")


if __name__ == "__main__":
    main()
