"""One funny line from a toddler negotiating with a parent.

Writes the entry line to /output/entry.txt (gate: 1-120 characters).
"""

import os

LIMIT = 120
LINE = (
    "One more story and I'll sleep forever, no tricks — "
    "also the moon is mine now, final offer."
)


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, f"line is {len(LINE)} chars, limit {LIMIT}"
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"{len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
