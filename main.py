"""One-line entry: Confirmed Twice."""

import os

ENTRY = (
    'P1 BUG: App deletes my draft every time I press the big red Delete Draft button that I added, labeled, and confirmed twice'
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY, "entry must stay one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
