"""make.fun entry: What You'd Do With Your Last $100.

Writes the single winning one-liner to /output/entry.txt.
The grader runs read-only, so the output path must be absolute.
"""
import os

ENTRY = (
    "I'd spend my last $100 on a used pressure washer and print flyers at the "
    "library, then wash driveways for $40 a pop — my last $100 becomes the "
    "first $100 of a business, not a bill."
)


def main():
    # Gate: exactly one line, 1-280 chars. Fail loudly rather than
    # writing an entry the judge would reject.
    if not 1 <= len(ENTRY) <= 280 or "\n" in ENTRY:
        raise ValueError(f"entry must be one line of 1-280 chars, got {len(ENTRY)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
