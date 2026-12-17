"""Confirmed Twice — one-line self-incriminating bug entry."""

from pathlib import Path

# Character cap for this bounty; the entry below sits inside it.
LIMIT = 200
TEXT = (
    "P1 BUG: App deletes my draft every time I press the big red Delete Draft "
    "button that I added, labeled, and confirmed twice"
)


def emit() -> None:
    if not 1 <= len(TEXT) <= LIMIT:
        raise ValueError(len(TEXT))
    if "\n" in TEXT:
        raise ValueError("entry must stay one line")
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    emit()
