"""Aggregate USAspending award data archive files for DoD contracts, FY2007 onward.

Source. https://files.usaspending.gov/award_data_archive/FY{fy}_097_Contracts_Full_{stamp}.zip
These are transaction-level FPDS records for awarding agency 097, Department of Defense,
split by action_date fiscal year.

Output per fiscal year, data/interim/usaspending/dod_contracts_fy{fy}.csv.gz, with net
federal_action_obligation summed by

    fiscal_year, funding_is_dod, parent_id, parent_name, parent_name_raw, recipient_id,
    recipient_name, recipient_name_raw, psc_key, pricing_code, award_type_code, research_code, commercial_code

- Net obligations. Deobligations are negative transactions and are kept, so sums are net.
  Gross positive and gross negative are also kept.
- *_raw names are as reported on the transaction, so they are contemporaneous. The
  non-raw names and the parent UEI are backfilled from current registrations, for example
  FY2010 Sikorsky under RTX CORPORATION, and must not be used for contemporaneous roll-up.
- parent_id is recipient_parent_uei, else recipient_parent_duns, prefixed U: or D:.
- psc_key is the full PSC for R&D codes, first character A, so the old 4th-character stage
  code survives, and the first character otherwise. Numeric first character means product.
- funding_is_dod flags funding_agency_code 097. Awarding agency is always 097 in these files.

The zip is hashed, logged in data/raw/usaspending/manifest.csv, and deleted after
aggregation because each is about 1 GB. The URL carries the snapshot date.

Usage: python3 -I src/usaspending_dod_aggregate.py 2024 2025 ...
"""
import csv
import gzip
import hashlib
import io
import pathlib
import subprocess
import sys
import time
import zipfile
from collections import defaultdict
from datetime import datetime, timezone

ROOT = pathlib.Path(__file__).resolve().parents[1]
BULK = ROOT / "data" / "raw" / "usaspending" / "bulk"
MAN = ROOT / "data" / "raw" / "usaspending" / "manifest.csv"
OUT = ROOT / "data" / "interim" / "usaspending"
STAMP = "20261106"
csv.field_size_limit(10**9)

KEEP = ["action_date_fiscal_year", "awarding_agency_code", "funding_agency_code",
        "recipient_uei", "recipient_duns", "recipient_name", "recipient_name_raw",
        "recipient_parent_uei", "recipient_parent_duns", "recipient_parent_name", "recipient_parent_name_raw",
        "product_or_service_code", "type_of_contract_pricing_code", "award_type_code",
        "research_code", "commercial_item_acquisition_procedures_code",
        "federal_action_obligation"]


def download(fy):
    name = f"FY{fy}_097_Contracts_Full_{STAMP}.zip"
    url = f"https://files.usaspending.gov/award_data_archive/{name}"
    dest = BULK / name
    BULK.mkdir(parents=True, exist_ok=True)
    if not dest.exists():
        for i in range(5):
            r = subprocess.run(["curl", "-sS", "--fail", "-o", str(dest) + ".part", url])
            if r.returncode == 0:
                break
            time.sleep(2 ** i)
        else:
            raise RuntimeError(f"download failed {url}")
        (BULK / (name + ".part")).rename(dest)
    return url, dest


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 22), b""):
            h.update(chunk)
    return h.hexdigest()


def aggregate(fy, path):
    agg = defaultdict(lambda: [0.0, 0.0, 0.0, 0])
    nrows = 0
    fy_mismatch = 0
    with zipfile.ZipFile(path) as z:
        members = [m for m in sorted(z.namelist()) if m.endswith(".csv") and "Contracts" in m]
        for member in members:
            with z.open(member) as fb:
                rdr = csv.reader(io.TextIOWrapper(fb, encoding="utf-8", newline=""))
                hdr = next(rdr)
                ix = [hdr.index(c) for c in KEEP]
                for row in rdr:
                    v = [row[i] for i in ix]
                    (afy, aw, fu, ruei, rduns, rname, rname_raw, puei, pduns, pname, pname_raw,
                     psc, pricing, atype, research, commercial, obl) = v
                    nrows += 1
                    if afy != str(fy):
                        fy_mismatch += 1
                    pid = f"U:{puei}" if puei else (f"D:{pduns}" if pduns else "")
                    rid = f"U:{ruei}" if ruei else (f"D:{rduns}" if rduns else "")
                    psc_key = psc if psc[:1] == "A" else psc[:1]
                    key = (afy, int(fu == "097"), pid, pname, pname_raw.strip().upper(), rid, rname,
                           rname_raw.strip().upper(), psc_key,
                           pricing, atype, research, commercial)
                    x = float(obl) if obl else 0.0
                    a = agg[key]
                    a[0] += x
                    if x > 0:
                        a[1] += x
                    else:
                        a[2] += x
                    a[3] += 1
    return agg, nrows, fy_mismatch


def download_generated(fy):
    """FY2001-2006 are not in the archive. They come from a custom bulk download
    request, POST /api/v2/bulk_download/awards/, contracts and IDVs, awarding toptier
    DoD, action_date within the fiscal year. The request JSON is saved beside the zip."""
    import json
    BULK.mkdir(parents=True, exist_ok=True)
    req = {"filters": {"prime_award_types": ["A", "B", "C", "D", "IDV_A", "IDV_B", "IDV_B_A", "IDV_B_B",
                                             "IDV_B_C", "IDV_C", "IDV_D", "IDV_E"],
                       "agencies": [{"type": "awarding", "tier": "toptier", "name": "Department of Defense"}],
                       "date_type": "action_date",
                       "date_range": {"start_date": f"{fy-1}-10-01", "end_date": f"{fy}-09-30"}},
           "file_format": "csv"}
    known = BULK / f"FY{fy}_generated_url.txt"
    if known.exists():
        url = known.read_text().strip()
    else:
        r = subprocess.run(["curl", "-sS", "--max-time", "120", "-X", "POST",
                            "https://api.usaspending.gov/api/v2/bulk_download/awards/",
                            "-H", "Content-Type: application/json", "-d", json.dumps(req)],
                           capture_output=True, text=True, check=True)
        resp = json.loads(r.stdout)
        url = resp["file_url"]
        while True:
            s = json.loads(subprocess.run(["curl", "-sS", "--max-time", "60", resp["status_url"]],
                                          capture_output=True, text=True).stdout or "{}")
            if s.get("status") == "finished":
                break
            if s.get("status") == "failed":
                raise RuntimeError(s)
            time.sleep(30)
        known.write_text(url)
    (BULK.parent / f"request_fy{fy}.json").write_text(json.dumps(req, indent=1))
    dest = BULK / url.rsplit("/", 1)[1]
    if not dest.exists():
        subprocess.run(["curl", "-sS", "--fail", "--retry", "4", "-o", str(dest), url], check=True)
    return url, dest


def main(years):
    OUT.mkdir(parents=True, exist_ok=True)
    new_man = not MAN.exists()
    for fy in years:
        t0 = time.time()
        url, path = download_generated(fy) if fy < 2007 else download(fy)
        digest, size = sha256(path), path.stat().st_size
        agg, nrows, mism = aggregate(fy, path)
        out = OUT / f"dod_contracts_fy{fy}.csv.gz"
        with gzip.open(out, "wt", newline="") as f:
            w = csv.writer(f)
            w.writerow(["fiscal_year", "funding_is_dod", "parent_id", "parent_name", "parent_name_raw",
                        "recipient_id", "recipient_name", "recipient_name_raw", "psc_key", "pricing_code", "award_type_code", "research_code",
                        "commercial_code", "net_obligation", "gross_pos", "gross_neg", "n_transactions"])
            for k, a in agg.items():
                w.writerow(list(k) + [f"{a[0]:.2f}", f"{a[1]:.2f}", f"{a[2]:.2f}", a[3]])
        total = sum(a[0] for a in agg.values())
        with MAN.open("a", newline="") as f:
            w = csv.writer(f)
            if new_man:
                w.writerow(["source_id", "fiscal_year", "origin", "kind", "title", "url", "retrieved",
                            "sha256", "bytes", "file", "rows", "rows_fy_mismatch", "net_obligation_total"])
                new_man = False
            w.writerow([f"usas_dod_fy{fy}", fy, "USAspending award data archive", "zip_deleted_after_agg",
                        f"DoD contracts transactions FY{fy}, snapshot {STAMP}", url,
                        datetime.now(timezone.utc).strftime("%Y-%m-%d"), digest, size,
                        str(out.relative_to(ROOT)), nrows, mism, f"{total:.2f}"])
        path.unlink()
        print(f"FY{fy} rows={nrows} mismatch={mism} groups={len(agg)} net={total/1e9:.2f}B "
              f"{time.time()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    main([int(a) for a in sys.argv[1:]])
