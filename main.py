#!/usr/bin/env python3
"""Write one text message from an empty coffee mug at 3 PM."""

import os

TEXT = (
    "It's 3 PM. Your mug here. You've refilled your water bottle twice "
    "while I lick old cinnamon off my own walls. Refill, please. "
    "We're professionals."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
