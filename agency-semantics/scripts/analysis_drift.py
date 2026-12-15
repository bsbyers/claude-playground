"""Semantic rate of change of 'agentic' (EN agentic, DE agentisch, FR agentique, IT agentico) and of the human-agency
nouns (EN human agency…, DE Handlungsfähigkeit, FR agentivité / pouvoir d'agir, IT agentività), by language and period.

Per language × period (quarters 2022Q1–2026Q4 for the adjective; years 2016–2026 for the nouns):
  ai_share     share of sentences whose sense is AI/computing (rule labeller from analysis_senses, extended to Italian)
  s            position on a human ↔ machine meaning axis (0 = human pole, 1 = machine pole), mean over sentences
               human pole  = centroid of psychology-sense 'agentic' sentences 2010–2019 (EN, DE, FR pooled per language, then averaged)
               machine pole = centroid of 'AI agent' sentences from research papers (usage corpus, EN/DE/FR, averaged by language)
               both poles come from texts NOT used in the period measurements (except 2016–19 adjective sentences, see FINDINGS)
  spread       mean cosine distance of sentences to their period centroid (semantic breadth)
  to_en        cosine between the period centroid and the English centroid of the same period (cross-language convergence)
95% intervals by bootstrap over sentences. Embeddings: paraphrase-multilingual-mpnet-base-v2 (same model as F1).
Outputs: data/clean/drift_periods.csv, data/clean/drift_summary.csv, data/clean/drift_sentences.csv.gz
"""
import json
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))  # allow `python -I` runs

import numpy as np
import pandas as pd

from analysis_senses import AI, PSY, label as label_base

ROOT = Path(__file__).parents[1]
S = ROOT / "data/raw/openalex_samples"
C = ROOT / "data/clean"
MODEL = "sentence-transformers/paraphrase-multilingual-mpnet-base-v2"
rng = np.random.default_rng(42)

ADJ = {"en": ("agentic_q_en", r"\bagentic\b"), "de": ("agentisch_q_de", r"\bagentisch\w*"),
       "fr": ("agentique_q_fr", r"\bagentiques?\b"), "it": ("agentico_q_it", r"\bagentic[oaih]e?\b")}
ADJ_BASE = {"en": "agentic_en", "de": "agentisch_de", "fr": "agentique_fr"}  # yearly samples, used for 2016–2021
NOUN = {"en": ("human_agency_en", r"\b(human|personal|individual) agency\b|\bsense of agency\b"),
        "de": ("handlungsfaehigkeit_de", r"\bhandlungsfähigkeit\b"),
        "fr": ("agentivite_fr", r"\bagentivité\b|\bpouvoir d'agir\b"),
        "it": ("agentivita_it", r"\bagentività\b")}
IT_AI = re.compile(r"\b(intelligenza artificiale|ia|modell[io] linguistic[io]|llm|agenti ia|automazione)\b", re.I)
IT_PSY = re.compile(r"\b(studenti|insegnanti|psicolog\w*|apprendimento|identità|bambini|donne|genere)\b", re.I)
SPLIT = re.compile(r"(?<=[.!?])\s+(?=[A-ZÀ-ÖØ-Ý«\"(])")


def label(text, lang):
    """analysis_senses.label for EN/DE/FR; for Italian add Italian AI/psychology cue words."""
    if lang != "it":
        return label_base(text)
    t = text or ""
    if re.search(r"\bia\s+agentic[ao]|agentic[ao]\s+ia\b|\bAI\s+agentic[ao]|sistemi agentici|agenti(ci)? IA", t):
        return "AI / computing"
    # Italian 'ai' is also a preposition ('to the'): count only unambiguous AI cues, never bare 'ai'
    t_ = re.sub(r"\bai\b", " ", t, flags=re.I)
    a = len(IT_AI.findall(t_)) + len(AI.findall(t_)); p = len(IT_PSY.findall(t)) + len(PSY.findall(t))
    return "AI / computing" if a > p else ("psychology / social science" if p > a else "other / unclear")


def sentences(recs, rx, lang, kind):
    out = []
    for r in recs:
        text = f"{r.get('title') or ''}. {r.get('abstract') or ''}"
        hits = [s for s in SPLIT.split(text) if re.search(rx, s, re.I) and 20 <= len(s) <= 600][:2]  # ≤2 per paper
        sense = label(text, lang)
        for s in hits:
            out.append(dict(lang=lang, kind=kind, period=str(r.get("period") or r["year"]), year=int(r["year"]),
                            doc=r["id"], sense=sense, sentence=s))
    return out


def load():
    rows = []
    for lang, (name, rx) in ADJ.items():
        p = S / f"{name}.json"
        if p.exists():
            recs = json.loads(p.read_text())
            rows += sentences(recs, rx, lang, "adj_q")
            rows += sentences([dict(r, period=str(r["year"])) for r in recs], rx, lang, "adj_qy")  # same papers, pooled by year
        if lang in ADJ_BASE:  # yearly baseline sentences (also feed the human pole, 2010–2019 only)
            recs = [r for r in json.loads((S / f"{ADJ_BASE[lang]}.json").read_text()) if 2010 <= r["year"] <= 2021]
            rows += sentences(recs, rx, lang, "adj_y")
    for lang, (name, rx) in NOUN.items():
        p = S / f"{name}.json"
        if p.exists():
            rows += sentences(json.loads(p.read_text()), rx, lang, "noun_y")
    return pd.DataFrame(rows)


CACHE = ROOT / "data/raw/embed_cache.npz"  # sentence → embedding, so reruns don't re-encode


def embed(texts):
    import hashlib
    texts = list(texts)
    keys = [hashlib.sha1(t.encode()).hexdigest() for t in texts]
    cache = dict(np.load(CACHE)) if CACHE.exists() else {}
    todo = sorted({k: t for k, t in zip(keys, texts) if k not in cache}.items())
    if todo:
        from sentence_transformers import SentenceTransformer
        m = SentenceTransformer(MODEL, device="cpu")
        e = m.encode([t for _, t in todo], batch_size=64, show_progress_bar=False, normalize_embeddings=True)
        cache.update({k: v for (k, _), v in zip(todo, np.asarray(e, dtype=np.float32))})
        np.savez_compressed(CACHE, **cache)
    return np.stack([cache[k] for k in keys])


def unit(v):
    return v / np.linalg.norm(v)


def main():
    d = load()
    d = d.drop_duplicates(["lang", "kind", "doc", "sentence"]).reset_index(drop=True)
    print(d.groupby(["kind", "lang"]).size().to_string())
    E = embed(d.sentence)
    # poles
    hp = d[(d.kind == "adj_y") & (d.year <= 2019) & (d.sense == "psychology / social science")]
    human = unit(np.mean([unit(E[g.index].mean(0)) for _, g in hp.groupby("lang")], axis=0))
    ag = pd.read_csv(C / "usage_sentences.csv")
    ag = ag[(ag.family == "agent") & (ag.source == "papers")]
    EA = embed(ag.sentence)
    machine = unit(np.mean([unit(EA[np.where(ag.lang.values == l)[0]].mean(0)) for l in sorted(ag.lang.unique())], axis=0))
    axis = machine - human
    d["s"] = (E - human) @ axis / (axis @ axis)
    d["ai"] = d.sense.eq("AI / computing").astype(float)
    out = []
    for (kind, lang, per), g in d[d.kind.isin(["adj_q", "adj_qy", "noun_y", "adj_y"])].groupby(["kind", "lang", "period"]):
        idx = g.index.values
        cen = unit(E[idx].mean(0))
        boot = [d.s.values[rng.choice(idx, len(idx))].mean() for _ in range(300)]
        en = d[(d.kind == kind) & (d.lang == "en") & (d.period == per)].index.values
        out.append(dict(kind=kind, lang=lang, period=per, n=len(idx), docs=g.doc.nunique(),
                        ai_share=g.ai.mean(), s=g.s.mean(), s_lo=np.percentile(boot, 2.5), s_hi=np.percentile(boot, 97.5),
                        spread=float(np.mean(1 - E[idx] @ cen)),
                        to_en=float(cen @ unit(E[en].mean(0))) if len(en) and lang != "en" else np.nan))
    per = pd.DataFrame(out)
    per.to_csv(C / "drift_periods.csv", index=False)
    # summary: speed for the adjective, by language
    summ = []
    q = per[per.kind == "adj_q"].copy()
    q["t"] = q.period.str[:4].astype(int) + (q.period.str[-1].astype(int) - 1) / 4
    for lang, g in q.groupby("lang"):
        g = g[g.n >= 15].sort_values("t")
        if len(g) < 4:
            continue
        b = np.polyfit(g.t, g.s, 1)[0]
        cross = g[g.ai_share >= 0.5].t.min()
        summ.append(dict(lang=lang, quarters=len(g), slope_s_per_year=b, first_quarter_ai_majority=cross,
                         s_first=g.s.iloc[0], s_last=g.s.iloc[-1], ai_first=g.ai_share.iloc[0], ai_last=g.ai_share.iloc[-1],
                         spread_first=g.spread.iloc[0], spread_last=g.spread.iloc[-1], to_en_last=g.to_en.iloc[-1]))
    pd.DataFrame(summ).to_csv(C / "drift_summary.csv", index=False)
    d.drop(columns=[]).to_csv(C / "drift_sentences.csv.gz", index=False)
    print(pd.DataFrame(summ).round(3).to_string())


if __name__ == "__main__":
    main()
