#!/usr/bin/env python3
"""Entry for make.fun bounty "Your Mom's Most Repeated Line".

Writes exactly one line — the sentence mom has repeated ten thousand
times — to /output/entry.txt. Standard library only, no network.
"""
import os

LINE = "Eat your rice before it gets cold \u2014 I didn't cook all afternoon just to feed the bin!"

# Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 200
# characters, not only white space, and exactly one line.
MIN_CHARS = 1
MAX_CHARS = 200

def validate(line):
    if not isinstance(line, str):
        raise TypeError("entry must be a str")
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    line.encode("utf-8")  # must be valid UTF-8 text
    return line

def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
