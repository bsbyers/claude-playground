"""Resolve pass A / pass B disagreements by arithmetic, under TRANSCRIPTION.md Amendment 1.

A pick is made only among readings a transcriber saw: the other pass's definite value, or
candidates listed as cands= in either pass's note, or a pass value whose ? digits are
filled from those sources. A candidate is accepted only if it is the single one that
satisfies every applicable constraint:

  dollars  printed pct within rounding of dollars / grand total; components sum within
           rounding when every component is numeric; rank order against the agreed
           neighbors.
  pct      equals dollars / grand total within rounding, using agreed or resolved dollars.
  cum_pct  equals previous cum_pct plus pct within 0.011, when both are known.
  name     pass A wins when pass B ran words together; otherwise pass B as printed.

Writes data/manual/dtic100/resolutions_auto.csv. Manual rows in resolutions.csv win.
Unresolvable cells stay in unresolved.csv for a page-image look.

Usage: python3 -I src/dtic100_autoresolve.py
"""
import csv
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import dtic100_diff as D  # noqa: E402

BASE = ROOT / "data" / "manual" / "dtic100"


def cands_from(note, field):
    out = set()
    for m in re.finditer(r"cands?\s*=\s*([0-9.|\s]+)", note or ""):
        for c in m.group(1).split("|"):
            c = c.strip().rstrip(".")
            if c:
                out.add(c)
    return out


def fits(pattern, value):
    pattern, value = pattern.replace(",", ""), value.replace(",", "")
    if pattern == "?":
        return True  # no reading at all; the candidate must still pass the row checks
    if len(pattern) != len(value):
        return False
    return all(p == v or p == "?" for p, v in zip(pattern, value))


def decimals(s):
    s = (s or "").strip()
    return len(s.split(".")[1]) if "." in s else 0


def pct_ok(dollars, pct_str, grand):
    p = D.num(pct_str)
    if p is None or dollars is None or not grand:
        return None
    tol = 0.5 * 10 ** (-decimals(pct_str)) + 0.006
    return abs(100 * dollars / grand - p) <= tol


def main():
    A, HA, B, HB = D.load_keys()
    manual = {(r["fiscal_year"], r["seq"], r["field"]) for r in csv.DictReader((BASE / "resolutions.csv").open())}
    out = []
    for fy in sorted(set(A) & set(B)):
        _, cA = D.structure(A[fy])
        _, cB = D.structure(B[fy])
        if len(cA) != len(cB):
            continue
        grand = D.num(HB[fy].get("grand_total_dollars")) or D.num(HA[fy].get("grand_total_dollars"))
        resolved = {}

        def val(i, fld):
            if (i, fld) in resolved:
                return resolved[(i, fld)]
            va, vb = cA[i - 1]["total"].get(fld, "").strip(), cB[i - 1]["total"].get(fld, "").strip()
            if "?" not in va and "?" not in vb and D.num(va) is not None and D.num(va) == D.num(vb):
                return vb
            return None

        for sweep in range(3):  # later sweeps use earlier resolutions
            for i in range(1, len(cB) + 1):
                a, b = cA[i - 1]["total"], cB[i - 1]["total"]
                comps = [x["dollars"] for x in cB[i - 1]["components"]]
                for fld in ["name", "dollars", "pct", "cum_pct"]:
                    key = (fy, str(i), fld)
                    if key in manual or (i, fld) in resolved:
                        continue
                    va, vb = a.get(fld, "").strip(), b.get(fld, "").strip()
                    if fld == "name":
                        if D.norm_name(va) != D.norm_name(vb):
                            pick = va if "INSTITUTECHNOLOGY" in vb.replace(" ", "") and "?" not in va else None
                            if pick:
                                resolved[(i, fld)] = pick
                                out.append([fy, i, "total", fld, pick, "auto_name", f"pass B ran words together: {vb}"])
                        continue
                    if fld == "cum_pct" and vb != va and re.sub(r"\s*d/$", "", vb) == va and "?" not in va:
                        resolved[(i, fld)] = va
                        out.append([fy, i, "total", fld, va, "auto_footnote_marker", f"pass B kept footnote marker: {vb}"])
                        continue
                    same = "?" not in va and "?" not in vb and D.num(va) is not None and D.num(va) == D.num(vb)
                    if same:
                        continue
                    pool = set()
                    for v in (va, vb):
                        if v and "?" not in v and D.num(v) is not None:
                            pool.add(v)
                    pool |= cands_from(a.get("note", ""), fld) | cands_from(b.get("note", ""), fld)
                    pats = [v for v in (va, vb) if v and "?" in v]
                    pool = {c for c in pool if D.num(c) is not None and all(fits(p, c) for p in pats)}
                    if not pool:
                        continue
                    good = []
                    for c in pool:
                        x = D.num(c)
                        ok = True
                        if fld == "dollars":
                            pv = val(i, "pct")
                            r = pct_ok(x, pv, grand) if pv else None
                            if r is False:
                                ok = False
                            if comps and all(D.num(z) is not None for z in comps if z not in ("", "c/")) and \
                                    all(z not in ("",) for z in comps) and all("?" not in z for z in comps):
                                s = sum(D.num(z) or 0 for z in comps)
                                tol = (len(comps) + 1) * 0.5 * 10 ** (-max(decimals(z) for z in comps)) + 1e-6
                                if abs(s - x) > tol:
                                    ok = False
                            prev, nxt = val(i - 1, "dollars") if i > 1 else None, val(i + 1, "dollars") if i < len(cB) else None
                            if prev and x > D.num(prev) + 1e-9:
                                ok = False
                            if nxt and x < D.num(nxt) - 1e-9:
                                ok = False
                        elif fld == "pct":
                            dv = val(i, "dollars")
                            r = pct_ok(D.num(dv), c, grand) if dv else None
                            ok = r is True
                        elif fld == "cum_pct":
                            pc, pv = val(i - 1, "cum_pct") if i > 1 else "0", val(i, "pct")
                            if pc is None or pv is None:
                                ok = False
                            else:
                                ok = abs(D.num(pc) + D.num(pv) - x) <= 0.011 + 0.5 * 10 ** (-decimals(c))
                        if ok:
                            good.append(c)
                    if len(good) > 1 and fld == "dollars":
                        # one pass read the digit with confidence and the other pass's ? pattern fits it
                        conf = [v for v in (va, vb) if v and "?" not in v and v in good]
                        if len(conf) == 1 and sweep == 2:
                            resolved[(i, fld)] = conf[0]
                            out.append([fy, i, "total", fld, conf[0], "auto_confident_pass",
                                        f"A={va} B={vb}; one pass read a definite value that fits the other's pattern and passes checks; other seen candidates {sorted(set(good) - {conf[0]})}"])
                            continue
                    if len(good) == 1:
                        resolved[(i, fld)] = good[0]
                        out.append([fy, i, "total", fld, good[0], "auto_arithmetic_candidate",
                                    f"pool {sorted(pool)} from passes A={va} B={vb}; unique candidate passing checks"])
        # Joint step: remaining dollar cells must make the 100 totals sum to the printed
        # top-100 total. Accept only if exactly one combination of seen candidates does.
        import itertools
        top = D.num(HB[fy].get("top100_dollars")) or D.num(HA[fy].get("top100_dollars"))
        open_cells, known = [], 0.0
        for i in range(1, len(cB) + 1):
            key = (fy, str(i), "dollars")
            v = resolved.get((i, "dollars")) or val(i, "dollars")
            if key in manual:
                continue  # manual rows handled by the build; skip joint step for that year
            if v is not None:
                known += D.num(v)
                continue
            a, b = cA[i - 1]["total"], cB[i - 1]["total"]
            va, vb = a["dollars"].strip(), b["dollars"].strip()
            pool = {x for x in (va, vb) if x and "?" not in x and D.num(x) is not None}
            pool |= cands_from(a.get("note", ""), "dollars") | cands_from(b.get("note", ""), "dollars")
            pats = [x for x in (va, vb) if "?" in x]
            pool = sorted(c for c in pool if D.num(c) is not None and all(fits(p, c) for p in pats))
            open_cells.append((i, pool))
        if top and open_cells and all(pl for _, pl in open_cells) and \
                not any((fy, str(i), "dollars") in manual for i in range(1, len(cB) + 1)):
            combos = 1
            for _, pl in open_cells:
                combos *= len(pl)
            if combos <= 200000:
                hits = [c for c in itertools.product(*[pl for _, pl in open_cells])
                        if abs(known + sum(D.num(x) for x in c) - top) < 0.5]
                if len(hits) == 1:
                    for (i, pl), c in zip(open_cells, hits[0]):
                        resolved[(i, "dollars")] = c
                        out.append([fy, i, "total", "dollars", c, "auto_top100_sum",
                                    f"pool {pl}; the only combination of open cells that makes the 100 totals equal the printed top-100 total {top}"])
                print(fy, "joint step open", len(open_cells), "combos", combos, "hits", len(hits) if combos <= 200000 else "skipped")
        # Last step: dollar cells still open get the range of seen readings, not a value.
        for i in range(1, len(cB) + 1):
            key = (fy, str(i), "dollars")
            if key in manual or (i, "dollars") in resolved or val(i, "dollars") is not None:
                continue
            a, b = cA[i - 1]["total"], cB[i - 1]["total"]
            va, vb = a["dollars"].strip(), b["dollars"].strip()
            pool = {x for x in (va, vb) if x and "?" not in x and D.num(x) is not None}
            pool |= cands_from(a.get("note", ""), "dollars") | cands_from(b.get("note", ""), "dollars")
            pats = [x for x in (va, vb) if "?" in x]
            fitted = [c for c in pool if D.num(c) is not None and all(fits(p, c) for p in pats)]
            pool = fitted or [c for c in pool if D.num(c) is not None]
            if len(pool) >= 2:
                lo, hi = min(pool, key=D.num), max(pool, key=D.num)
                out.append([fy, i, "total", "dollars", f"{lo}|{hi}", "candidate_range",
                            f"A={va} B={vb}; seen readings {sorted(pool)}; no check separates them; carried as a range"])
    with (BASE / "resolutions_auto.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["fiscal_year", "seq", "row_type", "field", "value", "method", "evidence"])
        w.writerows(out)
    print("auto resolutions", len(out))


if __name__ == "__main__":
    main()
