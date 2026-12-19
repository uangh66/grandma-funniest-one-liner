#!/usr/bin/env python3
"""Print Grandma's funniest one-liner and write it to /output/entry.txt."""

from pathlib import Path

LINE = (
    "Your grandpa still chases me around the kitchen—mostly because "
    "I keep hiding his dentures in the cookie jar."
)


def validate(line: str) -> None:
    """Fail loudly if the entry stops being one short non-empty line."""
    if not line.strip():
        raise ValueError("entry must not be empty")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if len(line) < 1:
        raise ValueError("entry must be at least 1 character")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > 120:
        raise ValueError(f"entry is {len(line)} characters; limit is 120")


def main() -> None:
    validate(LINE)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
