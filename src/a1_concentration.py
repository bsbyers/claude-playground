"""PREREG A1. Concentration of DoD prime contract dollars, FY1958 onward.

DD350 era, data/clean/dtic100_companies.csv and dtic100_years.csv.
  Denominator is the grand total each report prints for its percent column.
  CR-N sums the N largest company totals as transcribed.
  HHI lower bound uses top-100 shares only. Upper bound adds (residual share) x (share of
  the 100th firm), the most the unlisted firms could add.
FPDS era, data/clean/fpds_family_year.csv.gz.
  Denominator is total net DoD obligations in scope. Pooled placeholder awardees are
  kept in the denominator and excluded from ranking.

Output outputs/figures/a1_concentration.csv, one row per fiscal year x era x basis x scope.
Shares are percent of denominator. HHI on percent shares, 0 to 10,000.

Usage: python3 -I src/a1_concentration.py
"""
import pathlib
import re

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
PLACEHOLDER = re.compile(r"MISCELLANEOUS|UNDISCLOSED|^UNIDENTIFIED$|^ALL_OTHER$|^MULTIPLE RECIPIENTS|REDACTED")


def measures(shares, denom_share_listed=None):
    """shares: firm shares in percent, any order. Returns dict of CR-N and HHI bounds."""
    s = sorted(shares, reverse=True)
    out = {f"cr{n}": round(sum(s[:n]), 3) for n in (5, 10, 25, 100)}
    top = s[:100]
    lower = sum(x * x for x in top)
    resid = max(0.0, 100 - sum(top))
    upper = lower + resid * (top[-1] if top else 0)
    out["hhi_lower"] = round(lower, 1)
    out["hhi_upper"] = round(upper, 1)
    return out


def dd350():
    c = pd.read_csv(ROOT / "data/clean/dtic100_companies.csv")
    y = pd.read_csv(ROOT / "data/clean/dtic100_years.csv").set_index("fiscal_year")
    rows = []
    for fy, g in c.groupby("fiscal_year"):
        denom = y.loc[fy, "grand_total_musd"]
        if pd.isna(denom) or g.dollars_lo_musd.isna().any():
            continue
        m = measures(list(100 * g.dollars_lo_musd / denom))
        mh = measures(list(100 * g.dollars_hi_musd / denom))
        m["range_width_max"] = round(max(abs(mh[k] - m[k]) for k in ("cr5", "cr10", "cr25", "cr100")), 4)
        m.update(fiscal_year=fy, era="DD350_awards", basis="report_parent", scope="all",
                 denominator_usd=denom * 1e6, top100_printed_usd=y.loc[fy, "top100_musd"] * 1e6,
                 n_ranked=len(g))
        rows.append(m)
    return rows


def fpds():
    d = pd.read_csv(ROOT / "data/clean/fpds_family_year.csv.gz")
    rows = []
    for (fy, basis, scope), g in d.groupby(["fiscal_year", "basis", "scope"]):
        denom = g.net_obligation_usd.sum()
        firms = g[~g.family.astype(str).str.contains(PLACEHOLDER)]
        sh = list(100 * firms.net_obligation_usd / denom)
        m = measures(sh)
        m.update(fiscal_year=fy, era="FPDS_obligations", basis=basis, scope=scope,
                 denominator_usd=round(denom, 2), top100_printed_usd=None, n_ranked=len(firms))
        rows.append(m)
    return rows


def main():
    out = pd.DataFrame(dd350() + fpds())
    cols = ["fiscal_year", "era", "basis", "scope", "cr5", "cr10", "cr25", "cr100", "hhi_lower", "hhi_upper",
            "denominator_usd", "top100_printed_usd", "n_ranked", "range_width_max"]
    out = out[cols].sort_values(["era", "basis", "scope", "fiscal_year"])
    (ROOT / "outputs/figures").mkdir(parents=True, exist_ok=True)
    out.to_csv(ROOT / "outputs/figures/a1_concentration.csv", index=False)
    print(out[(out.scope == "all") & (out.basis.isin(["report_parent", "contemporaneous_parent"]))]
          [["fiscal_year", "era", "cr5", "cr10", "cr25", "cr100", "hhi_lower"]].to_string(index=False))


if __name__ == "__main__":
    main()
