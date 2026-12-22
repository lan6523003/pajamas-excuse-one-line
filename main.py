"""Pajamas excuse mini: write a single one-liner entry to /output/entry.txt."""

import os

LINE = "I'm not in pajamas all day - I'm running a 24-hour comfort-productivity trial, and the results say I should never wear real pants again."
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert LINE.strip()
    assert "\n" not in LINE
    assert len(LINE) <= 140, f"entry too long: {len(LINE)}"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
