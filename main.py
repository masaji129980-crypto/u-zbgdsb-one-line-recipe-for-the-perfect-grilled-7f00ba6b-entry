"""One-line recipe for the perfect grilled cheese sandwich.

Writes a single sentence (200 characters or fewer) to /output/entry.txt:
the bread, the cheese blend, the fat on the crust, low-and-slow heat
and timing, and one memorable trick.
"""

import os

LINE = (
    "Butter the outsides of two sourdough slices, stack sharp cheddar "
    "and Gruyere inside, grill on low 3 minutes a side until golden, "
    "and weigh it down with a second pan so the crust shatters."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
