"""Write a one-line excuse for being late to /output/entry.txt.

The joke is a politeness trap: an absurdly specific, repeating
elevator ritual that the narrator endured rather than question.
"""

import os

LINE = (
    "Sorry I'm late — the elevator stopped at every floor for a "
    "different person carrying exactly one grape. I was too polite to ask."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
