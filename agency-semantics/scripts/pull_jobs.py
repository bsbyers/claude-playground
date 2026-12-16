"""Job postings: Hacker News 'Ask HN: Who is hiring?' threads, Jan 2018 to Dec 2026.

Each top-level comment in a monthly thread is one job posting (first line is usually 'Company | Role | Location').
We fetch each thread's full comment tree from the public Algolia HN API, keep only top-level comments, and count postings
that use each phrase. Raw trees are cached gzipped in data/raw/hn_jobs/ (gitignored, ~40 MB; re-fetch with this script).
Derived files (committed):
  data/clean/jobs_hn_monthly.csv   month, postings, and postings matching each phrase, by region
  data/clean/jobs_hn_matches.csv   header line of every posting matching a focus phrase (company | role | location)
Generic User-Agent; no personal data sent. Run with python -I.
"""
import gzip, json, re, time, sys
from pathlib import Path
import requests
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "hn_jobs"; RAW.mkdir(parents=True, exist_ok=True)
CLEAN = ROOT / "data" / "clean"
S = requests.Session(); S.verify = "/root/.ccr/ca-bundle.crt"; S.headers["User-Agent"] = "research-client/0.1"
API = "https://hn.algolia.com/api/v1"
OFFLINE = "--offline" in sys.argv

PHRASES = {  # applied to the posting text (HTML stripped, lower-cased)
    "high agency": r"\bhigh[- ]agency\b",
    "agency (any)": r"\bagency\b",
    "agentic": r"\bagentic\b",
    "AI agent(s)": r"\b(?:ai|llm|autonomous|coding|software) agents?\b",
    "agent (any)": r"\bagents?\b",
    "self-starter": r"\bself[- ]starters?\b",
    "ownership": r"\b(?:high|extreme|full|end-to-end) ownership\b",
    "sovereign": r"\bsovereign(?:ty)?\b",
}
TITLE = {"agentic": r"\bagentic\b", "agent": r"\bagents?\b"}  # in the header line only: job titles / product lines
US = r"\b(?:usa?|united states|new york|nyc|san francisco|sf|bay area|seattle|boston|austin|los angeles|chicago|denver|" \
     r"palo alto|mountain view|menlo park|san jose|oakland|brooklyn|washington,? dc|atlanta|miami|portland|" \
     r"ca|ny|wa|ma|tx|co)\b"
EU = r"\b(?:london|uk|united kingdom|berlin|munich|m[uü]nchen|hamburg|germany|zurich|z[uü]rich|geneva|lausanne|basel|switzerland|" \
     r"paris|france|amsterdam|netherlands|stockholm|sweden|copenhagen|denmark|oslo|norway|helsinki|finland|dublin|ireland|" \
     r"madrid|barcelona|spain|lisbon|portugal|milan|rome|italy|vienna|austria|warsaw|poland|prague|brussels|belgium|" \
     r"tallinn|estonia|europe|emea|eu)\b"


def threads():
    out, page = [], 0
    while True:
        r = S.get(f"{API}/search_by_date", params={"tags": "story,author_whoishiring", "hitsPerPage": 200, "page": page}, timeout=30)
        r.raise_for_status(); h = r.json()
        out += [x for x in h["hits"] if "who is hiring" in x["title"].lower()]
        page += 1
        if page >= h["nbPages"]:
            break
        time.sleep(1)
    return out


def tree(sid):
    f = RAW / f"{sid}.json.gz"
    if f.exists():
        return json.loads(gzip.open(f).read())
    if OFFLINE:
        return None
    for a in range(4):
        try:
            r = S.get(f"{API}/items/{sid}", timeout=120); r.raise_for_status()
            gzip.open(f, "wb").write(r.content)
            time.sleep(1.5)
            return r.json()
        except Exception as e:  # noqa: BLE001
            print("retry", sid, a, e, flush=True); time.sleep(10 * (a + 1))
    return None


def plain(html):
    t = re.sub(r"<p>", "\n", html or "")
    t = re.sub(r"<[^>]+>", " ", t)
    return (t.replace("&#x2F;", "/").replace("&quot;", '"').replace("&#x27;", "'").replace("&amp;", "&")
             .replace("&gt;", ">").replace("&lt;", "<"))


def main():
    idx = RAW / "threads.json"
    if idx.exists():
        ts = json.loads(idx.read_text())
    else:
        ts = threads(); idx.write_text(json.dumps(ts))
    ts = sorted({t["objectID"]: t for t in ts}.values(), key=lambda t: t["created_at"])
    rows, hits = [], []
    for t in ts:
        month = t["created_at"][:7]
        if month < "2018-01":
            continue
        tr = tree(t["objectID"])
        if tr is None:
            print("missing", month, flush=True); continue
        posts = [c for c in tr.get("children", []) if c.get("text")]
        cnt = {"month": month, "postings": len(posts)}
        for reg in ("US", "Europe"):
            cnt[f"postings_{reg}"] = 0
        for c in posts:
            txt = plain(c["text"]); low = txt.lower()
            head = txt.strip().split("\n")[0][:220]; hl = head.lower()
            reg = "Europe" if re.search(EU, hl) and not re.search(US, hl) else "US" if re.search(US, hl) else "other/remote"
            if reg != "other/remote":
                cnt[f"postings_{reg}"] += 1
            for k, rx in PHRASES.items():
                if re.search(rx, low):
                    cnt[k] = cnt.get(k, 0) + 1
                    if reg != "other/remote":
                        cnt[f"{k} | {reg}"] = cnt.get(f"{k} | {reg}", 0) + 1
            for k, rx in TITLE.items():
                if re.search(rx, hl):
                    cnt[f"title: {k}"] = cnt.get(f"title: {k}", 0) + 1
            if re.search(PHRASES["high agency"], low) or re.search(PHRASES["agentic"], low):
                m = re.search(r"[^.\n]{0,120}\b(?:high[- ]agency|agentic)\b[^.\n]{0,120}", txt, re.I)
                hits.append({"month": month, "region": reg, "header": head,
                             "high_agency": bool(re.search(PHRASES["high agency"], low)),
                             "agentic": bool(re.search(PHRASES["agentic"], low)),
                             "context": m.group(0).strip() if m else ""})
        rows.append(cnt); print(month, cnt["postings"], cnt.get("high agency", 0), cnt.get("agentic", 0), flush=True)
    df = pd.DataFrame(rows).fillna(0)
    df.to_csv(CLEAN / "jobs_hn_monthly.csv", index=False)
    pd.DataFrame(hits).to_csv(CLEAN / "jobs_hn_matches.csv", index=False)
    print("wrote", len(df), "months,", len(hits), "matches")


if __name__ == "__main__":
    main()
