#!/usr/bin/env python3
"""One-line roast of the gadget used every day.

Entry: a program that writes one text to /output/entry.txt: a one-line
roast of the gadget you use every day.
"""
import os

JOKE = "My phone has 5G, 12GB of RAM, and still takes three seconds to open the camera — fast enough to miss every moment that matters."

# The entry must be exactly one line.
assert "\n" not in JOKE, "JOKE must be a single line"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")

if __name__ == "__main__":
    main()
