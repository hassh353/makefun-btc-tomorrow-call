#!/usr/bin/env python3
"""Emit a single, exact BTC/USD close call for tomorrow."""
import os, sys

MAX_CHARS, OUTPUT_PATH = 160, "/output/entry.txt"

def entry_text():
    return ("BTC closes tomorrow at $46,850 as sellers defend the rejected "
            "$51,100 high and press the $47,505 low into a decisive breakdown.")

def char_count(text): return len(text)

def validate(text):
    if not text or "\n" in text:
        raise ValueError("entry must be exactly one non-empty line")
    if not 1 <= char_count(text) <= MAX_CHARS:
        raise ValueError(f"entry length {char_count(text)} exceeds {MAX_CHARS}")

def write_entry(text, path=OUTPUT_PATH):
    for target in (path, os.path.join(os.getcwd(), "entry.txt")):
        try:
            os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(text + "\n")
            return target
        except OSError:
            continue
    raise OSError("could not write entry to any location")

def main():
    text = entry_text()
    validate(text)
    print(text)
    print(f"characters: {char_count(text)}/{MAX_CHARS} -> {write_entry(text)}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
