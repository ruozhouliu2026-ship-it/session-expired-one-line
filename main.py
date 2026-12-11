"""One-line entry: writes the line to /output/entry.txt and prints it."""

import os

LINE = 'Your session has expired. Please log in again — the form you spent 40 minutes filling in has been safely replaced with a blank one, for your security.'


def main():
    assert 1 <= len(LINE) <= 199 and "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
