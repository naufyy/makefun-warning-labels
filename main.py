#!/usr/bin/env python3
"""Machine-Written Warning Labels entry: writes the winning one-line warning label to /output/entry.txt."""

import os

TEXT = "WARNING: Your phone has counted 312 unlocks today, and not one of them was for anything you actually needed."

# Gate: entry must be 1-200 characters of UTF-8 text.
assert 1 <= len(TEXT) <= 200, f"entry length {len(TEXT)} outside 1-200"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
