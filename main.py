"""Entry program for the make.fun bounty
"One-Star Review, Written by the Cat".

Writes the review text to the output path given by the OUTPUT_PATH
environment variable (default /output/entry.txt).
"""

import os

REVIEW = (
    "He bought a $400 chair, gave me the box, then sits on my keyboard "
    "during every video call. I live here too."
)

# The entry: a one-star review written by a house cat about its owner's
# work-from-home setup. The comic idea is the upgrade that was never for
# the cat — a $400 chair for the human, the cardboard box for the cat —
# capped by the owner sitting on the cat's keyboard during every video
# call, and a closing line ("I live here too.") that lands the joke.
# The gate requires 1-130 characters of UTF-8 text, so the program
# refuses to write anything blank or over the limit.


def main() -> None:
    if not REVIEW.strip():
        raise ValueError("review text must not be blank")
    if len(REVIEW) > 130:
        raise ValueError(
            f"review text is {len(REVIEW)} characters, over the 130 limit"
        )
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
