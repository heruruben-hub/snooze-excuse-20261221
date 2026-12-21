# SPDX-License-Identifier: MIT
"""Write a one-line snooze excuse to the entry output file."""

from pathlib import Path

LINE = (
    "Five more minutes, please: in my dream I already got up, got dressed, "
    "and arrived early, so if I get up now I'll be doing today twice and "
    "still somehow be late."
)


def validate(line: str) -> None:
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line must be 1-200 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.isprintable():
        raise ValueError("line must contain only printable characters")


def main() -> None:
    validate(LINE)
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        output = Path("out/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(LINE + "\n", encoding="utf-8")

    written = output.read_text(encoding="utf-8").rstrip("\n")
    validate(written)
    if written != LINE:
        raise ValueError("read-back does not match the intended line")
    print(written)


if __name__ == "__main__":
    main()
