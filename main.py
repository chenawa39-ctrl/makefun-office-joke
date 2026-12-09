#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off.

Writes one original office-life joke, exactly one sentence and under
200 characters, to /output/entry.txt.

The joke's setup leans on a real corporate cliche -- the "bring your
whole self to work" policy -- and the punchline turns it literal: the
whole self walks straight back out the door before lunch.
"""

import os
import sys

# Exactly one sentence: setup, turn, punchline, one full stop.
TEXT = (
    "HR announced a 'bring your whole self to work' policy, "
    "so I brought my whole self home by lunch."
)

MAX_CHARS = 199


def validate(text):
    """Gate: UTF-8 text of 1 to 199 characters, not only white space,
    and exactly one sentence (a single terminal full stop)."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    text.encode("utf-8")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry must be 1 to 199 characters, got %d" % len(text)
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    body = text.strip()
    if not body.endswith("."):
        raise ValueError("entry must end with a full stop")
    if body.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    return text


def main():
    text = validate(TEXT)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(out_path)
    print("characters: %d" % len(text))


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        print("error: %s" % exc, file=sys.stderr)
        sys.exit(1)
