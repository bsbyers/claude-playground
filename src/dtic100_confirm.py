"""Amendment 2 confirmation step for FY1978 onward.

For each fiscal year, pick a base key: pass_b (vision) if it has 100 company totals,
else pass_layer or pass_tess, whichever yields a clean 100-row cumulative chain. Every
base value is then confirmed against the other keys:
  confirmed  another key read identical dollars at or near the same position
  arith      no other key matches, but printed pct and cumulative step agree with it
  ?          neither; written as ? with cands= listing every reading seen
Outputs, so the standard build and resolver can run:
  data/manual/dtic100/pass_base/firms_file_<fy>.csv   base sequence (only when base is OCR)
  data/manual/dtic100/pass_conf/firms_file_<fy>.csv   confirmation key
  data/manual/dtic100/pass_conf/header_file_<fy>.csv  header copied from base
  data/manual/dtic100/confirm_summary.csv
Usage: python3 -I src/dtic100_confirm.py 1978 1979 ...
"""
import csv
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
BASE = ROOT / "data" / "manual" / "dtic100"


def num(s):
    s = (s or "").replace(",", "").strip()
    try:
        return float(s)
    except ValueError:
        return None


def load(folder, fy):
    f = BASE / folder / f"firms_file_{fy}.csv"
    if not f.exists():
        return None, {}
    rows = [r for r in csv.DictReader(f.open()) if r["row_type"].strip() == "total" and
            (folder != "pass_b" or r["rank"].strip())]
    h = {}
    hf = BASE / folder / f"header_file_{fy}.csv"
    if hf.exists():
        for r in csv.DictReader(hf.open()):
            h[r["field"].strip()] = (r.get("value") or "").strip()
    return rows, h


def chain(rows, top_pct):
    """Keep rows forming an increasing cumulative chain within the top-100 range."""
    out, prev = [], 0.0
    lim = (num(top_pct) or 100) + 0.6
    for r in rows:
        c, p = num(r["cum_pct"]), num(r["pct"])
        if c is None or p is None or c >= lim or c + 1e-9 < prev or p > 15:
            continue
        if not out and abs(c - p) > 0.05:
            continue  # chain must start at rank 1 where cum equals pct
        out.append(r)
        prev = c
    return out


def main(years):
    summ = []
    for fy in years:
        b, hb = load("pass_b", fy)
        lay, hl = load("pass_layer", fy)
        tes, ht = load("pass_tess", fy)
        cands = {"pass_layer": (lay, hl), "pass_tess": (tes, ht)}
        if b and len(b) == 100:
            base_name, base, hdr, others = "pass_b", b, hb, [x for x in (lay, tes) if x]
        else:
            base_name = None
            for k in ("pass_layer", "pass_tess"):
                rows, h = cands[k]
                if rows:
                    ch = chain(rows, h.get("top100_pct"))
                    if len(ch) == 100:
                        base_name, base, hdr = k, ch, h
                        break
            if not base_name:
                n = {k: len(chain(v[0], v[1].get("top100_pct"))) if v[0] else 0 for k, v in cands.items()}
                summ.append([fy, "no_clean_base", n, "", "", ""])
                print(fy, "no clean 100-row base", n)
                continue
            others = [v[0] for k, v in cands.items() if k != base_name and v[0]]
            (BASE / "pass_base").mkdir(exist_ok=True)
            with (BASE / "pass_base" / f"firms_file_{fy}.csv").open("w", newline="") as f:
                w = csv.writer(f)
                w.writerow(["fiscal_year", "pdf_page", "rank", "row_type", "name", "dollars", "pct", "cum_pct", "note"])
                for i, r in enumerate(base, 1):
                    w.writerow([fy, r["pdf_page"], i, "total", r["name"], r["dollars"], r["pct"], r["cum_pct"], base_name])
            with (BASE / "pass_base" / f"header_file_{fy}.csv").open("w", newline="") as f:
                w = csv.writer(f)
                w.writerow(["fiscal_year", "field", "value"])
                for k, v in hdr.items():
                    w.writerow([fy, k, v])
        grand = num(hdr.get("grand_total_dollars"))
        other_vals = [[(r["dollars"].replace(",", ""), num(r["cum_pct"])) for r in o] for o in others]
        out, stats = [], {"confirmed": 0, "arith": 0, "?": 0}
        prev_cum = 0.0
        for i, r in enumerate(base, 1):
            d = r["dollars"].replace(",", "").strip()
            c, p = num(r["cum_pct"]), num(r["pct"])
            seen = set()
            ok = False
            for ov in other_vals:
                for od, oc in ov:
                    near = oc is not None and c is not None and abs(oc - c) < 1.0
                    if near:
                        seen.add(od)
                    if od == d and d:
                        ok = True
            if ok:
                out.append([fy, r["pdf_page"], i, "total", r["name"], d, r["pct"], r["cum_pct"], "confirmed"])
                stats["confirmed"] += 1
            else:
                dv = num(d)
                tol = 0.5 * 10 ** (-(len(r["pct"].split(".")[1]) if "." in r["pct"] else 0)) + 0.006
                a_ok = dv is not None and grand and p is not None and abs(100 * dv / grand - p) <= tol and \
                    c is not None and abs(prev_cum + p - c) <= 0.011 + 1e-9
                if a_ok:
                    out.append([fy, r["pdf_page"], i, "total", r["name"], d, r["pct"], r["cum_pct"], "arith"])
                    stats["arith"] += 1
                else:
                    cs = "|".join(sorted({x for x in seen | {d} if x and x.isdigit()}))
                    out.append([fy, r["pdf_page"], i, "total", r["name"], "?", r["pct"], r["cum_pct"], f"cands={cs}"])
                    stats["?"] += 1
            if c is not None:
                prev_cum = c
        (BASE / "pass_conf").mkdir(exist_ok=True)
        with (BASE / "pass_conf" / f"firms_file_{fy}.csv").open("w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["fiscal_year", "pdf_page", "rank", "row_type", "name", "dollars", "pct", "cum_pct", "note"])
            w.writerows(out)
        with (BASE / "pass_conf" / f"header_file_{fy}.csv").open("w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["fiscal_year", "field", "value"])
            for k, v in hdr.items():
                w.writerow([fy, k, v])
        summ.append([fy, base_name, len(base), stats["confirmed"], stats["arith"], stats["?"]])
        print(fy, base_name, stats)
    with (BASE / "confirm_summary.csv").open("a", newline="") as f:
        csv.writer(f).writerows(summ)


if __name__ == "__main__":
    main([int(a) for a in sys.argv[1:]])
