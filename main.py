"""Write a one-line alarm clock review to /output/entry.txt."""

import os

REVIEW = "★★★★★ At 6:30 it shrieks like a debt collector; snooze is a nine-minute loan repaid in compound screaming."
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Validate the gate limits, then write exactly one line."""
    if not 1 <= len(REVIEW) <= 140 or not REVIEW.strip():
        raise ValueError("review must contain 1 to 140 characters")
    if "\n" in REVIEW or "\r" in REVIEW:
        raise ValueError("review must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(REVIEW)
    print(REVIEW)


if __name__ == "__main__":
    main()
