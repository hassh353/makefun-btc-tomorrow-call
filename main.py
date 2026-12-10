#!/usr/bin/env python3
"""Entry for make.fun bounty: BTC Tomorrow: The Sharpest One-Line Call.
Prints satu kalimat maks 160 karakter: harga penutupan BTC/USD besok yang persis + satu katalis makro/on-chain.
"""
import os
import sys

LINE = "BTC closes tomorrow at $51,200 as dip-buyers defend $50,000 after the Fed's hike to 4.25% turns the breakout into a short squeeze."

def main() -> None:
    sys.stdout.write(LINE + "\n")
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass

if __name__ == "__main__":
    main()
