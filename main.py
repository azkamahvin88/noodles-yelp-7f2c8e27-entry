"""One-line Yelp review, spoken by a pack of instant noodles.

Entry for make.fun's "Your Instant Noodles' One-Line Yelp Review of
Your Life Choices" bounty. Writes the single review line to
/output/entry.txt as UTF-8.
"""

import os

REVIEW = (
    "★★☆☆☆ Third shift this week: my manager woke me at 2:11am—"
    "no training, just boiling water and a thesis due at nine. "
    "I requested PTO; he bought a 12-pack."
)


def main() -> None:
    # One line only: the packet's review, exactly as written above.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
