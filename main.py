#!/usr/bin/env python3
"""Bitcoin Price Call entry: writes one <=280-char BTC/USD forecast.

Forecast: BTC/USD at 21:00 WIB (14:00 UTC) on 5 December 2026.
Basis (2026-12-04 ~03:34 UTC snapshot): BTC $52,562 after the Dec 3 crash
flushed $1.8B of longs into a held $50,900 low; IBIT took in $221M, ending
10 days of ETF outflows; Dec 4 printed a higher low near $51,800. Path:
relief retest toward the $55,700 breakdown shelf, stalling midway at
$53,850 under the 91%-priced Dec 9 Fed hike overhang.
"""

import os

TEXT = (
    "$53,850 at 14:00 UTC, 5 Dec. Dec 3 flushed $1.8B of longs into a held "
    "$50,900 low; IBIT took $221M, ending 10 days of ETF outflows. "
    "Leverage cleared, higher low at $51,800: a relief retest toward "
    "$55,700 stalls midway. Hot payroll or a close below $50,800 flips "
    "this to $48,000."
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
