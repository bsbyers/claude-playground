"""Fetch DoD "100 Companies Receiving the Largest Dollar Volume of Prime Contract Awards".

Acquisition route. apps.dtic.mil blocks this environment, so files come from the
Internet Archive. Two IA sources exist.

1. DTIC_<accession> items, uploaded by IA from the DTIC collection. Preferred.
2. DoDTopPrimeContractors1958-97, a user-uploaded compilation of WHS scans.
   Used only for years with no DTIC_ item. Its fidelity is tested by comparing
   MD5 of every overlapping year against the DTIC_ item.

For each file we save the PDF and IA's own ABBYY OCR text (djvu.txt), which
serves as the second independent OCR pass. Nothing in data/raw is edited after
download.

Usage: python3 -I src/fetch_dtic_100co.py
"""
import csv
import hashlib
import json
import pathlib
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone

ROOT = pathlib.Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "dtic_100co"
MANIFEST = RAW / "manifest.csv"

# Official DTIC items on IA, fiscal year -> accession. Found by IA advancedsearch
# on title "100 Companies Receiving the Largest Dollar Volume of Prime Contract Awards".
DTIC_ITEMS = {
    1975: "ADA150271", 1976: "ADA150272", 1977: "ADA150273", 1978: "ADA150274",
    1979: "ADA150275", 1980: "ADA150276", 1981: "ADA150277", 1982: "ADA150278",
    1983: "ADA145019", 1984: "ADA153127", 1985: "ADA165240", 1986: "ADA292092",
    1987: "ADA189126", 1988: "ADA205421", 1989: "ADA218643", 1990: "ADA232673",
    1991: "ADA247369", 1992: "ADA262678", 1993: "ADA279092", 1994: "ADA294662",
    1995: "ADA307736", 1996: "ADA325113", 1997: "ADA342037",
}
COMPILATION = "DoDTopPrimeContractors1958-97"


def get(url, tries=4):
    for i in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return r.read()
        except Exception as e:  # network retry with backoff
            if i == tries - 1:
                raise
            print(f"retry {url}: {e}", file=sys.stderr)
            time.sleep(2 ** i)


def save(item, fname, dest):
    url = f"https://archive.org/download/{urllib.parse.quote(item)}/{urllib.parse.quote(fname)}"
    dest.parent.mkdir(parents=True, exist_ok=True)
    if not dest.exists():
        dest.write_bytes(get(url))
    b = dest.read_bytes()
    return url, hashlib.sha256(b).hexdigest(), hashlib.md5(b).hexdigest(), len(b)


def main():
    rows = []
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    comp = json.loads(get(f"https://archive.org/metadata/{COMPILATION}"))
    comp_files = {f["name"]: f for f in comp["files"]}
    (RAW / "ia_metadata").mkdir(parents=True, exist_ok=True)
    (RAW / "ia_metadata" / f"{COMPILATION}.json").write_text(json.dumps(comp, indent=1))

    # Compilation PDFs for 100-company reports, scanned image versions only
    comp_years = {}
    for name in comp_files:
        if name.startswith("100 Top Prime Contractors, FY") and name.endswith(".pdf") and "_text" not in name:
            label = name.removeprefix("100 Top Prime Contractors, ").removesuffix(".pdf")
            comp_years[label] = name

    for fy, acc in sorted(DTIC_ITEMS.items()):
        item = f"DTIC_{acc}"
        meta = json.loads(get(f"https://archive.org/metadata/{item}"))
        (RAW / "ia_metadata" / f"{item}.json").write_text(json.dumps(meta, indent=1))
        for fname, kind in [(f"{item}.pdf", "pdf"), (f"{item}_djvu.txt", "ia_ocr_text")]:
            url, sha, md5, n = save(item, fname, RAW / item / fname)
            rows.append(dict(source_id=f"dtic100_fy{fy}", fiscal_year=fy, origin="DTIC_IA",
                             accession=acc, kind=kind, file=str((RAW / item / fname).relative_to(ROOT)),
                             url=url, dtic_url=f"https://apps.dtic.mil/sti/citations/{acc}",
                             retrieved=now, sha256=sha, md5=md5, bytes=n,
                             title=meta["metadata"].get("title", "")))

    for label, name in sorted(comp_years.items()):
        stem = name.removesuffix(".pdf")
        sub = RAW / "compilation" / label
        fys = label.removeprefix("FY").split("-FY")
        fy0 = int(fys[0])
        for fname, kind in [(name, "pdf"), (f"{stem}_djvu.txt", "ia_ocr_text")]:
            if fname not in comp_files:
                continue
            url, sha, md5, n = save(COMPILATION, fname, sub / fname)
            if kind == "pdf":
                assert md5 == comp_files[fname]["md5"], f"md5 mismatch {fname}"
            rows.append(dict(source_id=f"whscomp_{label.lower()}", fiscal_year=fy0, origin="IA_compilation",
                             accession="", kind=kind, file=str((sub / fname).relative_to(ROOT)),
                             url=url, dtic_url="", retrieved=now, sha256=sha, md5=md5, bytes=n,
                             title=f"100 Top Prime Contractors, {label} (WHS scan, IA user upload)"))

    with MANIFEST.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    # Fidelity check of the compilation against DTIC items
    by = {}
    for r in rows:
        if r["kind"] == "pdf":
            by.setdefault(r["fiscal_year"], {})[r["origin"]] = r["md5"]
    print("fy, dtic_md5==compilation_md5")
    for fy in sorted(by):
        d = by[fy]
        if len(d) == 2:
            print(fy, d["DTIC_IA"] == d["IA_compilation"])


if __name__ == "__main__":
    main()
