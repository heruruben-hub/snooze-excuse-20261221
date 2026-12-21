# SPDX-License-Identifier: MIT
"""Write a one-line snooze excuse to the entry output file."""

import unicodedata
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
    if line != line.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    if "  " in line:
        raise ValueError("line must not contain double spaces")
    if any(char.isspace() and char != " " for char in line):
        raise ValueError("line must use plain spaces only, no tabs or other whitespace")
    for char in line:
        category = unicodedata.category(char)
        # Reject control (Cc), format (Cf, e.g. zero-width / bidi marks),
        # surrogate (Cs), private-use (Co), and unassigned (Cn) characters,
        # plus line/paragraph separators (Zl/Zp) that could fake extra lines.
        if category in {"Cc", "Cf", "Cs", "Co", "Cn", "Zl", "Zp"}:
            raise ValueError(
                f"line must not contain control or format character U+{ord(char):04X}"
            )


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
