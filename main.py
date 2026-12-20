#!/usr/bin/env python3
"""Write the alarm clock's deadpan text after the fifth snooze."""

from pathlib import Path

LINE = (
    "I've rung five times. The blanket has custody, the floor is still cold, "
    "and last night's 'early start' is legally a bedtime story."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
