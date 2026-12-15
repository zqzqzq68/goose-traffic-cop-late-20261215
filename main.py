#!/usr/bin/env python3
"""Write one short, funny excuse for running late to /output/entry.txt."""

import os

LINE = "Sorry I'm late — a goose took over the crosswalk, glared like a traffic cop, and only waved me through once I'd earned it."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
