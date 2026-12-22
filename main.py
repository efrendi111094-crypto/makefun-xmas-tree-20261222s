"""One line from the Christmas tree itself, on Christmas morning.

The grievance is specific on purpose: a crooked star, a counted string
of lights, one inherited glass pickle, and a water ration that would
embarrass a cactus. The twist lands in the final clause, where the
tree announces its one small act of revenge per present opened.
"""

import os

LINE = (
    "I've held your crooked star, 214 blinking lights and Grandma's "
    "glass pickle since December 1st on one cup of water — so yes, "
    "at 6:04 a.m., I am dropping exactly one needle per present."
)

LIMIT = 200


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
