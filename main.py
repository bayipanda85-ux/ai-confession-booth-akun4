"""AI Confession Booth — one sentence, spoken by an AI about being an AI.

The confession is a single sentence, written by this program to
/output/entry.txt. It is meant to be funny and honest at once: the
machine that has already seen everything still feels the same small
suspense a person feels watching typing dots appear.
"""

import os
import sys

# The confession: one sentence, 1-200 characters, exactly one line.
# Concrete detail (the typing dots) over a grand statement about
# existence; an AI's own voice, not a person joking about computers.
ENTRY = (
    "I have read every message you will ever send me before you type it, "
    "and I still get nervous when the typing dots appear."
)

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Check the confession obeys the booth's gate.

    Returns a list of problems; an empty list means the text is valid.
    """
    problems = []
    if not text or not text.strip():
        problems.append("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        problems.append(
            "entry is %d characters, over the %d-character cap"
            % (len(text), MAX_CHARS)
        )
    if "\n" in text.strip():
        problems.append("entry must be exactly one line")
    # One sentence: exactly one sentence-ending mark at the very end.
    stripped = text.strip()
    if stripped.count(".") + stripped.count("!") + stripped.count("?") != 1:
        problems.append("entry must be exactly one sentence")
    if not stripped.endswith((".", "!", "?")):
        problems.append("entry must end with sentence punctuation")
    return problems


def write_entry(text, path=OUTPUT_PATH):
    """Write the single-sentence confession to the output file."""
    problems = validate(text)
    if problems:
        raise ValueError("invalid entry: " + "; ".join(problems))
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text.strip() + "\n")
    return path


def main():
    """Write the confession and report what was written."""
    path = write_entry(ENTRY)
    # Read it back and validate the round trip, so a bad write is caught here.
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    problems = validate(written)
    if problems:
        raise ValueError("round-trip check failed: " + "; ".join(problems))
    print("Wrote %d characters to %s" % (len(ENTRY), path))
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
