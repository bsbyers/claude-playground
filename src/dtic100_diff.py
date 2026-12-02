"""Compare pass A and pass B transcriptions of the DoD 100 Companies reports.

Reads data/manual/dtic100/pass_{a,b}/firms_*.csv and header_*.csv.
Aligns company `total` rows by their order within a fiscal year, not by printed rank,
because printed ranks contain misprints and ties.

Writes
  data/manual/dtic100/diff_totals.csv      cell mismatches on total rows
  data/manual/dtic100/diff_components.csv  component count or value mismatches per company
  data/manual/dtic100/diff_headers.csv     header field mismatches
  data/manual/dtic100/checks_<pass>.csv    arithmetic check failures, per pass
and prints a summary per fiscal year.

Usage: python3 -I src/dtic100_diff.py
"""
import csv
import pathlib
import re
from collections import defaultdict

ROOT = pathlib.Path(__file__).resolve().parents[1]
BASE = ROOT / "data" / "manual" / "dtic100"


def num(s):
    s = (s or "").strip().replace(",", "").replace("$", "")
    try:
        return float(s)
    except ValueError:
        return None


def norm_name(s):
    s = (s or "").upper()
    s = re.sub(r"[^A-Z0-9]", "", s)
    return s


def is_aggregate(name):
    n = norm_name(name)
    return n.startswith("TOTAL") or n.startswith("USTOTAL") or n == "GRANDTOTAL" or "100COMPANIES" in n


def load(pass_):
    firms = defaultdict(list)
    headers = defaultdict(dict)
    for f in sorted((BASE / pass_).glob("firms_*.csv")):
        for r in csv.DictReader(f.open(encoding="utf-8")):
            r["_file"] = f.name
            fy = re.sub(r"\D", "", r["fiscal_year"])
            firms[fy].append(r)
    for f in sorted((BASE / pass_).glob("header_*.csv")):
        for r in csv.DictReader(f.open(encoding="utf-8")):
            fy = re.sub(r"\D", "", r["fiscal_year"])
            headers[fy][r["field"].strip()] = (r.get("value") or "").strip()
    return firms, headers


def load_keys():
    """Per fiscal year, the two keys to compare. FY1958-77 pass_a vs pass_b.
    FY1978 on, Amendment 2: pass_conf vs pass_b, or vs pass_base where no pass_b exists."""
    PA, HPA = load("pass_a")
    PB, HPB = load("pass_b")
    PC, HPC = load("pass_conf")
    PS, HPS = load("pass_base")
    A, HA, B, HB = {}, {}, {}, {}
    for fy in set(PA) | set(PB) | set(PC):
        if int(fy) < 1978:
            if fy in PA: A[fy], HA[fy] = PA[fy], HPA.get(fy, {})
            if fy in PB: B[fy], HB[fy] = PB[fy], HPB.get(fy, {})
        elif fy in PC:
            A[fy], HA[fy] = PC[fy], HPC.get(fy, {})
            if fy in PB and len([r for r in PB[fy] if r["row_type"].strip() == "total" and r["rank"].strip()]) == 100:
                B[fy], HB[fy] = PB[fy], HPB.get(fy, {})
            elif fy in PS:
                B[fy], HB[fy] = PS[fy], HPS.get(fy, {})
    return A, HA, B, HB


def structure(rows):
    """Return aggregates and a list of companies, each with total row and components."""
    aggs, companies, pending = [], [], []
    for r in rows:
        rt = r["row_type"].strip()
        if rt == "total" and not r["rank"].strip() and is_aggregate(r["name"]):
            aggs.append(r)
            continue
        if rt == "component":
            pending.append(r)
        elif rt == "total":
            if norm_name(r["name"]) == "TOTAL" and pending:
                r = dict(r, name=pending[0]["name"])
            companies.append({"total": r, "components": pending})
            pending = []
    return aggs, companies


def checks(fy, aggs, companies, header):
    out = []
    grand = num(header.get("grand_total_dollars"))
    if grand is None and aggs:
        grand = num(aggs[0]["dollars"])
    prev_cum = 0.0
    for i, c in enumerate(companies, 1):
        t = c["total"]
        d, p, cum = num(t["dollars"]), num(t["pct"]), num(t["cum_pct"])
        if cum is not None:
            if p is not None and abs((cum - prev_cum) - p) > 0.11 and i > 1:
                out.append((fy, i, t["rank"], t["name"], "cum_step", f"cum {cum} prev {prev_cum} pct {p}"))
            if cum + 1e-9 < prev_cum:
                out.append((fy, i, t["rank"], t["name"], "cum_decreasing", f"{prev_cum}->{cum}"))
            prev_cum = cum
        if grand and d is not None and p is not None:
            implied = 100 * d / grand
            dec = len(t["pct"].split(".")[1]) if "." in t["pct"] else 0
            tol = 0.5 * 10 ** (-dec) + 0.006
            if abs(implied - p) > tol:
                out.append((fy, i, t["rank"], t["name"], "pct_vs_dollars", f"implied {implied:.3f} printed {p}"))
        comps = [num(x["dollars"]) for x in c["components"]]
        if c["components"] and all(v is not None for v in comps) and d is not None:
            dec = max((len(x["dollars"].split(".")[1]) if "." in x["dollars"] else 0) for x in c["components"])
            tol = (len(comps) + 1) * 0.5 * 10 ** (-dec) + 1e-6
            if abs(sum(comps) - d) > tol:
                out.append((fy, i, t["rank"], t["name"], "components_sum", f"sum {sum(comps):.3f} total {d}"))
        if i > 1:
            dprev = num(companies[i - 2]["total"]["dollars"])
            if d is not None and dprev is not None and d > dprev + 1e-9:
                out.append((fy, i, t["rank"], t["name"], "dollars_not_descending", f"{dprev}->{d}"))
    top = num(header.get("top100_dollars"))
    s = sum(num(c["total"]["dollars"]) or 0 for c in companies)
    if top is not None and abs(s - top) > max(1.0, 0.0005 * top):
        out.append((fy, "", "", "", "sum_vs_top100", f"sum {s:.1f} printed {top}"))
    if len(companies) != 100:
        out.append((fy, "", "", "", "company_count", str(len(companies))))
    return out


def main():
    A, HA = load("pass_a")
    B, HB = load("pass_b")
    years = sorted(set(A) | set(B))
    diff_t, diff_c, diff_h = [], [], []
    chk = {"pass_a": [], "pass_b": []}
    print("fy  nA  nB  tot_mism comp_mism  checksA checksB")
    for fy in years:
        aggA, cA = structure(A.get(fy, []))
        aggB, cB = structure(B.get(fy, []))
        ca = checks(fy, aggA, cA, HA.get(fy, {})) if fy in A else []
        cb = checks(fy, aggB, cB, HB.get(fy, {})) if fy in B else []
        chk["pass_a"] += ca
        chk["pass_b"] += cb
        tm = cm = 0
        for i in range(max(len(cA), len(cB))):
            a = cA[i]["total"] if i < len(cA) else None
            b = cB[i]["total"] if i < len(cB) else None
            for fld in ["rank", "name", "dollars", "pct", "cum_pct"]:
                va = (a or {}).get(fld, "").strip() if a else "<missing>"
                vb = (b or {}).get(fld, "").strip() if b else "<missing>"
                same = (norm_name(va) == norm_name(vb)) if fld == "name" else (
                    num(va) == num(vb) if num(va) is not None and num(vb) is not None else va == vb)
                if not same:
                    tm += 1
                    diff_t.append([fy, i + 1, fld, va, vb, (a or b)["pdf_page"] if (a or b) else "",
                                   (a or {}).get("name", "") if a else (b or {}).get("name", "")])
            a_has_components = any(c["components"] for c in cA)
            if a and b and a_has_components:
                ka, kb = cA[i]["components"], cB[i]["components"]
                if len(ka) != len(kb):
                    cm += 1
                    diff_c.append([fy, i + 1, a["name"], "count", len(ka), len(kb), "", ""])
                else:
                    for j, (x, y) in enumerate(zip(ka, kb)):
                        for fld in ["name", "dollars", "pct"]:
                            vx, vy = x.get(fld, "").strip(), y.get(fld, "").strip()
                            same = (norm_name(vx) == norm_name(vy)) if fld == "name" else (
                                num(vx) == num(vy) if num(vx) is not None and num(vy) is not None else vx == vy)
                            if not same:
                                cm += 1
                                diff_c.append([fy, i + 1, a["name"], f"{j+1}:{fld}", vx, vy, x["pdf_page"], y.get("pdf_page", "")])
        for fld in ["grand_total_dollars", "top100_dollars", "top100_pct", "dollar_unit"]:
            va, vb = HA.get(fy, {}).get(fld, ""), HB.get(fy, {}).get(fld, "")
            if (num(va) != num(vb)) if num(va) is not None and num(vb) is not None else va.lower() != vb.lower():
                diff_h.append([fy, fld, va, vb])
        print(f"{fy} {len(cA):3d} {len(cB):3d} {tm:8d} {cm:9d} {len(ca):8d} {len(cb):7d}")
    for name, rows, hdr in [("diff_totals.csv", diff_t, ["fiscal_year", "seq", "field", "pass_a", "pass_b", "pdf_page", "name"]),
                            ("diff_components.csv", diff_c, ["fiscal_year", "seq", "company", "field", "pass_a", "pass_b", "page_a", "page_b"]),
                            ("diff_headers.csv", diff_h, ["fiscal_year", "field", "pass_a", "pass_b"])]:
        with (BASE / name).open("w", newline="") as f:
            w = csv.writer(f)
            w.writerow(hdr)
            w.writerows(rows)
    for p, rows in chk.items():
        with (BASE / f"checks_{p}.csv").open("w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["fiscal_year", "seq", "rank", "name", "check", "detail"])
            w.writerows(rows)


if __name__ == "__main__":
    main()
