"""Swiss lens (RQ5, RQ6, CH slices).
(a) Document-level trilingual alignment: Swiss parliamentary business items exist in DE, FR, IT under one ID.
    For items whose German text contains a ladder word, which renderings appear in the French / Italian versions?
(b) Usage over time in each language version (items per year containing the term), 1990–2026.
Output: data/clean/swiss_alignment.csv, data/clean/swiss_business_terms.csv
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))  # allow `python -I` runs
import json
import math
import re
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).parents[1]
RAW = ROOT / "data/raw/swiss"
FIELDS = ["Title", "SubmittedText", "ReasonText", "InitialSituation"]
SRC = {"Selbstbestimmung": r"selbstbestimm", "Souveränität": r"souveränität", "Mündigkeit": r"\bmündig|mündigkeit",
       "Eigenverantwortung": r"eigenverantwort|selbstverantwort", "Entscheidungsfreiheit": r"entscheidungsfreiheit|wahlfreiheit",
       "Handlungsfähigkeit": r"handlungsfähig|handlungsspielraum", "Mitbestimmung": r"mitbestimm|mitsprache",
       "digitale Souveränität": r"digitale[n]? souveränität|datensouveränität"}
TGT = {
    "fr": [("autodétermination", r"autodétermin"), ("souveraineté", r"souverain"), ("autonomie", r"autonom"), ("responsabilité individuelle / propre", r"responsabilité (individuelle|propre|personnelle)|propre responsabilité"),
           ("liberté de choix / libre choix", r"liberté de choi|libre choix|liberté du choix"), ("capacité d'agir / d'action", r"capacité d.agir|capacité d.action|marge de manœuvre"),
           ("participation / cogestion", r"participation|cogestion|codécision"), ("majeur / émancipé / responsable", r"\bmajeur|émancip|citoyens? responsables?"),
           ("indépendance", r"indépendan"), ("liberté", r"libert")],
    "it": [("autodeterminazione", r"autodetermin"), ("sovranità", r"sovran"), ("autonomia", r"autonom"), ("responsabilità individuale / propria", r"responsabilità (individuale|propria|personale)"),
           ("libertà di scelta", r"libertà di scelta|libera scelta"), ("capacità d'azione", r"capacità d.azione|capacità di agire|margine di manovra"),
           ("partecipazione / cogestione", r"partecipazion|cogestion|codecision"), ("maggiorenne / emancipato / responsabile", r"maggiorenn|emancip|cittadini responsabili"),
           ("indipendenza", r"indipenden"), ("libertà", r"libertà")],
}


ANY = re.compile(r"selbstbestimm|souverän|mündig|eigenverantwort|selbstverantwort|entscheidungsfreiheit|wahlfreiheit|handlungsfähig|"
                 r"handlungsspielraum|mitbestimm|mitsprache|datensouverän|künstliche[n]? intelligenz|autodétermin|souverain|"
                 r"intelligence artificielle|autodetermin|sovran|intelligenza artificiale", re.I)


def load(lang):
    """Full business dump if present (gitignored, ~110–150 MB/language); else the committed compact subset."""
    p = RAW / f"business_{lang}.jsonl"
    sub = RAW / f"business_{lang}_subset.jsonl.gz"
    if p.exists():
        rows = [json.loads(l) for l in p.read_text().split("\n") if l.strip()]
    elif sub.exists():
        import gzip
        rows = [json.loads(l) for l in gzip.open(sub, "rt", encoding="utf-8").read().split("\n") if l.strip()]
    else:
        return None
    for r in rows:
        r["text"] = " ".join((r.get(f) or "") for f in FIELDS)
        r["text"] = re.sub(r"<[^>]+>", " ", r["text"])
        m = re.search(r"\((\-?\d+)", r.get("SubmissionDate") or "")
        r["year"] = pd.to_datetime(int(m.group(1)), unit="ms").year if m else int(str(r["ID"])[:4])
    return {r["ID"]: r for r in rows}


def write_subsets(docs):
    """Keep items where any language version mentions a tracked term, plus per-year totals → small committed cache."""
    import gzip
    keep = {i for d in docs.values() if d for i, r in d.items() if ANY.search(r["text"])}
    for lang, d in docs.items():
        if d is None or not (RAW / f"business_{lang}.jsonl").exists():
            continue
        with gzip.open(RAW / f"business_{lang}_subset.jsonl.gz", "wt", encoding="utf-8") as f:
            for i in keep:
                if i in d:
                    r = d[i]
                    f.write(json.dumps(dict(ID=i, SubmissionDate=r.get("SubmissionDate"), Title=r["text"]), ensure_ascii=False) + "\n")
        tot = pd.Series([r["year"] for r in d.values()]).value_counts().sort_index()
        tot.rename("items").to_csv(RAW / f"business_{lang}_totals.csv")


def entropy(sh):
    return -sum(p * math.log2(p) for p in sh if p > 0)


def main():
    de, fr, it = load("DE"), load("FR"), load("IT")
    write_subsets({"DE": de, "FR": fr, "IT": it})
    other = {"fr": fr, "it": it}
    out = []
    for src, rx in SRC.items():
        ids = [i for i, r in de.items() if re.search(rx, r["text"], re.I)]
        for tl, cats in TGT.items():
            if other[tl] is None:
                continue
            counts = {lab: 0 for lab, _ in cats}
            counts["none of these"] = 0
            n = 0
            for i in ids:
                t = other[tl].get(i, {}).get("text", "")
                if not t.strip():
                    continue
                n += 1
                lab = next((lab for lab, r2 in cats if re.search(r2, t, re.I)), "none of these")
                counts[lab] += 1
            H = entropy([v / n for v in counts.values()]) if n else None
            for lab, v in counts.items():
                out.append(dict(source_term=src, target_lang=tl, rendering=lab, count=v, n=n, share=v / n if n else None,
                                entropy_bits=H, effective=2 ** H if H is not None else None))
    al = pd.DataFrame(out)
    al.to_csv(ROOT / "data/clean/swiss_alignment.csv", index=False)
    # (b) usage per year in each language version
    TERMS = {"de": SRC, "fr": {"autodétermination": r"autodétermin", "souveraineté": r"souverainet", "souveraineté numérique": r"souveraineté numérique|souveraineté des données",
                               "intelligence artificielle": r"intelligence artificielle"},
             "it": {"autodeterminazione": r"autodetermin", "sovranità": r"sovranità", "sovranità digitale": r"sovranità digitale|sovranità dei dati",
                    "intelligenza artificiale": r"intelligenza artificiale"}}
    TERMS["de"] = {**SRC, "künstliche Intelligenz": r"künstliche[n]? intelligenz"}
    rows = []
    for lang, docs in (("de", de), ("fr", fr), ("it", it)):
        if docs is None:
            continue
        tp = RAW / f"business_{lang.upper()}_totals.csv"
        tot = (pd.read_csv(tp, index_col=0)["items"] if tp.exists() else pd.Series([r["year"] for r in docs.values()]).value_counts())
        for t, rx in TERMS[lang].items():
            c = pd.Series([r["year"] for r in docs.values() if re.search(rx, r["text"], re.I)]).value_counts()
            for y in range(1990, 2027):
                rows.append(dict(source="swiss_business", lang=lang, country="CH", term=t, period=y, count=int(c.get(y, 0)),
                                 total=int(tot.get(y, 0)), rate=c.get(y, 0) / tot.get(y, 1) * 1000))
    pd.DataFrame(rows).to_csv(ROOT / "data/clean/swiss_business_terms.csv", index=False)
    e = al.groupby(["source_term", "target_lang"]).agg(n=("n", "first"), eff=("effective", "first")).round(2)
    print(e.to_string())
    for (s, t), g in al.groupby(["source_term", "target_lang"]):
        top = g.sort_values("share", ascending=False).head(4)
        print(s, t, " | ".join(f"{r.rendering} {r.share:.0%}" for r in top.itertuples()))


if __name__ == "__main__":
    main()
