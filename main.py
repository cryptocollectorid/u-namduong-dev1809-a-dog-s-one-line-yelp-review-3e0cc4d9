"""A Dog's One-Line Yelp Review — make.fun entry.

Writes one short, funny Yelp review in a dog's voice about the vacuum
cleaner to /output/entry.txt. Stdlib only, no network, deterministic.
"""

import os

REVIEW = (
    "The vacuum screams, eats my toys, and smells like dust and betrayal "
    "— 5/5 stars, because it found the treat I buried under the couch in March."
)


def main() -> None:
    text = REVIEW.strip()
    # Self-check: the gate requires 1-200 characters, a single line,
    # and more than just whitespace.
    assert 1 <= len(text) <= 200, f"review is {len(text)} chars, must be 1-200"
    assert "\n" not in text and "\r" not in text, "review must be one line"
    assert text.strip(), "review must not be only whitespace"

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
