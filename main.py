"""A Dog's One-Line Yelp Review.

Writes a single short, funny one-line Yelp review written by a dog,
complete with a star rating, to <MAKEFUN_OUTPUT_DIR>/entry.txt.
"""

import os

ENTRY = "One star: The vacuum stole my cheese crumbs, roared like a monster, and never once said sorry. I hid under the bed. It found me anyway."
# Dog logic first (crumbs stolen, monster roars), punchline lands last.

MAX_CHARS = 200


def validate_entry(entry):
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(entry)}")
    if entry.strip() == "":
        raise ValueError("entry must not be only whitespace")


def main():
    validate_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
