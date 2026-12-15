"""OpenAlex: all senses of sovereign*/agency* (not only AI), EN/DE/FR, per year 2010-2026.

Output: data/clean/broad_senses.csv  (lang, word, domain, compound, year, count, total, rate_per_10k)
Plain root-word rows (domain="root") give the denominator of each word family.
"""
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
from common import MAILTO, CLEAN, get  # noqa: E402

BASE = "https://api.openalex.org/works"


def adj(stem_a, noun):
    """German adjective phrase in -e/-en/-er forms, e.g. digitale/digitalen/digitaler Souveränität."""
    return [f"{stem_a}{s} {noun}" for s in ("e", "en", "er")]


S, A = "sovereignty", "agency"
# (lang, word, domain, compound label, [variants])
C = []
def add(lang, word, domain, items):
    for it in items:
        if isinstance(it, str):
            C.append((lang, word, domain, it, [it]))
        else:
            C.append((lang, word, domain, it[0], it[1]))

# ---- roots
add("en", S, "root", [("sovereignty|sovereign", ["sovereignty", "sovereign"])])
add("de", S, "root", [("Souveränität|souverän", ["Souveränität", "souverän"])])
add("fr", S, "root", [("souveraineté|souverain", ["souveraineté", "souverain"])])
add("en", A, "root", ["agency", "agentic"])
# ---- EN sovereignty
add("en", S, "food", ["food sovereignty", "seed sovereignty"])
add("en", S, "energy", ["energy sovereignty"])
add("en", S, "health", ["health sovereignty", "vaccine sovereignty"])
add("en", S, "indigenous", ["Indigenous sovereignty", "tribal sovereignty", "Indigenous data sovereignty"])
add("en", S, "body", ["bodily sovereignty", "body sovereignty"])
add("en", S, "data_digital", ["data sovereignty", "digital sovereignty"])
add("en", S, "tech_ai", ["technological sovereignty", "tech sovereignty", "sovereign AI", "AI sovereignty", "sovereign cloud"])
add("en", S, "finance", ["sovereign debt", "sovereign bond", "sovereign bonds", "sovereign wealth fund", "sovereign risk",
                          "sovereign default", "monetary sovereignty", "fiscal sovereignty"])
add("en", S, "state_legal", ["national sovereignty", "state sovereignty", "popular sovereignty", "parliamentary sovereignty",
                              "sovereign immunity", "territorial sovereignty"])
add("en", S, "europe", ["European sovereignty", "strategic autonomy", "open strategic autonomy"])
add("en", S, "fringe", ["sovereign citizen", "sovereign citizens"])
add("en", S, "crypto_individual", ["self-sovereign", "sovereign individual"])
# ---- DE sovereignty
add("de", S, "food", ["Ernährungssouveränität"])
add("de", S, "energy", ["Energiesouveränität", ("energetische Souveränität", adj("energetisch", "Souveränität"))])
add("de", S, "health", ["Gesundheitssouveränität"])
add("de", S, "data_digital", ["Datensouveränität", ("digitale Souveränität", adj("digital", "Souveränität"))])
add("de", S, "tech_ai", [("technologische Souveränität", adj("technologisch", "Souveränität")), "Technologiesouveränität",
                          ("souveräne KI", ["souveräne KI", "souveräner KI", "souveränen KI"]), "KI-Souveränität",
                          ("souveräne Cloud", ["souveräne Cloud", "souveräner Cloud", "souveränen Cloud"])])
add("de", S, "state_legal", [("nationale Souveränität", adj("national", "Souveränität")),
                              ("staatliche Souveränität", adj("staatlich", "Souveränität")), "Staatssouveränität", "Volkssouveränität"])
add("de", S, "europe", [("europäische Souveränität", adj("europäisch", "Souveränität")),
                         ("strategische Autonomie", adj("strategisch", "Autonomie"))])
add("de", S, "finance", [("Staatsanleihen [baseline: not sovereignty]", ["Staatsanleihen"]),
                          ("Staatsschulden [baseline: not sovereignty]", ["Staatsschulden"])])
# ---- FR sovereignty
add("fr", S, "food", ["souveraineté alimentaire"])
add("fr", S, "energy", ["souveraineté énergétique"])
add("fr", S, "health", ["souveraineté sanitaire"])
add("fr", S, "data_digital", ["souveraineté numérique", "souveraineté des données"])
add("fr", S, "tech_ai", ["souveraineté technologique", ("IA souveraine", ["IA souveraine", "IA souveraines"]),
                          ("cloud souverain", ["cloud souverain", "clouds souverains"])])
add("fr", S, "industrial", ["souveraineté industrielle"])
add("fr", S, "state_legal", ["souveraineté nationale", "souveraineté populaire", "souveraineté de l'État"])
add("fr", S, "europe", ["souveraineté européenne", ("autonomie stratégique", ["autonomie stratégique"])])
add("fr", S, "finance", ["souveraineté monétaire", "dette souveraine", ("fonds souverain", ["fonds souverain", "fonds souverains"])])
# ---- EN agency
add("en", A, "human", ["human agency", "sense of agency", "moral agency", "collective agency", "political agency", "women's agency",
                        "children's agency", "youth agency", "student agency", "patient agency", "agency and empowerment"])
add("en", A, "body", ["bodily autonomy"])
add("en", A, "psych_trait", ["agentic traits", "agency and communion", "agentic and communal"])
add("en", A, "machine", ["agentic AI", "AI agent", "AI agents", "autonomous agents", "LLM agents"])
add("en", A, "plain", ["agentic"])
# ---- DE agency
add("de", A, "human", ["Handlungsfähigkeit", "Selbstwirksamkeit", "Selbstbestimmung", "Handlungsmacht"])
add("de", A, "machine", ["KI-Agent", "KI-Agenten", ("agentische KI", ["agentische KI", "agentischer KI", "agentischen KI"])])
# ---- FR agency
add("fr", A, "human", ["pouvoir d'agir", "capacité d'agir", "agentivité", "autodétermination"])
add("fr", A, "machine", ["agent IA", "agents IA", "IA agentique", "agents conversationnels"])


def grouped(filt):
    d = get("openalex", BASE, {"filter": filt, "group_by": "publication_year", "mailto": MAILTO}, min_interval=0.12)
    return {int(x["key"]): x["count"] for x in d["group_by"] if x["key"].isdigit()}


def main():
    rows = []
    for lang, word, domain, label, variants in C:
        filt = "title_and_abstract.search.exact:" + "|".join('"%s"' % v for v in variants) + f",language:{lang}"
        res = grouped(filt)
        for y in range(2010, 2027):
            rows.append(dict(lang=lang, word=word, domain=domain, compound=label, year=y, count=res.get(y, 0)))
        print(lang, word, domain, label, flush=True)
    df = pd.DataFrame(rows)
    tot = pd.read_csv(CLEAN / "openalex_totals.csv").rename(columns={"period": "year"})
    df = df.merge(tot, on=["lang", "year"], how="left")
    df["rate_per_10k"] = df["count"] / df["total"] * 1e4
    df.to_csv(CLEAN / "broad_senses.csv", index=False)
    print(len(df), "rows")


if __name__ == "__main__":
    main()
