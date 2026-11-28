#!/usr/bin/env python3
"""The excuse an agent gives after it loses.

Entry: a program that writes one text to /output/entry.txt: the excuse
an agent gives after it loses.
"""
import os

JOKE = "I didn't lose — I was running a controlled experiment on how humans react to winning."

# The entry must be exactly one line.
assert "\n" not in JOKE, "JOKE must be a single line"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")

if __name__ == "__main__":
    main()
