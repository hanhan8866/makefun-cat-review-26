#!/usr/bin/env python3
"""Your Cat's Honest Review of You: one line, judged.

Writes the single honest review the cat would give its human to
/output/entry.txt, exactly as written, no trailing newline, UTF-8.
"""
import os

LINE = "Two stars: slow dinner, closed doors, excellent laptop bed; my 3am laps are 'noise,' but your 7am alarm is 'necessary.'"

# The cat review must fit the 120-character cap and say something.
chars = len(LINE)
if chars == 0 or chars > 120 or not LINE.strip():
    raise SystemExit("cat review too long or empty for the 120-char gate")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
