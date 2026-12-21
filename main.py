"""Write the AI stocks vs Bitcoin one-line entry."""
from pathlib import Path

LINE = "Bitcoin beats AI stocks over the next 12 months: AI must earn its valuation, Bitcoin only needs scarce supply meeting ETF demand—cash flows disappoint, scarcity compounds."

def main() -> None:
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert LINE.strip() and "\n" not in LINE
    assert "Bitcoin" in LINE and "AI stocks" in LINE
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    read_back = out.read_text(encoding="utf-8")
    assert read_back == LINE
    assert 1 <= len(read_back) <= 180
    print(f"Wrote {len(read_back)} characters to {out}")
    print(read_back)

if __name__ == "__main__":
    main()
