#!/usr/bin/env python3
"""Bitcoin Price Call entry: writes one <=280-char BTC/USD forecast.

Forecast: BTC/USD at 21:00 WIB (14:00 UTC) on 5 December 2026.
Basis (2026-12-05 11:43 UTC snapshot): BTC $43,811 after Dec 4 broke
$50,000 and flushed $3.91B of liquidations into a $42,000 low; payrolls
fell 6,000 against +90,000 expected and spot ETFs bled $1.25B in two
days. Path: forced selling climaxed, thin Saturday books lift price
toward Friday's $45,500 close, stalling under $46,000 at $44,850.
"""

import os

TEXT = (
    "$44,850 at 14:00 UTC, 5 Dec. Payrolls fell 6,000; Dec 4 flushed "
    "$3.91B in liquidations to $42,000, IBIT leading a $1.25B two-day "
    "ETF bleed. Flush done, thin Saturday books: a bounce toward "
    "Friday's $45,500 close stalls under $46,000. Below $42,000, "
    "margin calls open $39,000."
)

MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert len(text) <= MAX_CHARS, f"entry text is {len(text)} chars, limit {MAX_CHARS}"
    assert "$" in text and "14:00 UTC" in text, "entry must name a price and the target hour"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    fd = os.open(OUTPUT_PATH, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, text.encode("utf-8"))
    finally:
        os.close(fd)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
