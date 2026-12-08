"""Write the office one-liner entry to /output/entry.txt.

Stdlib only. The joke is kept verbatim below; the script validates
its length against the 280-character gate, writes it as UTF-8, and
prints it for a quick visual check.
"""

import os

ENTRY = (
    "I put 'per my last email' in my out-of-office reply, "
    "so even my absence has documentation."
)
LIMIT = 280


def main() -> None:
    text = ENTRY + "\n"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry stays on one line"
    assert len(text) <= LIMIT, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(ENTRY)


if __name__ == "__main__":
    main()
