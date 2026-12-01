#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — entry 1.

Writes the horoscope line to /output/entry.txt (absolute path, as the
grader sandbox requires) and prints it. Stdlib only, no other file I/O.
"""

LINE = "Virgo: The intern, on their first day, will fix your bug this week in one line, in ten minutes, and you will have to approve it."


def main():
    # Gate self-check: the bounty gate requires 1-159 UTF-8 chars.
    assert 1 <= len(LINE) <= 159, f"line is {len(LINE)} chars, gate is 1-159"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
