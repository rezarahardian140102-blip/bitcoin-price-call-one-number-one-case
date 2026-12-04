# Bitcoin Price Call: One Number, One Case

This program/v1 competition entry uses only the Python standard library and is
compatible with Python 3.13. It creates `/output` if needed and writes one text
file, `/output/entry.txt`, in UTF-8 with no trailing newline.

The forecast is **BTC/USD $52,500 at 21:00 WIB (14:00 UTC) on 5 December 2026**.
The exact 228-character entry is:

```text
$52,500 BTC/USD at 21:00 WIB (14:00 UTC) Dec 5, 2026. CoinGecko spot $52,041 is below $52,884, weakening the rebound case. Expect a modest recovery; $54,382 and $55,500 are overhead. Risk: a break of $50,730 extends the selloff.
```

The supplied historical case is that BTC crashed on 3 December 2026 from approximately $59.5k to a
$50,730 low following the NSA post-quantum warning, then bounced to $54,382.
The supplied case also cites a $221.5M IBIT inflow on 2 December, a $52,884
realized price, and $55,500 as the 21 November floor. These historical claims
were not independently verified by the spot-price check.

CoinGecko's public BTC/USD API returned $52,041 with an update timestamp of
4 December 2026 at 04:00:28 UTC. This is above $50,730 but below $52,884,
$54,382, $55,500, and the original $55,200 call. The revised target of $52,500
assumes a modest recovery of approximately 0.88% from that quote rather than
the original premise of holding $52,884. A break of $50,730 is the downside risk.
The quote is a fixed snapshot used for this revision; the program needs no network.

Run from the repository root:

```sh
python3 main.py
```

The output is `/output/entry.txt`.
