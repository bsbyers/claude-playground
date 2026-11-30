"""Build clean DoD 100 Companies company totals from double-keyed passes.

A fiscal year is built only if both passes exist, have the same number of companies,
and every pass A versus pass B mismatch on company total rows has a row in
data/manual/dtic100/resolutions.csv. Agreed cells are taken as keyed; resolved cells
take the resolution value. Unresolved years are listed and skipped, never filled.

Outputs
  data/clean/dtic100_companies.csv  fiscal_year, seq, rank_printed, name, dollars_printed,
      dollar_unit, dollars_musd, pct_printed, cum_pct_printed, source_id, pdf_page, basis
  data/clean/dtic100_years.csv      fiscal_year, grand_total_musd, top100_musd, top100_pct_printed,
      period_label, coverage_threshold, footnote_total_definition, source_id, status
Units. dollars_musd is nominal millions of current dollars. basis is DD350 net prime
contract awards, debit and credit actions over the reporting threshold.

Usage: python3 -I src/dtic100_build_clean.py
"""
import csv
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import dtic100_diff as D  # noqa: E402

BASE = ROOT / "data" / "manual" / "dtic100"
PAGEMAP = {  # file key -> source_id, from data/raw/dtic_100co/manifest.csv selection
}


def source_ids():
    out = {}
    for r in csv.DictReader((ROOT / "data/raw/dtic_100co/manifest.csv").open()):
        if r["kind"] != "pdf":
            continue
        fy = int(r["fiscal_year"])
        if r["origin"] == "DTIC_IA" or fy not in out:
            out[fy] = r["source_id"]
    return out


def unit_scale(u):
    u = (u or "").lower()
    if "thousand" in u:
        return 1e-3
    if "million" in u:
        return 1.0
    return None


def main():
    A, HA = D.load("pass_a")
    B, HB = D.load("pass_b")
    res = {}
    auto = BASE / "resolutions_auto.csv"
    for src in ([auto] if auto.exists() else []) + [BASE / "resolutions.csv"]:  # manual rows win
        for r in csv.DictReader(src.open()):
            res[(r["fiscal_year"], int(r["seq"]), r["field"])] = r["value"]
    sids = source_ids()
    comp_rows, year_rows, worklist = [], [], []
    for fy in sorted(set(A) | set(B)):
        _, cA = D.structure(A.get(fy, []))
        _, cB = D.structure(B.get(fy, []))
        status = "built"
        if not cA or not cB:
            status = "single_pass_only"
        elif len(cA) != len(cB):
            status = f"count_mismatch {len(cA)} vs {len(cB)}"
        unresolved = []
        rows = []
        if status == "built":
            for i, (a, b) in enumerate(zip(cA, cB), 1):
                a, b = a["total"], b["total"]
                rec = {}
                for fld in ["rank", "name", "dollars", "pct", "cum_pct"]:
                    va, vb = a.get(fld, "").strip(), b.get(fld, "").strip()
                    if fld == "name":
                        same = D.norm_name(va) == D.norm_name(vb)
                    else:
                        na, nb = D.num(va), D.num(vb)
                        same = (na == nb) if (na is not None and nb is not None) else va == vb
                    key = (fy, i, fld)
                    if key in res:
                        rec[fld] = res[key]
                    elif same and "?" not in vb:
                        rec[fld] = vb
                    elif fld in ("pct", "cum_pct"):
                        rec[fld] = ""  # printed shares are validation only; keep missing
                    else:
                        unresolved.append(key)
                        worklist.append([fy, i, fld, va, vb, b["pdf_page"], a.get("note", ""), b.get("note", ""), b.get("name", "")])
                rec["page"] = b["pdf_page"]
                rows.append(rec)
            if unresolved:
                status = f"unresolved {len(unresolved)}"
        unit = HB.get(fy, {}).get("dollar_unit") or HA.get(fy, {}).get("dollar_unit")
        sc = unit_scale(unit)
        sid = sids.get(int(fy), "")
        h = dict(HB.get(fy, {}))
        for k, v in HA.get(fy, {}).items():  # fall back to pass A where pass B is damaged or blank
            if D.num(h.get(k)) is None and D.num(v) is not None:
                h[k] = v
        if status == "built" and sc is not None:
            for i, r in enumerate(rows, 1):
                if "|" in r["dollars"]:
                    lo, hi = (D.num(x) for x in r["dollars"].split("|"))
                else:
                    lo = hi = D.num(r["dollars"])
                comp_rows.append([fy, i, r["rank"], r["name"], r["dollars"], unit,
                                  "" if lo is None or lo != hi else round(lo * sc, 4),
                                  "" if lo is None else round(lo * sc, 4), "" if hi is None else round(hi * sc, 4),
                                  r["pct"], r["cum_pct"], sid, r["page"], "DD350 net prime contract awards"])
        if status == "built" and sc is not None:
            yr = [r for r in comp_rows if r[0] == fy]
            lo_sum = sum(r[7] for r in yr if r[7] != "")
            hi_sum = sum(r[8] for r in yr if r[8] != "")
        else:
            lo_sum = hi_sum = None
        gt = D.num(h.get("grand_total_dollars"))
        tp = D.num(h.get("top100_dollars"))
        year_rows.append([fy, "" if gt is None or sc is None else round(gt * sc, 4),
                          "" if tp is None or sc is None else round(tp * sc, 4), h.get("top100_pct", ""),
                          h.get("period_label", ""), h.get("coverage_threshold", ""),
                          h.get("footnote_total_definition", ""), sid, status,
                          "" if lo_sum is None or tp is None else round(tp * sc - hi_sum, 4),
                          "" if lo_sum is None or tp is None else round(tp * sc - lo_sum, 4)])
        print(fy, status)
    with (BASE / "unresolved.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["fiscal_year", "seq", "field", "pass_a", "pass_b", "pdf_page", "note_a", "note_b", "name_b"])
        w.writerows(worklist)
    out = ROOT / "data" / "clean"
    with (out / "dtic100_companies.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["fiscal_year", "seq", "rank_printed", "name", "dollars_printed", "dollar_unit", "dollars_musd",
                    "dollars_lo_musd", "dollars_hi_musd", "pct_printed", "cum_pct_printed", "source_id", "pdf_page", "basis"])
        w.writerows(comp_rows)
    with (out / "dtic100_years.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["fiscal_year", "grand_total_musd", "top100_musd", "top100_pct_printed", "period_label",
                    "coverage_threshold", "footnote_total_definition", "source_id", "status",
                    "top100_residual_min_musd", "top100_residual_max_musd"])
        w.writerows(year_rows)


if __name__ == "__main__":
    main()
