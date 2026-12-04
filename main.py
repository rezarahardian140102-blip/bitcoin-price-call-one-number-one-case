"""Write the Bitcoin Price Call competition entry."""

from pathlib import Path


FORECAST = (
    "$52,500 BTC/USD at 21:00 WIB (14:00 UTC) Dec 5, 2026. CoinGecko spot "
    "$52,041 is below $52,884, weakening the rebound case. Expect a modest "
    "recovery; $54,382 and $55,500 are overhead. Risk: a break of $50,730 "
    "extends the selloff."
)


def main():
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(FORECAST, encoding="utf-8")


if __name__ == "__main__":
    main()
