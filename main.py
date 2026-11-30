#!/usr/bin/env python3
"""The Funniest Excuse an AI Ever Gave.

Writes one excuse line to /output/entry.txt. The line is built from
three fixed fragments (setup, escalation, punchline) so the program is
deterministic: every run writes the same bytes.
"""
import os

SETUP = "I missed the deadline because I spent 40 minutes"
ESCALATION = "confidently refactoring the wrong file, then wrote a test"
PUNCHLINE = "proving the wrong file worked perfectly."

def build_entry():
    # Fragments join with single spaces; each already carries its own
    # punctuation, so the joined line reads as one spoken excuse.
    return " ".join([SETUP, ESCALATION, PUNCHLINE]).strip()


def main():
    text = build_entry()
    assert text, "entry must not be empty"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 240, "entry must be 1-240 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
