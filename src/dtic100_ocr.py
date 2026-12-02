"""OCR key for DoD 100 Companies company totals, TRANSCRIPTION.md Amendment 2.

Renders each page of a year's PDF at 400 dpi, runs Tesseract, and keeps only lines that
end in three numbers: dollars, percent of total, cumulative percent. In page order these
are the grand total, the top-100 total, then the 100 company totals. Names come from the
nearest ranked line above. Output follows the pass schema, row_type total only.

  data/manual/dtic100/pass_ocr/firms_file_<key>.csv
  data/manual/dtic100/pass_ocr/header_file_<key>.csv

No value is altered. Lines the regex cannot parse are dropped and counted.
Two engines, written to separate folders so they can serve as two keys:
  tess   local Tesseract on 400 dpi renders, folder pass_tess
  layer  the PDF's own text layer, IA's ABBYY OCR, folder pass_layer
  tess4  Tesseract in page-segmentation mode 4, a third read, folder pass_tess4
Usage: python3 -I src/dtic100_ocr.py <file_key> <tess|layer> <first_page> <last_page> [pdf_path]
"""
import csv
import json
import pathlib
import re
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
BASE = ROOT / "data" / "manual" / "dtic100"
PAGEMAP = pathlib.Path("/tmp/claude-0/pagemap_draft.json")
TAIL = re.compile(r"(\$?\s?[\d][\d,\. ]{2,}\d)\s+([\d]*[\.,]\d{1,3})\s+(\d{1,3}[\.,]\d{1,3})\s*\S{0,3}\s*$")
RANK = re.compile(r"^\s*(\d{1,3})[\.,]\s+(.*)$")


def clean_num(s):
    return re.sub(r"[^\d]", "", s)


PSM = "6"


def ocr_page(pdf, page, tmp):
    png = f"{tmp}/p"
    subprocess.run(["pdftoppm", "-r", "400", "-gray", "-png", "-f", str(page), "-l", str(page), pdf, png], check=True)
    img = sorted(pathlib.Path(tmp).glob("p-*.png"))[-1]
    txt = subprocess.run(["tesseract", str(img), "-", "--psm", PSM, "-c", "preserve_interword_spaces=1"],
                         capture_output=True, text=True).stdout
    img.unlink()
    return txt


def layer_page(pdf, page):
    return subprocess.run(["pdftotext", "-layout", "-f", str(page), "-l", str(page), pdf, "-"],
                          capture_output=True, text=True).stdout


def main(key, mode, first, last, pdf=None):
    pm = json.loads(PAGEMAP.read_text())[key.removeprefix("file_")]
    pdf = pdf or pm["file"]
    pages = range(int(first), int(last) + 1)
    global PSM
    if mode == "tess4":
        PSM = "4"
    OUT = BASE / {"tess": "pass_tess", "tess4": "pass_tess4", "layer": "pass_layer"}[mode]
    mode_engine = "tess" if mode.startswith("tess") else "layer"
    rows, header, dropped = [], {}, 0
    name = ""
    with tempfile.TemporaryDirectory() as tmp:
        for pg in pages:
            text = ocr_page(pdf, pg, tmp) if mode_engine == "tess" else layer_page(pdf, pg)
            for line in text.splitlines():
                m = RANK.match(line)
                if m:
                    name = re.split(r"\s{2,}", m.group(2).strip())[0]
                t = TAIL.search(line)
                if not t:
                    continue
                d, p, c = clean_num(t.group(1)), t.group(2).replace(",", "."), t.group(3).replace(",", ".")
                label = line[:t.start()].strip()
                up = label.upper()
                if "100" in up and ("COMPAN" in up or "TOTAL" in up) and not header.get("top100_dollars"):
                    header["top100_dollars"], header["top100_pct"] = d, c
                elif not header.get("grand_total_dollars") and not rows and (
                        ("TOTAL" in up and "100" not in up) or c in ("100.00", "100.0")):
                    header["grand_total_dollars"] = d
                else:
                    nm = name if up.startswith("TOTAL") or not label else re.sub(r"^\d{1,3}[\.,]\s*", "", re.split(r"\s{2,}", label)[0])
                    rows.append([pm["source_id"], pg, len(rows) + 1, "total", nm, d, p, c, f"ocr_{mode}"])
    OUT.mkdir(parents=True, exist_ok=True)
    fy = re.sub(r"\D", "", key)[:4]
    with (OUT / f"firms_{key}.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["fiscal_year", "pdf_page", "rank", "row_type", "name", "dollars", "pct", "cum_pct", "note"])
        for r in rows:
            w.writerow([fy] + r[1:])
    with (OUT / f"header_{key}.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["fiscal_year", "field", "value"])
        for k, v in header.items():
            w.writerow([fy, k, v])
    print(key, "rows", len(rows), "header", header)


if __name__ == "__main__":
    main(*sys.argv[1:])
