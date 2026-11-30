"""Roll FPDS-era DoD obligations up to parent families, per fiscal year.

Input  data/interim/usaspending/dod_contracts_fy*.csv.gz, from usaspending_dod_aggregate.py
Rules  data/manual/fpds_parent_rules.csv
Output data/clean/fpds_family_year.csv, long format

Columns: fiscal_year, basis, scope, family, net_obligation_usd
  basis
    contemporaneous_parent  primary, per PREREG amendment A-1. Key is the as-reported
                            parent name, else the as-reported recipient name, normalized,
                            then mapped through the rules file. 50/50 JVs split.
    contracting_entity      the as-reported recipient name, normalized, no roll-up.
    backfilled_parent_uei   USAspending parent UEI or DUNS as given. Anachronistic, shown
                            only as a robustness case.
  scope
    all          every net obligation, awarding agency DoD
    goods        product PSC only, numeric first character
    funding_dod  rows whose funding agency is also DoD
Units: nominal U.S. dollars, net of deobligations.

Usage: python3 -I src/fpds_families.py
"""
import csv
import glob
import pathlib
import re
from collections import defaultdict

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
SUFFIX = re.compile(r"\b(THE|INC|INCORPORATED|CORP|CORPORATION|CO|COMPANY|LLC|L L C|LTD|LIMITED|PLC|LP|L P)\b")


def norm(s):
    s = re.sub(r"[^A-Z0-9& ]", " ", str(s).upper())
    return " ".join(SUFFIX.sub(" ", s).split())


def load_rules():
    rules = list(csv.DictReader((ROOT / "data/manual/fpds_parent_rules.csv").open()))
    for r in rules:
        r["rx"] = re.compile(r["pattern"])
        r["order"] = int(r["order"])
        r["fy_from"], r["fy_to"], r["share"] = int(r["fy_from"]), int(r["fy_to"]), float(r["share"])
    return sorted(rules, key=lambda r: r["order"])


def allocate(key, fy, rules, cache):
    """Return list of (family, share) for a normalized name in a fiscal year."""
    ck = (key, fy)
    if ck in cache:
        return cache[ck]
    out = None
    for r in rules:
        if r["fy_from"] <= fy <= r["fy_to"] and r["rx"].search(key):
            if r["source_type"] == "jv_split":
                out = [(x["family"], x["share"]) for x in rules
                       if x["pattern"] == r["pattern"] and x["fy_from"] <= fy <= x["fy_to"]]
            else:
                out = [(r["family"], 1.0)]
            break
    if out is None:
        out = [(key or "UNIDENTIFIED", 1.0)]
    cache[ck] = out
    return out


def main():
    rules = load_rules()
    cache = {}
    rows = []
    done = {r["fiscal_year"] for r in csv.DictReader((ROOT / "data/raw/usaspending/manifest.csv").open())}
    for f in sorted(glob.glob(str(ROOT / "data/interim/usaspending/dod_contracts_fy*.csv.gz"))):
        if re.search(r"fy(\d{4})", f).group(1) not in done:  # only years logged complete
            continue
        d = pd.read_csv(f, dtype=str, keep_default_na=False,
                        usecols=["fiscal_year", "funding_is_dod", "parent_id", "parent_name_raw",
                                 "recipient_name_raw", "psc_key", "net_obligation"])
        fy = int(d.fiscal_year.iloc[0])
        d["net"] = d.net_obligation.astype(float)
        d["goods"] = d.psc_key.str[:1].str.isdigit()
        d["pkey"] = [norm(p) if norm(p) else norm(r) for p, r in zip(d.parent_name_raw, d.recipient_name_raw)]
        d["rkey"] = d.recipient_name_raw.map(norm)
        scopes = {"all": d, "goods": d[d.goods], "funding_dod": d[d.funding_is_dod == "1"]}
        for scope, s in scopes.items():
            acc = defaultdict(float)
            for k, v in s.groupby("pkey").net.sum().items():
                for fam, sh in allocate(k, fy, rules, cache):
                    acc[fam] += v * sh
            for fam, v in acc.items():
                rows.append((fy, "contemporaneous_parent", scope, fam, round(v, 2)))
            if scope == "all":
                for k, v in s.groupby("rkey").net.sum().items():
                    rows.append((fy, "contracting_entity", scope, k or "UNIDENTIFIED", round(v, 2)))
                for k, v in s.groupby("parent_id").net.sum().items():
                    rows.append((fy, "backfilled_parent_uei", scope, k or "UNIDENTIFIED", round(v, 2)))
        print(fy, "done", flush=True)
    out = pd.DataFrame(rows, columns=["fiscal_year", "basis", "scope", "family", "net_obligation_usd"])
    # Keep the 300 largest per group and one ALL_OTHER residual row, so the denominator,
    # CR-N up to 100 and the HHI bounds are unchanged while the file stays small.
    out = out.sort_values("net_obligation_usd", ascending=False)
    out["rk"] = out.groupby(["fiscal_year", "basis", "scope"]).cumcount()
    head = out[out.rk < 300]
    tail = (out[out.rk >= 300].groupby(["fiscal_year", "basis", "scope"]).net_obligation_usd.sum()
            .reset_index().assign(family="ALL_OTHER"))
    out = pd.concat([head.drop(columns="rk"), tail])[["fiscal_year", "basis", "scope", "family", "net_obligation_usd"]]
    out.to_csv(ROOT / "data/clean/fpds_family_year.csv.gz", index=False)
    print("rows", len(out))


if __name__ == "__main__":
    main()
