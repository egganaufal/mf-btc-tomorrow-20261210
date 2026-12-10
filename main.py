#!/usr/bin/env python3
"""BTC Tomorrow: one exact close call for Friday, Dec 11, 2026.

Spot check at build time (2026-12-10 11:16 UTC, Binance BTCUSDT):
BTC traded near $48,187 after a $51,100 rejection the prior day and
a slide through $50,433, with intraday support at $47,505. The call
is bearish continuation: trapped breakout longs are forced out and
that selling carries the close below the $47,505 shelf.
"""

import os
from pathlib import Path

# Level logic: $46,840 sits just above the Dec 9 low near $46,831, the
# first real shelf under today's $47,505 intraday low. A stop cascade
# through $47,505 should travel to that shelf and close on it, rather
# than bounce mid-range with breakout longs still trapped overhead.
CLOSE_USD = 46_840
SHELF_USD = 47_505
TRAP_USD = 50_433

CALL = (
    f"BTC closes Friday, Dec 11 at ${CLOSE_USD:,}, down through "
    f"${SHELF_USD:,}, as forced liquidations of longs trapped above "
    f"${TRAP_USD:,} cascade into thin Friday spot bids."
)


def validate(call: str) -> None:
    """Enforce the gate locally: one English sentence, 1-160 chars."""
    if not 1 <= len(call) <= 160:
        raise ValueError(f"call must be 1-160 characters, got {len(call)}")
    if call.count(".") != 1 or not call.endswith("."):
        raise ValueError("call must be a single sentence")
    if "\n" in call or not call.isascii():
        raise ValueError("call must be one line of plain ASCII text")
    if f"${CLOSE_USD:,}" not in call or "Dec 11" not in call:
        raise ValueError("call must name the dated exact close")


def main() -> None:
    validate(CALL)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        pass
    (out_dir / "entry.txt").write_text(CALL + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
