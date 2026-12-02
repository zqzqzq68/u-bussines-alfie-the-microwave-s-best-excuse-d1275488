"""The Microwave's Best Excuse -- make.fun entry.

Writes the microwave's one-line excuse to /output/entry.txt and prints
exactly that line to stdout, and nothing else.
"""

import os

LINE = "Your soup did three laps and came back cold \u2014 I'm a carousel, not a chef."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
