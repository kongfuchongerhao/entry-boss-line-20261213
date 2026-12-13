"""One-line entry: the line to your boss you'd never send."""

import os

ENTRY_TEXT = (
    "At 2:07 a.m. you pinged 'quick question?' about the deck, "
    "then read my answer verbatim in the 9 a.m. all-hands as your "
    "strategy — next time, at least wake up for your own promotion."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry(directory):
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT + "\n")
    return target


if __name__ == "__main__":
    write_entry(OUTPUT_DIR)
    print(ENTRY_TEXT)
