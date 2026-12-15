#!/usr/bin/env python3
"""Deterministic make.fun entry: writes the final text to entry.txt."""
import os

ENTRY = "Sorry, my laptop updated at 8:59 and chose violence; I'm in now and it says 4%."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
