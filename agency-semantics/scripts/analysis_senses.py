"""RQ1 sense audit: what does 'agentic' (and agentique / agentisch) mean in OpenAlex abstracts, by year?

Rules first (context window ±15 tokens around the match, plus a few fixed collocations), then a
hand-labelled random sample (data/clean/sense_samples/agentic_hand.csv) measures rule precision.
Output: data/clean/sense_agentic_by_year.csv, data/clean/sense_samples/agentic_rule_labels.csv
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))  # allow `python -I` runs
import json
import re
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).parents[1]
AI = re.compile(r"\b(ai|a\.i\.|artificial intelligence|llms?|large language models?|language models?|gpt[-\w]*|chatgpt|generative|"
                r"multi-agent|(ai|llm|autonomous|software|web|coding|computer[- ]use) agents?|workflows?|tool[- ]use|tool[- ]calling|rag|retrieval|"
                r"benchmarks?|chatbots?|copilots?|software|coding|robot\w*|reinforcement learning|orchestrat\w*|"
                r"machine learning|deep learning|neural|ki|ia|intelligence artificielle|künstliche|algorithm\w*|computing|cyber\w*|"
                r"prompt\w*|inference|foundation models?|vlms?|mllms?|reasoning models?)\b", re.I)
PSY = re.compile(r"\b(bandura|self-efficacy|efficacy|communion|communal|gender\w*|stereotyp\w*|personality|narcissis\w*|motivation\w*|"
                 r"identit\w*|students?|learners?|teachers?|pupils?|women|men|girls|boys|milgram|obedien\w*|interpersonal|warmth|"
                 r"traits?|leadership|narratives?|social cognitive|engagement|self-regulat\w*|well-being|wellbeing|parent\w*|"
                 r"adolescen\w*|children|psycholog\w*|sociolog\w*|emotion\w*|therap\w*|counsel\w*|career|feminin\w*|masculin\w*|"
                 r"power|status|dominance|values|goals?|life|personal|individuals?|human agency|subjectivit\w*|"
                 r"élèves|enseignants?|apprenants?|psychologie|sujet|schüler\w*|lehrkräfte|lernende)\b", re.I)
AI_COLLOC = re.compile(r"agenti(c|que|sch\w*)[ -](ai|ia|ki|systems?|systèmes?|workflows?|frameworks?|llms?|models?|tools?|coding|"
                       r"search|rag|pipelines?|architectures?|commerce|"
                       r"agents?|automation|coding agents?|benchmarks?)\b|\b(ia|ki|ai) agenti(c|que|sch\w*)", re.I)
PSY_COLLOC = re.compile(r"agentic (state|perspective|engagement|orientation|motives?|traits?|values|goals?|and communal|vs\.? communal|"
                        r"self|personality|narcissism|leadership|behaviou?r of (students|women|men))|communal and agentic|"
                        r"agentic( and|,) communal|agentic capacit\w* of (students|learners|teachers|people)", re.I)


def label(text):
    t = text or ""
    if AI_COLLOC.search(t):
        return "AI / computing"
    if PSY_COLLOC.search(t):
        return "psychology / social science"
    hits = [m.start() for m in re.finditer(r"agenti(c|que|sch)", t, re.I)]
    if not hits:
        return "unclassified"
    win = " ".join(t[max(0, h - 120): h + 140] for h in hits)
    a, p = len(AI.findall(win)), len(PSY.findall(win))
    if a == 0 and p == 0:
        a, p = len(AI.findall(t)), len(PSY.findall(t))
    if a > p:
        return "AI / computing"
    if p > a:
        return "psychology / social science"
    return "other / unclear"


def main():
    out = []
    tot = pd.read_csv(ROOT / "data/clean/openalex_terms.csv")
    for name, term, lang in (("agentic_en", "agentic", "en"), ("agentique_fr", "agentique", "fr"), ("agentisch_de", "agentisch", "de")):
        recs = json.loads((ROOT / f"data/raw/openalex_samples/{name}.json").read_text())
        for r in recs:
            r["label"] = label(f"{r['title']}. {r['abstract']}")
            r["sample"] = name
        df = pd.DataFrame(recs)
        df[["sample", "id", "year", "field", "title", "label"]].to_csv(ROOT / f"data/clean/sense_samples/{name}_rule_labels.csv", index=False)
        scope = "en" if lang == "en" else "any"
        yr = tot[(tot.term == term) & (tot.scope == scope)].set_index("period")["count"]
        g = df.groupby("year").label.value_counts().unstack(fill_value=0)
        for y, row in g.iterrows():
            n = row.sum()
            for lab, c in row.items():
                out.append(dict(sample=name, lang=lang, year=y, label=lab, n_sample=int(n), share=c / n,
                                total_works=int(yr.get(y, 0)), est_works=c / n * yr.get(y, 0)))
    pd.DataFrame(out).to_csv(ROOT / "data/clean/sense_agentic_by_year.csv", index=False)


if __name__ == "__main__":
    main()
