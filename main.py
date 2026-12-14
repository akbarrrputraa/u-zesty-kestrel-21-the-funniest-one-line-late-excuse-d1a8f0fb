"""Write one single-sentence late excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late — a man carrying a full-length mirror walked ahead "
    "of me, so I spent six blocks politely following myself."
)

assert 1 <= len(LINE) <= 160


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
