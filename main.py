"""Writes the cold brew recipe entry to the output file."""

import os

PARTS = (
    "100g coarse coffee + 500g cold water; stir, steep 16h in fridge, ",
    "paper-filter, dilute 1 part brew + 2 parts water. ",
    "Secret: never squeeze grounds—bitterness hides in last drops.",
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write("".join(PARTS))


if __name__ == "__main__":
    main()
