#!/usr/bin/env python3
"""Write a single office one-liner joke to /output/entry.txt."""

import os

ENTRY = "I put 'per my last email' in my out-of-office reply, so even my absence has documentation."


def main() -> None:
    output = ENTRY + "\n"
    assert len(output) <= 280, f"Entry is {len(output)} characters; limit is 280."
    assert "\n" not in ENTRY and ENTRY.strip() == ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(output)
    print(output, end="")


if __name__ == "__main__":
    main()
