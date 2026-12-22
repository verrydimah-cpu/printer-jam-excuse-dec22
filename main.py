"""Print the printer's one-line excuse for jamming again.

Writes the single winning line to /output/entry.txt as UTF-8 text.
If that path is not writable, the line is printed to stdout instead.
"""

import os

LINE = (
    "I jammed your black-and-white boarding pass, taxi idling outside, "
    "because my cyan is empty; if I can't print in color, nobody flies today."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        print(LINE)


if __name__ == "__main__":
    main()
