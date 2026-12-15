"""Who acts? Dependency parses (spaCy sm models, EN/DE/FR) of every agent sentence in the usage corpus.
Role of the agent term's head noun, and of any human noun in the same sentence:
  actor      subject of a non-copular verb, or agent of a passive ('by agents')
  described  subject of a copula / auxiliary-only clause ('agents are …')
  acted on   object, passive subject or oblique ('we deploy agents', 'agents are deployed', 'with agents')
  named only no clause role (titles, noun lists, modifiers)
Output: data/clean/usage_actor.csv, usage_summary_actor.csv
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))  # allow `python -I` runs

import pandas as pd
import spacy

from build_usage_corpus import RXC

C = Path(__file__).parents[1] / "data/clean"
MODELS = {"en": "en_core_web_sm", "de": "de_core_news_sm", "fr": "fr_core_news_sm"}
HUMAN = re.compile(r"^(?:users?|humans?|people|persons?|developers?|engineers?|employees?|workers?|staff|customers?|individuals?|operators?|clinicians?|teachers?|students?|"
                   r"mensch(?:en)?|nutzer\w*|nutzende\w*|mitarbeit\w*|entwickler\w*|beschäftigte\w*|lehrkräfte\w*|kund\w*|anwender\w*|fachkräfte|"
                   r"humains?|utilisateur\w*|personnes?|salariés?|développeur\w*|travailleurs?|employés?|enseignant\w*|opérateur\w*)$", re.I)
SUBJ = {"nsubj", "sb", "csubj"}
PASSIVE_SUBJ = {"nsubjpass", "nsubj:pass", "sbp"}
OBJ = {"dobj", "obj", "oa", "da", "iobj", "dative", "pobj", "obl", "obl:arg", "oc", "op", "og"}
COPULA = {"be", "sein", "être", "become", "werden", "devenir", "remain", "bleiben", "rester"}


BY = {"by", "durch", "par", "von"}          # passive agent / 'through' = the AI does it
WITH = {"with", "using", "via", "through", "mit", "mittels", "avec", "grâce", "à"}   # instrument = AI is used


def role(tok):
    d = tok.dep_.lower()
    head_prep = tok.head.lower_ if tok.head.pos_ == "ADP" else (tok.head.lower_ if d == "pobj" else None)
    if d in ("pobj", "nk") or d.startswith("obl"):
        case = [c.lower_ for c in tok.children if c.dep_.lower() in ("case",)]
        prep = (case[0] if case else None) or head_prep
        if prep in BY and not (prep == "von" and d == "nk"):
            return "actor"
        if prep in WITH:
            return "acted on / used"
        return "named only"
    if d in SUBJ:
        h = tok.head
        aux_only = h.lemma_.lower() in COPULA and not any(c.dep_.lower() in ("oc", "acomp", "xcomp", "ccomp") and c.pos_ == "VERB" for c in h.children)
        if h.pos_ == "AUX" and any(c.pos_ == "VERB" and c.dep_.lower() in ("oc", "xcomp", "ccomp") for c in h.children):
            return "actor"  # DE modal: 'KI-Agenten … stärken können' (subject attaches to the modal)
        if h.pos_ == "AUX" or aux_only or any(c.dep_.lower() in ("cop",) for c in h.children):
            return "described"
        return "actor" if h.pos_ in ("VERB", "AUX") else "described"
    if d in PASSIVE_SUBJ:
        return "acted on / used"
    if d in ("obl:agent",) or (d == "sbp"):
        return "actor"
    if d in OBJ:
        return "acted on / used"
    if d in ("conj",):
        return role(tok.head) if tok.head is not tok else "named only"
    return "named only"


def agent_head(doc, span):
    toks = [t for t in doc if t.idx < span[1] and t.idx + len(t.text) > span[0]]
    if not toks:
        return None
    nouns = [t for t in toks if t.pos_ in ("NOUN", "PROPN")] or toks
    # the token whose head lies outside the span is the phrase head; else the last noun
    for t in nouns:
        if t.head not in toks or t.head is t:
            return t
    return nouns[-1]


def climb(h):
    """'AI agent systems' → systems; 'agentic AI' → AI: follow compound / adjectival links up to the phrase head."""
    seen = 0
    while h.dep_.lower() in ("compound", "amod", "nmod" if False else "_", "nk_") and h.head is not h and h.head.pos_ in ("NOUN", "PROPN") and seen < 4:
        h, seen = h.head, seen + 1
    return h


def main():
    df = pd.read_csv(C / "usage_coded.csv")
    ag = df[df.family == "agent"].copy()
    out = []
    for lang, g in ag.groupby("lang"):
        nlp = spacy.load(MODELS[lang], disable=["ner"])
        for (i, r), doc in zip(g.iterrows(), nlp.pipe(g.sentence.tolist(), batch_size=64)):
            m = RXC[("agent", lang)].search(r.sentence)
            h = agent_head(doc, m.span()) if m else None
            if h is not None:
                h = climb(h)
            a_role = role(h) if h is not None else "named only"
            hums = [t for t in doc if HUMAN.match(t.text) and t.pos_ in ("NOUN", "PROPN")]
            h_roles = [role(t) for t in hums]
            out.append(dict(idx=i, source=r.source, lang=lang, period=r.period, year=r.year, agent_head=h.text if h is not None else "",
                            agent_dep=h.dep_ if h is not None else "", agent_role=a_role, human_present=bool(hums),
                            human_role=("actor" if "actor" in h_roles else "acted on / used" if "acted on / used" in h_roles else "described" if "described" in h_roles
                                        else "named only") if hums else "absent", sentence=r.sentence))
    res = pd.DataFrame(out)
    res.to_csv(C / "usage_actor.csv", index=False)
    rows = []
    for keys, g in res.groupby(["source", "lang"]):
        for rl in ("actor", "described", "acted on / used", "named only"):
            rows.append(dict(source=keys[0], lang=keys[1], who="agent", role=rl, share=(g.agent_role == rl).mean(), n=len(g)))
        hp = g[g.human_present]
        for rl in ("actor", "described", "acted on / used", "named only"):
            rows.append(dict(source=keys[0], lang=keys[1], who="human (when present)", role=rl, share=(hp.human_role == rl).mean() if len(hp) else None, n=len(hp)))
        rows.append(dict(source=keys[0], lang=keys[1], who="human", role="present", share=g.human_present.mean(), n=len(g)))
    s = pd.DataFrame(rows)
    s.to_csv(C / "usage_summary_actor.csv", index=False)
    print((s.pivot_table(index=["source", "lang"], columns=["who", "role"], values="share") * 100).round(0).to_string())
    print(s.groupby(["source", "lang"]).n.max())
    clause = res[res.agent_role != "named only"]
    print("agent actor share among clause mentions:", (clause.groupby(["source", "lang"]).agent_role.value_counts(normalize=True).unstack() * 100).round(0).to_string())


if __name__ == "__main__":
    main()
