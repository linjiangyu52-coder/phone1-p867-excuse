"""Phone at 1%: The Funniest Excuse.

A dying phone spends its final percent refusing to enable its owner.
Writes the one-line excuse to /output/entry.txt for the make.fun judge,
who compares entries two at a time on how big a laugh they land.
"""

import os

# The phone is not panicking; it is gatekeeping. Specifics (the ex, the
# hour, the third time this week) do the work, and the sign-off lands last.
LINE = (
    "My last 1% is for emergencies only, and your ex texting 'u up?' "
    "at 2 a.m. for the third time this week doesn't qualify. Goodnight."
)

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def check(line: str) -> str:
    """Hold the line to the gate: one line of 1..140 characters."""
    if "\n" in line.strip():
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, cap is {MAX_CHARS}")
    return line.strip()


def main() -> None:
    line = check(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)
    print(f"({len(line)} of {MAX_CHARS} characters)")


if __name__ == "__main__":
    main()
