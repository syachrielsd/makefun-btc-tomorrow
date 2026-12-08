#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins -- make.fun entry.

Writes a one-to-two-sentence BTC call for tomorrow (9 Dec 2026):
direction, key catalyst, exact invalidation level.
Stdlib only. Deterministic: the same bytes on every run.
The call is embedded in this file, so there are no external sources
to resolve; the program never reads process.cwd() or the network.
"""
import os

CALL = (
    "Bitcoin breaks $48,730 and runs to $51,833, its realized price, tomorrow "
    "after the Fed's 14:00 ET decision delivers the expected 25bp with a steady "
    "2027 path. A daily close below $45,840 kills the call."
)

# Tournament winner (C25 of 26 candidates, see candidates.md): one direction,
# one two-level path (Monday high $48,730, realized price $51,833), exact
# invalidation (daily close below Monday low $45,840), named 24h catalyst
# (FOMC decision Wed 9 Dec 2026, 14:00 ET, expected 25bp hike) with a stated
# mechanism. Grounded 8 Dec 2026 ~18:20 UTC: CoinGecko $47,502, Kraken
# $47,383.90; ETF inflows $214M on Dec 7 after $1.8B of outflows.


def main():
    # Gate self-check: the sealed scorer accepts 1-400 chars of UTF-8 text.
    if not 1 <= len(CALL) <= 400:
        raise SystemExit("call outside 1-400 char gate: %d" % len(CALL))
    if CALL != CALL.strip() or not CALL:
        raise SystemExit("call has leading/trailing whitespace or is empty")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(CALL)


if __name__ == "__main__":
    main()
