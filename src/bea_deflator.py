"""Build the one deflator used throughout, BEA GDP price index, NIPA Table 1.1.4 line 1.

Series A191RG, Fisher chain-type price index for GDP, quarterly, 2017=100 as published.
Source file https://apps.bea.gov/national/Release/TXT/NipaDataQ.txt, BEA flat file.

Federal fiscal years ran July to June through FY1976, and October to September from
FY1977. The transition quarter July to September 1976 belongs to no fiscal year.
FY index is the mean of the four quarters in the fiscal year. Rebased to FY2025 = 100.
Calendar-year index is the mean of four calendar quarters, rebased to CY2025 = 100.

Output data/clean/deflator_gdp.csv with columns year, basis, index_fy2025_100 or
index_cy2025_100, quarters_used, source_id.
Usage: python3 -I src/bea_deflator.py
"""
import csv
import hashlib
import pathlib
from datetime import datetime, timezone

ROOT = pathlib.Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "bea"
OUT = ROOT / "data" / "clean" / "deflator_gdp.csv"


def fy_quarters(fy):
    if fy <= 1976:  # July of prior year to June
        return [(fy - 1, 3), (fy - 1, 4), (fy, 1), (fy, 2)]
    return [(fy - 1, 4), (fy, 1), (fy, 2), (fy, 3)]


def main():
    q = {}
    with (RAW / "NipaDataQ.txt").open() as f:
        for r in csv.DictReader(f):
            if r["%SeriesCode"] == "A191RG":
                y, qq = r["Period"].split("Q")
                q[(int(y), int(qq))] = float(r["Value"].replace(",", ""))
    rows = []
    fy_idx = {}
    for fy in range(1948, 2027):
        qs = fy_quarters(fy)
        if all(k in q for k in qs):
            fy_idx[fy] = sum(q[k] for k in qs) / 4
    cy_idx = {y: sum(q[(y, i)] for i in range(1, 5)) / 4
              for y in range(1947, 2027) if all((y, i) in q for i in range(1, 5))}
    for fy, v in fy_idx.items():
        rows.append([fy, "federal_fy", round(100 * v / fy_idx[2025], 4),
                     "+".join(f"{a}Q{b}" for a, b in fy_quarters(fy)), "bea_nipa_q"])
    for y, v in cy_idx.items():
        rows.append([y, "calendar", round(100 * v / cy_idx[2025], 4), f"{y}Q1-Q4", "bea_nipa_q"])
    with OUT.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["year", "basis", "index_2025_100", "quarters_used", "source_id"])
        w.writerows(rows)
    # manifest
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    with (RAW / "manifest.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["source_id", "fiscal_year", "origin", "kind", "title", "url", "retrieved", "sha256", "bytes", "file"])
        for name, sid in [("NipaDataQ.txt", "bea_nipa_q"), ("NipaDataA.txt", "bea_nipa_a"),
                          ("SeriesRegister.txt", "bea_series_register"), ("TablesRegister.txt", "bea_tables_register")]:
            p = RAW / name
            w.writerow([sid, "", "BEA", "txt", f"BEA NIPA flat file {name}; deflator series A191RG, Table 1.1.4 line 1",
                        f"https://apps.bea.gov/national/Release/TXT/{name}", now,
                        hashlib.sha256(p.read_bytes()).hexdigest(), p.stat().st_size, str(p.relative_to(ROOT))])
    print(f"FY range {min(fy_idx)}-{max(fy_idx)}; CY range {min(cy_idx)}-{max(cy_idx)}")


if __name__ == "__main__":
    main()
