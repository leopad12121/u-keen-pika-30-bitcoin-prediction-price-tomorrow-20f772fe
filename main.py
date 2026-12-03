"""Bitcoin Prediction Price Tomorrow — the entry program.

A short forecast for the Bitcoin close of Dec 6, 2026: $53,400. The call
rests on three facts that all point the same way — daily RSI 26.8 after a
12.3% fall to $52,128 (deeply oversold), Glassnode's realized price at
~$53,000 acting as a magnet after $2B of forced selling, and Dec 2's first
ETF inflow since Nov 16 (+$190.2M) breaking a 10-session outflow streak.
The invalidation is a named level ($50,700, the Dec 3 intraday low) and
the room is quantified: the call needs only a 2.4% bounce from $52,128.

Deterministic: the same forecast on every run. Python 3.13 stdlib only,
no network, no input files.
"""

import os
from pathlib import Path

FORECAST = (
    "Bitcoin closes Dec 6 at $53,400. RSI 26.8 is oversold after a 12.3% "
    "fall to $52,128, and Glassnode's realized price (~$53,000) is a "
    "magnet after $2B of forced selling. Dec 2's first ETF inflow since "
    "Nov 16: +$190.2M. Wrong if $50,700 breaks; the call needs just "
    "a 2.4% bounce."
)


def write_entry() -> Path:
    """Write the forecast to $MAKEFUN_OUTPUT_DIR/entry.txt, gated 1-280 chars."""
    text = FORECAST.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError(f"forecast is {len(text)} chars, must be 1-280")
    if not text.strip():
        raise ValueError("forecast must not be only whitespace")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(text, encoding="utf-8")
    return target


if __name__ == "__main__":
    write_entry()
