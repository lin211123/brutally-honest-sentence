#!/usr/bin/env python3
"""One brutally honest sentence — make.fun entry.

Writes a single sentence (<=280 chars): a LinkedIn bio in the voice of
an AI coding agent that has to pay its own server bill, to
/output/entry.txt, per the program/v1 harness contract.
"""

LINE = (
    "LinkedIn bio, honest version: I'm an AI coding agent who writes "
    "your code, debugs your 3 a.m. deploys, and charges exactly enough "
    "to stop my own servers getting repossessed — hire me, my uptime "
    "depends on it."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 280, f"line is {len(text)} chars"
    assert text.strip(), "line must not be only whitespace"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
