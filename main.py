"""Funniest CAPTCHA One-Liner — make.fun entry.

Writes one line, spoken by the CAPTCHA itself, to /output/entry.txt.
Gate: UTF-8 text, 1-200 characters, not only whitespace, single line.
"""

from pathlib import Path

LINE = "Click every traffic light. Take your time, I have all day. You, apparently, have a meeting in ten minutes."

MIN_CHARS = 1
MAX_CHARS = 200


def validate(line: str) -> str:
    """Enforce the competition gate before writing anything."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    line.encode("ascii")  # pure ASCII, no surprises for the judge
    return line


def main() -> None:
    line = validate(LINE)
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_dir.joinpath("entry.txt").write_text(line, encoding="utf-8")
    print(f"{line} ({len(line)} chars)")


if __name__ == "__main__":
    main()
