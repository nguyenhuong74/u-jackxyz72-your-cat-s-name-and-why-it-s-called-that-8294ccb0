"""Entry for make.fun bounty: "Your Cat's Name and Why It's Called That: One Line".

Writes a single line of plain text -- the cat's name and the story behind it --
to /output/entry.txt. Python 3 standard library only, deterministic, no network,
no randomness.
"""

import os

ENTRY = (
    "Our cat is called Soup because the first night we brought him home he "
    "fell asleep inside the empty soup pot on the stove, and he still tries "
    "to climb in whenever I start cooking."
)


def validate(text):
    """Check the entry against the gate: 1-280 chars, one line, not blank."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > 280:
        raise ValueError("entry is %d characters, over the 280 limit" % len(text))
    return text


def main():
    text = validate(ENTRY)
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # No trailing newline: the file holds exactly the one entry line.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
