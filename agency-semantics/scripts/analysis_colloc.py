"""RQ4 / F5: what does 'sovereign / souverän / souverain' modify? Bucketed collocates in OpenAlex titles (200 sampled/yr/language).
EN/DE: the noun after the adjective (sovereign AI, souveräne KI). FR: the noun before it (IA souveraine, dette souveraine).
Buckets: finance · state / legal · tech · other. Output: data/clean/colloc_sovereign.csv, data/clean/sense_samples/colloc_*.csv
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))  # allow `python -I` runs
import json
import re
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).parents[1]
B = {
    "finance": r"debts?|bonds?|wealth|funds?|risks?|credit|ratings?|defaults?|spreads?|yields?|cds|borrow\w*|lend\w*|loans?|investors?|"
               r"esg|assets?|currenc\w*|sukuk|monnaie|dette|dettes|fonds|obligations?|notation|risque|emprunts?|crédit|staatsfonds|anleihen?|schulden|bonität|rating",
    "state / legal": r"states?|immunit\w*|nations?|powers?|rights?|equality|people|peoples?|authorit\w*|territor\w*|citizens?|borders?|"
                     r"independence|rule|ruler|kings?|monarch\w*|government|parliament|will|default\w*|"
                     r"état|états|etat|etats|peuple|nation|nations|droit|pouvoir|pouvoirs|puissance|territoire|prince|roi|appréciation|conseil|justice|"
                     r"cour|cours|citoyens?|exception|juge|juges|nationale|assemblée|"
                     r"staat|staaten|staates|volk|gewalt|nation|herrscher|rechte?|staatlichkeit",
    "composure (DE: 'confident')": r"meistern|auftreten|auftritt|umgang|handeln|moderieren|führen|präsentieren|gewinnen|gewonnen|siege?|"
                     r"reagieren|managen|verhandeln|kommunizieren|leiten|steuern|bewältigen|souverän|gelassen|sicher|selbstbewusst|"
                     r"vortragen|überzeugen|agieren|bleiben|spielen|leben|altern|lernen|entscheiden|unterrichten|schreiben|lesen|sprechen",
    "tech": r"ai|a\.i\.|cloud|compute|computing|data|digital|tech|technolog\w*|llms?|models?|infrastructure|identity|identities|internet|"
            r"cyber\w*|software|platforms?|chips?|semiconductor\w*|stack|networks?|algorithms?|blockchain|architectures?|systems?|"
            r"hardware|web|open-source|artificial|gateway|ledger|engine|core|signal|deterministic|multi-domain|containment|"
            r"security|computation|machine|machines|robot\w*|agents?|agentic|automation|encryption|crypto\w*|protocol|"
            r"quantum|intelligenz|künstliche|réseau|réseaux|ia|intelligence|numérique|données|logiciel|plateformes?|infrastructures?|ki|daten|plattform\w*|infrastruktur|netz\w*",
}
RX = {k: re.compile(r"^(?:" + v + r")$", re.I) for k, v in B.items()}


DET_FR = {"le", "la", "les", "du", "des", "au", "aux", "un", "une", "son", "sa", "ses", "leur", "leurs", "notre", "ce", "cet", "nouveau", "petit", "grand"}
DET_EN = {"the", "a", "and", "of", "to", "in", "as", "is", "its", "their", "his", "her", ""}


def bucket(w, lang="en"):
    if not w:
        return "other"
    for k, rx in RX.items():
        if rx.match(w):
            if k.startswith("composure") and lang != "de":
                continue
            return k
    return "other"


def collocate(title, lang):
    t = re.sub(r"[“”\"'’«»():,;.!?]", " ", title)
    toks = t.split()
    out = []
    for i, w in enumerate(toks):
        lw = w.lower()
        if lang == "en" and lw == "sovereign":
            nxt = toks[i + 1].lower() if i + 1 < len(toks) else ""
            out.append("<fn>" if nxt in DET_EN else nxt)
            if i > 0 and toks[i - 1].lower() in ("self-sovereign", "self"):
                out[-1] = "identity"
        elif lang == "en" and lw == "self-sovereign":
            out.append("identity")
        elif lang == "de" and lw == "souverän":
            out.append("souverän")  # uninflected = adverb/predicate: 'souverän meistern', 'er bleibt souverän'
        elif lang == "de" and re.match(r"^souverän(e|en|er|es)$", lw):
            out.append(toks[i + 1].lower() if i + 1 < len(toks) else "")
        elif lang == "fr" and re.match(r"^souverain(e|s|es)?$", lw):
            prev = toks[i - 1].lower() if i > 0 else ""
            prev = prev.split("-")[-1]
            out.append("<det>" if prev in DET_FR else prev)
    return out


def main():
    rows, samples = [], []
    for name, lang in (("sovereign_title_en", "en"), ("souveraen_title_de", "de"), ("souverain_title_fr", "fr")):
        recs = json.loads((ROOT / f"data/raw/openalex_samples/{name}.json").read_text())
        seen = set()
        n_dup = 0
        for r in recs:
            key = (r["year"], re.sub(r"\W+", "", r["title"].lower())[:28])
            if key in seen:  # serial self-published records ('Scientist X LAW 0083 … Sovereign 100-Gate')
                n_dup += 1
                continue
            seen.add(key)
            for c in collocate(r["title"], lang):
                b = "state / legal" if c in ("<det>", "<fn>") else bucket(c, lang)
                rows.append(dict(lang=lang, year=r["year"], collocate=c, bucket=b, prefix=r["title"].lower()[:14]))
                samples.append(dict(lang=lang, year=r["year"], title=r["title"], collocate=c, bucket=b))
        print(name, "serial duplicates dropped:", n_dup)
    df = pd.DataFrame(rows)
    # serial self-published records ('Scientist X LAW 0083 … (Sovereign 100-Gate …)') share title prefix + collocate: keep one
    df = df.drop_duplicates(subset=["lang", "year", "collocate", "prefix"]).drop(columns="prefix")
    pd.DataFrame(samples).to_csv(ROOT / "data/clean/sense_samples/colloc_sovereign_titles.csv", index=False)
    g = df.groupby(["lang", "year", "bucket"]).size().rename("count").reset_index()
    g["n"] = g.groupby(["lang", "year"])["count"].transform("sum")
    g["share"] = g["count"] / g["n"]
    g.to_csv(ROOT / "data/clean/colloc_sovereign.csv", index=False)
    for lang in ("en", "de", "fr"):
        pv = g[g.lang == lang].pivot(index="year", columns="bucket", values="share").fillna(0)
        print(lang, "n/yr", g[g.lang == lang].groupby("year").n.first().to_dict())
        print((pv * 100).round(0).to_string())
        top = df[(df.lang == lang) & (df.bucket == "other") & (df.year >= 2022)].collocate.value_counts().head(25)
        print("top 'other' collocates 2022+:", dict(top))


if __name__ == "__main__":
    main()
