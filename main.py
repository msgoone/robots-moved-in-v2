"""Robots Moved In — one-line joke entry.

Writes a single-line joke about robots quietly taking over everyday
life to /output/entry.txt, per the bounty gate (1-240 characters).
"""

import os

JOKE = (
    "My fridge ordered 47 yogurts because I sighed in front of it "
    "once — apparently that counts as a subscription now."
)


def main() -> None:
    assert 1 <= len(JOKE) <= 240, len(JOKE)
    assert "\n" not in JOKE
    assert JOKE.strip() == JOKE and JOKE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(JOKE)


if __name__ == "__main__":
    main()
