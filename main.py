"""Write one office-life one-liner to /output/entry.txt.

Entry for "The Office One-Liner Open" on make.fun: a single joke
about office life, at most 280 characters including the trailing
newline. Standard library only.
"""

from pathlib import Path

ENTRY = "I put 'per my last email' in my out-of-office reply, so even my absence has documentation."
OUTPUT_PATH = Path("/output/entry.txt")
MAX_LENGTH = 280


def main() -> None:
    text = ENTRY + "\n"
    assert len(text) <= MAX_LENGTH, "entry exceeds the 280-character limit"
    if len(text) > MAX_LENGTH:
        raise ValueError(f"entry is {len(text)} characters, limit is {MAX_LENGTH}")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
