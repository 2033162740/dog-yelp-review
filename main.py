#!/usr/bin/env python3
"""Dog Yelp Review entry for the make.fun bounty.

Writes a single-line dog's Yelp review of living with its human
(at most 199 characters) to /output/entry.txt.

Bounty: https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde
"""

import os

MAX_LENGTH = 199
OUTPUT_PATH = "/output/entry.txt"
LINE = "4/5: Management yells every time I pre-rinse the open dishwasher—zero respect for unpaid kitchen staff—yet I remain a loyal regular for the 11pm cheddar-drawer squeak."


def validate_line(line: str, max_length: int = MAX_LENGTH) -> None:
    """Validate that the entry is non-empty, single-line, and within max_length."""
    if not line.strip():
        raise ValueError("Entry must not be empty.")
    if "\n" in line or "\r" in line:
        raise ValueError("Entry must be a single line.")
    if len(line) > max_length:
        raise ValueError(f"Entry exceeds {max_length} characters (got {len(line)}).")


def main() -> None:
    validate_line(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
