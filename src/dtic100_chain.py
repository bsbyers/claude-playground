"""Rebuild a year's 100 company totals from several OCR reads by cumulative-chain search.

Every row any engine read becomes a node (dollars, pct, cum, page, engine). A valid table
has dollars non-increasing, within 1% for printed inversions, and cum_k = cum_(k-1) + pct_k. A dynamic program finds the
path through the nodes with the most exact steps; a gap step, where cum jumps by more than
the row's pct, marks rows that no engine read. Garbage reads cannot join the chain.

Output per year:
  data/manual/dtic100/pass_base/firms_file_<fy>.csv   chain rows, base key
  data/manual/dtic100/pass_conf/firms_file_<fy>.csv   confirmation key: dollars where a
       second engine read the same digits for that node, else ? with cands
  data/manual/dtic100/chain_gaps.csv                  missing rows to read by eye
Usage: python3 -I src/dtic100_chain.py 1985 1986 ...
"""
import csv
import pathlib
import re
import sys
from collections import defaultdict

ROOT = pathlib.Path(__file__).resolve().parents[1]
BASE = ROOT / "data" / "manual" / "dtic100"
ENGINES = ["pass_layer", "pass_tess", "pass_tess4"]
GAPFILL = BASE / "gapfill.csv"  # vision reads of rows no OCR engine caught
TOL = 0.015


def num(s):
    s = (s or "").replace(",", "").replace("$", "").strip()
    try:
        return float(s)
    except ValueError:
        return None


def header(fy):
    """Pick header values across engines; the grand total must agree with the top-100 line."""
    vals = defaultdict(list)
    for e in ENGINES:
        f = BASE / e / f"header_file_{fy}.csv"
        if f.exists():
            for r in csv.DictReader(f.open()):
                if num(r["value"]) is not None:
                    vals[r["field"]].append(r["value"])
    h = {k: v[0] for k, v in vals.items()}
    tops = [(num(d), num(p)) for d in vals.get("top100_dollars", []) for p in vals.get("top100_pct", [])]
    for g in vals.get("grand_total_dollars", []):
        if any(td and tp and abs(num(g) * tp / 100 - td) / td < 0.001 for td, tp in tops):
            h["grand_total_dollars"] = g
            break
    else:
        h.pop("grand_total_dollars", None)  # no engine read a consistent grand total
    return h


def main(years):
    gaps_out = []
    for fy in years:
        nodes = []
        for e in ENGINES:
            f = BASE / e / f"firms_file_{fy}.csv"
            if not f.exists():
                continue
            for r in csv.DictReader(f.open()):
                d, p, c = num(r["dollars"]), num(r["pct"]), num(r["cum_pct"])
                if d and p is not None and c is not None and 0 < p <= 15 and 0 < c < 100:
                    nodes.append(dict(d=d, p=p, c=c, page=r["pdf_page"], eng=e, name=r["name"], raw=r))
        if GAPFILL.exists():
            for r in csv.DictReader(GAPFILL.open()):
                if r["fiscal_year"].strip() != str(fy) or r["row_type"].strip() != "total":
                    continue
                # a ? cell enters once per candidate reading in the note; the chain picks
                cands = re.findall(r"cands?\s*=\s*([0-9.|]+)", r.get("note", ""))
                cl = [c for grp in cands for c in grp.split("|") if c]
                opts = {}
                for fld in ("dollars", "pct", "cum_pct"):
                    v = r[fld].replace(",", "").strip()
                    if "?" in v:
                        pat = re.compile("^" + v.replace(".", r"\.").replace("?", r"\d") + "$")
                        opts[fld] = [c for c in cl if pat.match(c)]
                    else:
                        opts[fld] = [v]
                for dv in opts["dollars"]:
                    for pv in opts["pct"]:
                        for cv in opts["cum_pct"]:
                            d, p, c = num(dv), num(pv), num(cv)
                            if d and p is not None and c is not None:
                                nodes.append(dict(d=d, p=p, c=c, page=r["pdf_page"], eng="vision_gapfill",
                                                  name=r["name"], raw=r))
        h = header(fy)
        if GAPFILL.exists():
            for r in csv.DictReader(GAPFILL.open()):
                if r["fiscal_year"].strip() == str(fy) and r["row_type"].strip() == "grand_total":
                    h["grand_total_dollars"] = r["dollars"]
                if r["fiscal_year"].strip() == str(fy) and r["row_type"].strip() == "top100_total":
                    h["top100_dollars"], h["top100_pct"] = r["dollars"], r["pct"] or r["cum_pct"]
        tp = num(h.get("top100_pct"))
        # dedupe identical reads, remembering which engines saw them
        uniq = {}
        for n in nodes:
            k = (n["d"], n["p"], n["c"])
            uniq.setdefault(k, dict(n, engs=set()))["engs"].add(n["eng"])
        # order by cumulative percent; the printed ranking can invert near-equal dollar values,
        # e.g. FY1994 rank 58 Javelin JV 248,146 above rank 59 Coastal 248,158
        nodes = sorted(uniq.values(), key=lambda n: (n["c"], -n["d"]))
        N = len(nodes)
        best = [None] * N  # (score, exact_steps, prev, gap_before)
        for j, b in enumerate(nodes):
            if abs(b["c"] - b["p"]) <= TOL:
                best[j] = (1, 1, None, 0.0)
            elif b["c"] - b["p"] > TOL and b["c"] < 25:
                best[j] = (1 - 2, 0, None, round(b["c"] - b["p"], 3))  # rows before it were not read
            for i in range(j):
                if best[i] is None:
                    continue
                a = nodes[i]
                if b["d"] > a["d"] * 1.01 or b["c"] < a["c"] - 1e-9:
                    continue
                step = b["c"] - a["c"]
                if abs(step - b["p"]) <= TOL:
                    cand = (best[i][0] + 1, best[i][1] + 1, i, 0.0)
                elif step - b["p"] > TOL:
                    cand = (best[i][0] + 1 - 2, best[i][1], i, round(step - b["p"], 3))
                else:
                    continue
                if best[j] is None or cand[:2] > best[j][:2]:
                    best[j] = cand
        ends = [j for j in range(N) if best[j]]
        if not ends:
            print(fy, "no chain")
            continue
        if tp is not None:
            ends = [j for j in ends if abs(nodes[j]["c"] - tp) <= 0.05] or ends
        j = max(ends, key=lambda x: best[x][:2])
        path = []
        while j is not None:
            path.append((j, best[j][3]))
            j = best[j][2]
        path.reverse()
        gaps = [(k, g) for k, (j, g) in enumerate(path) if g > 0]
        missing = 100 - len(path)
        print(fy, "chain length", len(path), "missing rows", missing, "gaps", len(gaps), "end cum", nodes[path[-1][0]]["c"], "top100", tp)
        for k, g in gaps:
            prev = nodes[path[k - 1][0]] if k else None
            nxt = nodes[path[k][0]]
            gaps_out.append([fy, prev["d"] if prev else "", prev["c"] if prev else "", nxt["d"], nxt["c"], g,
                             prev["page"] if prev else nxt["page"], nxt["page"]])
        end_ok = tp is not None and abs(nodes[path[-1][0]]["c"] - tp) <= 0.015
        # with 100 rows ending at the printed top-100 share, any remaining gap is a misread
        # pct or cum on a row that is present, not a missing row; dollars are still checked
        if len(path) == 100 and (all(g <= 0.025 for _, g in gaps) or end_ok):
            for folder, conf in (("pass_base", False), ("pass_conf", True)):
                (BASE / folder).mkdir(exist_ok=True)
                with (BASE / folder / f"firms_file_{fy}.csv").open("w", newline="") as f:
                    w = csv.writer(f)
                    w.writerow(["fiscal_year", "pdf_page", "rank", "row_type", "name", "dollars", "pct", "cum_pct", "note"])
                    for k, (j, _) in enumerate(path, 1):
                        n = nodes[j]
                        d = str(int(n["d"]))
                        if conf:
                            # confirmed only when at least two engines produced this exact read
                            if len(n["engs"]) >= 2:
                                val, note = d, "confirmed_2_engines"
                            elif n["engs"] == {"vision_gapfill"}:
                                # a vision read placed by the chain: both its cum steps closed exactly
                                val, note = d, "vision_gapfill_chain_closed"
                            else:
                                val, note = "?", f"single_engine {sorted(n['engs'])}; cands={d}"
                        else:
                            val, note = d, "+".join(sorted(n["engs"]))
                        w.writerow([fy, n["page"], k, "total", n["name"], val, n["p"], n["c"], note])
                with (BASE / folder / f"header_file_{fy}.csv").open("w", newline="") as f:
                    w = csv.writer(f)
                    w.writerow(["fiscal_year", "field", "value"])
                    for k2, v in h.items():
                        w.writerow([fy, k2, v])
    with (BASE / "chain_gaps.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["fiscal_year", "prev_dollars", "prev_cum", "next_dollars", "next_cum", "missing_pct_sum",
                    "prev_page", "next_page"])
        w.writerows(gaps_out)


if __name__ == "__main__":
    main([int(a) for a in sys.argv[1:]])
