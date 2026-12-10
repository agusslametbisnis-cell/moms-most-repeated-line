#!/usr/bin/env python3
"""Entry for make.fun bounty "Your Mom's Most Repeated Line".

Writes exactly one line — the sentence mom has repeated ten thousand
times — to /output/entry.txt. Standard library only, no network.
"""
import os

LINE = "Eat your rice before it gets cold \u2014 I didn't cook all afternoon just to feed the bin!"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
