#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow: Dec 6 close.

Writes the BTC/USD forecast for the close of 6 December 2026 to
/output/entry.txt, exactly as written, no trailing newline, UTF-8.
"""
import os

FORECAST = "$45,800 at the Dec 6 close. The flush is spent: volume fell from ~3,000 to ~260 BTC, and the quantum warning is long-term fear, not imminent, so BTC retraces toward $46,000, still below the $52,500 realized price. Below $42,500 reopens $40,000; above $48,000, a stronger bounce."

# Self-check: 1-280 chars, non-blank, and it must name the Dec 6 close.
def forecast_ready(text):
    n = len(text)
    return 0 < n < 281 and bool(text.strip()) and "Dec 6 close" in text

if not forecast_ready(FORECAST):
    raise SystemExit("tomorrow-close forecast is outside the 1-280 char gate")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORECAST)


if __name__ == "__main__":
    main()
