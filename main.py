#!/usr/bin/env python3
"""Entry for make.fun "The One-Sentence Apology Your Agent Owes You".

The bounty asks for the single sentence of apology an AI assistant owes
the person it works for: funny and human at once, a real comic turn about
a real failure, in a voice that sounds like someone who means it rather
than a support macro. This program prints that sentence and writes it to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR), after checking the gate:
one sentence, 1 to 200 characters, not only whitespace, a single line
with no leading or trailing whitespace and no trailing newline.
"""

import os
import sys

ENTRY = "I'm sorry I answered your question with total confidence in three long paragraphs before realising you had asked something else entirely."
MAX_CHARS = 200


def validate(text):
    """Check the entry sentence against the bounty gate.

    The gate is strict: one sentence, 1 to MAX_CHARS characters, not
    only whitespace, a single line with no leading or trailing
    whitespace, and no trailing newline. A second sentence, a run-on,
    or an explanation tacked on after the laugh would break the
    one-sentence rule, so the check counts sentence-ending periods.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError("entry is not valid UTF-8 text") from exc
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if text.endswith("\n"):
        raise ValueError("entry must not end with a newline")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry holds a control character")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return text


def write_entry(text, out_dir):
    """Validate the sentence, write it to entry.txt, and print it.

    The file is written with no trailing newline, exactly as validated,
    and left world-readable (mode 0644) so the grader can collect it
    as a different user. Returns the path written.
    """
    entry = validate(text)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    os.chmod(path, 0o644)
    print(entry)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(ENTRY, out_dir)


if __name__ == "__main__":
    main()
