"""Record the dollar unit for OCR-keyed years from the printed column heading.

For each year, searches the OCR text of the Table 2 pages (text layer, else Tesseract)
for THOUSANDS or MILLIONS in the column heading, and writes dollar_unit into the
pass_base and pass_conf header files. A year with no heading found gets no unit and
cannot be built.
Usage: python3 -I src/dtic100_units.py 1985 1986 ...
"""
import csv
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
BASE = ROOT / "data" / "manual" / "dtic100"
R = json.loads((BASE / "ocr_page_ranges.json").read_text())

MANUAL = {r["fiscal_year"]: r for r in csv.DictReader((BASE / "units_manual.csv").open())} \
    if (BASE / "units_manual.csv").exists() else {}

for fy in sys.argv[1:]:
    a, b, pdf = R[fy]
    fb = BASE / "pass_base" / f"firms_file_{fy}.csv"
    if fb.exists():  # the page where rank 1 is printed carries the column heading
        a = b = int(next(csv.DictReader(fb.open()))["pdf_page"])
    txt = subprocess.run(["pdftotext", "-f", str(a), "-l", str(b), pdf, "-"],
                         capture_output=True, text=True).stdout.upper()
    unit = "thousands" if "THOUSAND" in txt else ("millions" if "MILLION" in txt else "")
    if not unit:
        p = BASE / "pass_tess" / f"firms_file_{fy}.csv"
        img = subprocess.run(["pdftoppm", "-r", "200", "-gray", "-png", "-f", str(a), "-l", str(a), pdf, "/tmp/claude-0/unit"],
                             check=True)
        png = sorted(pathlib.Path("/tmp/claude-0").glob("unit-*.png"))[-1]
        t2 = subprocess.run(["tesseract", str(png), "-", "--psm", "6"], capture_output=True, text=True).stdout.upper()
        png.unlink()
        unit = "thousands" if "THOUSAND" in t2 else ("millions" if "MILLION" in t2 else "")
    src = "from Table 2 column heading, OCR"
    if not unit and fy in MANUAL:
        unit, src = MANUAL[fy]["dollar_unit"], MANUAL[fy]["evidence"]
    for folder in ("pass_base", "pass_conf"):
        f = BASE / folder / f"header_file_{fy}.csv"
        if not f.exists() or not unit:
            continue
        rows = [r for r in csv.DictReader(f.open()) if r["field"] != "dollar_unit"]
        rows.append({"fiscal_year": fy, "field": "dollar_unit", "value": f"{unit} ({src})"})
        with f.open("w", newline="") as g:
            w = csv.DictWriter(g, fieldnames=["fiscal_year", "field", "value"])
            w.writeheader()
            w.writerows(rows)
    print(fy, unit or "NOT FOUND")
