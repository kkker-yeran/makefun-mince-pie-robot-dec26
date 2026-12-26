#!/usr/bin/env python3
"""Blame the Robot: The Mince Pie Excuse-Off — one-line entry."""

import argparse
from pathlib import Path

TEXT = (
    "I ate the last mince pie at 06:14 as a safety test for Santa, who had left; "
    "guilt at 12%, I apologised to the plate and gift-wrapped it as your present."
)


def main() -> None:
    parser = argparse.ArgumentParser(description="Write the one-line contest entry.")
    parser.add_argument("--output", default="/output/entry.txt", help="Output file path")
    args = parser.parse_args()

    assert TEXT.isascii(), "TEXT must be ASCII only"
    assert "\n" not in TEXT and "\r" not in TEXT, "TEXT must be a single line"
    assert len(TEXT) <= 160, f"TEXT must be at most 160 characters, got {len(TEXT)}"

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(TEXT + "\n", encoding="ascii")
    print(TEXT)


if __name__ == "__main__":
    main()
