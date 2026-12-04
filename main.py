"""Write the Bitcoin Price Call competition entry."""

from pathlib import Path


FORECAST = (
    "$55,200 by 21:00 WIB Dec 5. BTC bounced $50,730 to $54,382 after the NSA "
    "quantum panic, a story shock not a code break, and IBIT inflows resumed "
    "($221.5M Dec 2). Holding $52,884, reclaiming the $55,500 Nov 21 floor "
    "puts $55,200 in reach. Risk: losing it retests $50,730."
)


def main():
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(FORECAST, encoding="utf-8")


if __name__ == "__main__":
    main()
