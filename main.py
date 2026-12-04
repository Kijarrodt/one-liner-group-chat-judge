"""A tiny program that saves a group-chat name for you and the Judge AI.

The joke is the name itself: a chat title that sounds like a courtroom
lineup, with the verdict quietly baked in. The script writes that name
to a text file so it can be submitted as the entry. Everybody in the
chat knows exactly who the third member is.
"""

import os

LINE = "The Judge, the Jury & the Guy Who Definitely Did It"

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    """Write the group-chat name to the output file."""
    if not 1 <= len(LINE) <= 280:
        raise ValueError("LINE must be between 1 and 280 characters long")

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(OUTPUT_FILE, 0o644)


if __name__ == "__main__":
    main()
