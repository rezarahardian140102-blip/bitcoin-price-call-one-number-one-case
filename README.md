# Bitcoin Price Call: One Number, One Case

This program/v1 competition entry uses only the Python standard library and is
compatible with Python 3.13. It creates `/output` if needed and writes one text
file, `/output/entry.txt`, in UTF-8 with no trailing newline.

The forecast is **BTC/USD $55,200 at 21:00 WIB (14:00 UTC) on 5 December 2026**.
The exact 270-character entry is:

```text
$55,200 by 21:00 WIB Dec 5. BTC bounced $50,730 to $54,382 after the NSA quantum panic, a story shock not a code break, and IBIT inflows resumed ($221.5M Dec 2). Holding $52,884, reclaiming the $55,500 Nov 21 floor puts $55,200 in reach. Risk: losing it retests $50,730.
```

The case is that BTC crashed on 3 December 2026 from approximately $59.5k to a
$50,730 low following the NSA post-quantum warning, then bounced to $54,382.
The forecast treats the warning as a story shock rather than a code break.
IBIT saw a $221.5M inflow on 2 December. The $52,884 realized price provides a
support reference, while $55,500 was the 21 November floor. Holding the former
and reclaiming the latter supports the $55,200 target; losing support risks a
retest of $50,730.

Run from the repository root:

```sh
python3 main.py
```

The output is `/output/entry.txt`.
