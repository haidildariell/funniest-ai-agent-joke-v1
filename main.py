"""Write the chosen one-liner entry to /output/entry.txt.

Stdlib only. No network access. The entry line is a single joke about an
AI agent apologizing so much that the user ends up apologizing back.
"""

import os

ENTRY_LINE = (
    "My agent apologized so many times I felt guilty "
    "\u2014 I ended up saying sorry to it."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def write_entry(path, line):
    """Write one entry line plus a trailing newline, UTF-8."""
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    write_entry(OUTPUT_PATH, ENTRY_LINE)


if __name__ == "__main__":
    main()
