#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow: Dec 6 close.

Writes the BTC/USD forecast for the close of 6 December 2026 to
/output/entry.txt, exactly as written, no trailing newline, UTF-8.
"""
import os

FORECAST = "$45,200 at the Dec 6 close. BTC rebounded from $42,500 and held above $45,000 on the pullback, so I expect it to trade near that level rather than extend the bounce."

# Gate: length inside 1-280, non-blank, starts with the forecast price.
PRICE_TAG = "$45,200"
MIN_CHARS, MAX_CHARS = 1, 280
chars = len(FORECAST)
good = MIN_CHARS <= chars <= MAX_CHARS and FORECAST.startswith(PRICE_TAG) and FORECAST.strip()
if not good:
    raise SystemExit("dec-6-close entry fails the gate")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORECAST)


if __name__ == "__main__":
    main()
