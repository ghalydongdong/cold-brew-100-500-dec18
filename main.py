#!/usr/bin/env python3
"""Entry text (<= 180 chars), written to /output/entry.txt."""
import os

PARTS = (
    '100g coarse coffee + 500g cold water; stir, steep 16h in fridge, paper-filter, dilute 1 part brew + 2 parts water. ',
    'Secret: never squeeze the grounds—bitterness lives in the last drops.',
)
ENTRY = "".join(PARTS)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
