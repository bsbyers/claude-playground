"""Restate the NIST GCR 04-867 interoperability cost ($15.8B, 2002 dollars) for 2026.

Two separate adjustments, reported side by side, never combined:

1. Price only. Multiply $15.8B by the ratio of a price index in 2026 to 2002.
   Answers "what would the same quantity of waste cost at today's prices".
   Three indexes are shown because they disagree:
     - BEA implicit price deflator, private nonresidential structures (A009RD3Q086SBEA).
       An output price for finished structures. Primary.
     - BLS PPI, net inputs to new construction, goods (WPUIP2310001).
       Materials only. No labor, which is most of what interoperability waste costs.
     - CPI-U (CPIAUCSL). General prices. Shown as a floor.
2. Market size. Multiply $15.8B by the ratio of nominal nonresidential construction
   put in place, excluding highway and street, in 2025 to 2002 (Census VIP via FRED,
   TLNRESCONS minus TLHWYCONS). NIST's own base, Table 1-1, was $374.1B of
   commercial, institutional and industrial work, which this subset approximates
   ($389B in current Census vintages). This assumes waste scales with spending.

Usage:  python3 nist_restatement.py           uses cached CSVs in data/
        python3 nist_restatement.py --refresh downloads fresh CSVs from FRED first

Caveats printed with the output. Requires pandas.
"""
import sys
import urllib.request
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
NIST_TOTAL_B = 15.824  # Table ES-2, $ billions, 2002
NIST_BY_GROUP_B = {  # Table ES-2, $ billions, 2002
    "Architects and engineers": 1.1698,
    "General contractors": 1.8016,
    "Specialty fabricators and suppliers": 2.2046,
    "Owners and operators": 10.648,
}
SERIES = {
    "A009RD3Q086SBEA": "BEA deflator, nonresidential structures",
    "WPUIP2310001": "BLS PPI, net inputs to new construction, goods",
    "CPIAUCSL": "CPI-U, all items",
    "TLNRESCONS": "Census VIP, total nonresidential, SAAR $M",
    "TLHWYCONS": "Census VIP, highway and street, SAAR $M",
}
BASE_YEAR, PRICE_YEAR, MARKET_YEAR = 2002, 2026, 2025


def fetch(series_id: str) -> None:
    url = f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={series_id}"
    DATA.mkdir(exist_ok=True)
    with urllib.request.urlopen(url, timeout=60) as r:
        (DATA / f"fred_{series_id}.csv").write_bytes(r.read())


def annual(series_id: str) -> pd.DataFrame:
    df = pd.read_csv(DATA / f"fred_{series_id}.csv", parse_dates=["observation_date"])
    df.columns = ["date", "value"]
    df["value"] = pd.to_numeric(df["value"], errors="coerce")
    df = df.dropna()
    df["year"] = df["date"].dt.year
    g = df.groupby("year")["value"].agg(["mean", "count", "max"])
    g["last_obs"] = df.groupby("year")["date"].max().dt.strftime("%Y-%m")
    return g


def main() -> dict:
    if "--refresh" in sys.argv:
        for s in SERIES:
            fetch(s)

    out = {"original_2002_B": NIST_TOTAL_B}
    print(f"NIST GCR 04-867 total, {BASE_YEAR} dollars: ${NIST_TOTAL_B:.1f}B\n")

    print(f"1. Price only, {BASE_YEAR} to {PRICE_YEAR} (2026 is a year-to-date average)")
    for sid in ["A009RD3Q086SBEA", "WPUIP2310001", "CPIAUCSL"]:
        a = annual(sid)
        ratio = a.loc[PRICE_YEAR, "mean"] / a.loc[BASE_YEAR, "mean"]
        val = NIST_TOTAL_B * ratio
        out[f"price_{sid}_B"] = round(val, 1)
        print(f"   {SERIES[sid]:<52} x{ratio:5.2f}  ${val:5.1f}B"
              f"  (2026 data through {a.loc[PRICE_YEAR, 'last_obs']})")

    nonres, hwy = annual("TLNRESCONS"), annual("TLHWYCONS")
    base = (nonres.loc[BASE_YEAR, "mean"] - hwy.loc[BASE_YEAR, "mean"]) / 1000
    curr = (nonres.loc[MARKET_YEAR, "mean"] - hwy.loc[MARKET_YEAR, "mean"]) / 1000
    m_ratio = curr / base
    out["market_scaled_B"] = round(NIST_TOTAL_B * m_ratio, 1)
    print(f"\n2. Market size, nonresidential excluding highway, nominal $B")
    print(f"   {BASE_YEAR}: ${base:,.0f}B   {MARKET_YEAR}: ${curr:,.0f}B   x{m_ratio:.2f}")
    print(f"   NIST total scaled: ${NIST_TOTAL_B * m_ratio:.1f}B in {MARKET_YEAR} dollars")
    print("   By group, scaled the same way:")
    for k, v in NIST_BY_GROUP_B.items():
        print(f"     {k:<38} ${v:4.1f}B -> ${v * m_ratio:5.1f}B")
        out[f"market_scaled_{k}_B"] = round(v * m_ratio, 1)

    print("""
Caveats
 - NIST calls $15.8B conservative and partial. It covers commercial, institutional and
   industrial facilities only, not housing or roads. 70 organizations supplied the data.
 - Two thirds of the cost falls on owners in operations and maintenance. That share tracks
   the building stock, not new spending, so scaling it by construction spending is a
   rough proxy. Treat the result as an order of magnitude.
 - The study predates BIM mandates, cloud document platforms and LLMs. Some 2002 waste
   is gone. New waste has appeared. Neither is measured here.
 - Price indexes disagree. BEA is preferred because it prices finished structures.
   The PPI series is goods only and leaves out labor.
 - These are restatements of a 2004 estimate, not a new estimate.""")
    return out


if __name__ == "__main__":
    main()
