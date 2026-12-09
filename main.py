"""A dog's one-line Yelp review of the vacuum cleaner.

Writes the single best review to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic: the same review on every run. Python 3.13 stdlib only.
"""

import os

REVIEW = (
    "\u2605\u2606\u2606\u2606\u2606 The vacuum rolls into my living room screaming, eats my crumbs, "
    "my sock, and all the good smells, then hides in the closet like "
    "it did nothing. One star. I have already peed on its wheel."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")
    print(REVIEW)


if __name__ == "__main__":
    main()
