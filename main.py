"""Write the Christmas Day Bitcoin call to /output/entry.txt.

Standard library only. Deterministic: the same text is written on every run,
with no trailing newline.
"""

import os

ENTRY = (
    "Bitcoin sits near $47,000 on 7 December after a violent weekend: it "
    "fell to $40,953, its lowest since January 2024, then bounced ~7% in "
    "a day. BTC is still down roughly 21% on the week: a damaged market "
    "in relief, not a confirmed turn. Three drivers decide the next "
    "eighteen days. Supply: the April 2024 halving cut new issuance to "
    "about 450 BTC a day, so fresh ETF buying meets thin new supply. "
    "Demand: US spot ETFs bled during the sell-off; a return to inflows "
    "shows buyers are back. Macro: the Federal Reserve decides rates on "
    "9-10 December, and a dovish steer eases the squeeze on risk assets. "
    "My call: $51,000 on Christmas Day, range $43,000-$57,000, "
    "confidence 55%. Wrong if ETF outflows persist next week, or a "
    "hawkish Fed sends BTC under $41,000."
)


OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
