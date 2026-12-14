"""Alarm clock excuse: write the one-line excuse to /output/entry.txt."""

import os

ENTRY = (
    "I rang at 7:00. You slapped me silent, then cuddled me like a teddy bear "
    "\u2014 I panicked; nobody trains an alarm clock for affection."
)


def main():
    # Gate: 1-200 characters, one line, English, in the clock's own voice.
    assert 1 <= len(ENTRY) <= 200 and ENTRY.strip() and "\n" not in ENTRY
    assert ENTRY.startswith("I rang at 7:00.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
