#!/usr/bin/env python3
"""BTC Tomorrow one-line call. Writes a single exact-close sentence to /output/entry.txt.

Mechanism named in the call: BLS Nov core CPI printed +0.2% MoM on Dec 10, 2026,
in line with forecast (CNBC, Dec 10 2026), after a hawkish unanimous +25bp FOMC
hike on Dec 9 (CNBC/Reuters, Dec 9 2026). US spot BTC ETFs posted a third
straight inflow day on Dec 9 (+$177.1M net; FBTC +$130.1M, IBIT +$60.9M),
three-day total ~$809M bought while BTC traded $48,000-$50,000
(CryptoBriefing/BSCN citing Farside/SoSoValue, Dec 10 2026). Spot accessed
2026-12-10T23:39Z: BTC/USD $47,070 (Coinbase), BTCUSDT $47,099 (Binance).
The $48,000 close is the measured floor of that inflow range, not a field anchor.
"""
import os

TEXT = (
    "BTC/USD closes tomorrow at $48,000: Nov core CPI printed 0.2% as forecast "
    "on Dec 10, after three straight days of FBTC-led ETF inflows ended Dec 9."
)  # exact-close call: realized Dec 10 print, no conditional hedge


def main() -> None:
    text = TEXT.strip()
    assert 1 <= len(text) <= 160, len(text)
    assert "\n" not in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
