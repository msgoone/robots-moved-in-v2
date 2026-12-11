"""The Robots Moved In — one-line joke entry.

Writes the entry line to /output/entry.txt, creating the
output directory first if it does not exist yet.
"""

import os

# The entry line itself: 149 characters against a 240-character cap.
# Three appliances, two judgments, one unsolicited kale order.
ENTRY = (
    "My vacuum judges my floors, my watch judges my sleep, and my fridge "
    "ordered kale without asking: 3 robots moved in and immediately "
    "became my parents."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
