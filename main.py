#!/usr/bin/env python3
"""One Bitcoin price call for next Friday, with one concrete reason.

The call is a fixed string: deterministic output, byte for byte, on
every run. A small gate check runs before anything is written so a
bad edit (too long, blank, multi-line) fails loudly instead of
shipping an invalid entry.
"""

import sys
from pathlib import Path

# Final call: dated, one exact figure, one positioning mechanism.
# Dec 18 is the quarterly BTC options expiry; dealer gamma hedging
# around max pain is the single force expected to pin the close.
ENTRY = (
    "Bitcoin, Fri Dec 18: $94,250 — quarterly options expiry pins "
    "spot near max pain, as dealer gamma hedging sells rallies and "
    "buys dips into the close."
)

GATE_LIMIT = 160


def check_gate(text: str) -> None:
    if not text.strip():
        raise ValueError("entry is blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > GATE_LIMIT:
        raise ValueError(f"entry is {len(text)} chars, gate is {GATE_LIMIT}")


def main(argv: list[str]) -> int:
    check_gate(ENTRY)
    destination = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
