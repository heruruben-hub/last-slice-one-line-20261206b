"""Last Slice, One Line — the voice of the slice nobody took."""

import os

LINE = (
    "Everyone said they were full, so I cooled in my own grease, "
    "still hoping someone would call it saving room, not leaving me."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
