"""OpenAlex tests for the draft hypotheses (16 Dec). Counts per publication year, cached via common.get.

T1 (H1, 'agency' drifts toward machines): human-agency phrases vs machine-agency phrases, English papers.
T2 (H2, the agent framing diminishes human agency): among AI-agent papers, share that also mention human agency,
    loss of agency, human oversight / in the loop, an explicit principal ('on behalf of'), or sovereignty.
T3 (H3, Europe says sovereignty, whatever the language): sovereign-tech vs agent vocabulary by author country.
T4 (H4, lag = translation, not general cultural lag): native vs English loan terms in DE/FR/IT papers for a control
    concept with easy translations (generative AI) and for agentic AI.
T5 (H5, Lucas: no working concept of agency in French/Italian): agency-concept phrases per 10k papers by language.
Output: data/clean/hypothesis_counts.csv (test, group, measure, year, count)
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))  # allow `python -I` runs

import pandas as pd

from common import CLEAN, MAILTO, get

BASE = "https://api.openalex.org/works"
YEARS = range(2016, 2027)


def ex(*phrases):
    return "title_and_abstract.search.exact:" + "|".join(f'"{p}"' for p in phrases)


def by_year(filt):
    d = get("openalex", BASE, {"filter": filt, "group_by": "publication_year", "mailto": MAILTO}, min_interval=0.12)
    return {int(x["key"]): x["count"] for x in d["group_by"] if x["key"].isdigit() and int(x["key"]) in YEARS}


HUMAN = ex("human agency", "sense of agency", "personal agency", "individual agency")
MACHINE = ex("machine agency", "AI agency", "artificial agency", "algorithmic agency", "agency of AI", "agency of machines",
             "technological agency", "agency of algorithms")
AGENT = ex("AI agent", "AI agents", "agentic AI", "LLM agents", "LLM-based agents", "autonomous agents")
SOVTECH = ex("digital sovereignty", "data sovereignty", "technological sovereignty", "sovereign AI", "AI sovereignty", "sovereign cloud")
T2 = {"human agency": HUMAN, "loss of agency": ex("loss of agency", "erosion of agency", "agency loss", "undermine human agency",
                                                  "diminish human agency", "erode human agency"),
      "human oversight / in the loop": ex("human oversight", "human-in-the-loop", "human in the loop", "meaningful human control"),
      "explicit principal": ex("on behalf of", "act on behalf", "acting on behalf"),
      "sovereignty": ex("sovereignty", "sovereign")}
COUNTRIES = ["US", "GB", "DE", "FR", "IT", "CH", "NL", "CN"]
T4 = {("de", "generative AI", "native"): ex("generative KI", "generativer KI", "generativen KI", "generative künstliche Intelligenz"),
      ("de", "generative AI", "loan"): ex("generative AI"),
      ("fr", "generative AI", "native"): ex("IA générative", "intelligence artificielle générative"),
      ("fr", "generative AI", "loan"): ex("generative AI"),
      ("it", "generative AI", "native"): ex("IA generativa", "intelligenza artificiale generativa"),
      ("it", "generative AI", "loan"): ex("generative AI"),
      ("de", "agentic AI", "native"): ex("agentische KI", "agentischen KI", "agentischer KI", "KI-Agent", "KI-Agenten"),
      ("de", "agentic AI", "loan"): ex("agentic AI", "AI agent", "AI agents"),
      ("fr", "agentic AI", "native"): ex("IA agentique", "agent IA", "agents IA", "agents d'IA"),
      ("fr", "agentic AI", "loan"): ex("agentic AI", "AI agent", "AI agents"),
      ("it", "agentic AI", "native"): ex("IA agentica", "agente IA", "agenti IA", "agenti di IA"),
      ("it", "agentic AI", "loan"): ex("agentic AI", "AI agent", "AI agents")}
T5 = {"en": ex("human agency", "sense of agency", "personal agency", "individual agency", "agency of"),
      "fr": ex("agentivité", "pouvoir d'agir", "capacité d'agir"),
      "de": ex("Handlungsfähigkeit", "Handlungsmacht", "Selbstwirksamkeit"),
      "it": ex("agentività", "capacità di agire", "capacità d'azione")}


def main():
    rows = []
    add = lambda test, group, measure, d: rows.extend(dict(test=test, group=group, measure=measure, year=y, count=c) for y, c in d.items())
    add("T1", "en", "human agency", by_year(HUMAN + ",language:en"))
    add("T1", "en", "machine agency", by_year(MACHINE + ",language:en"))
    add("T2", "agent papers", "all", by_year(AGENT))
    for k, f in T2.items():
        add("T2", "agent papers", k, by_year(AGENT + "," + f))
    add("T2", "all papers", "human agency", by_year(HUMAN))
    for cc in COUNTRIES:
        add("T3", cc, "sovereign-tech", by_year(SOVTECH + f",authorships.institutions.country_code:{cc}"))
        add("T3", cc, "agent", by_year(AGENT + f",authorships.institutions.country_code:{cc}"))
        add("T3", cc, "all papers", by_year(f"authorships.institutions.country_code:{cc}"))
    for (lang, concept, kind), f in T4.items():
        add("T4", f"{lang}|{concept}", kind, by_year(f + f",language:{lang}"))
    for lang, f in T5.items():
        add("T5", lang, "agency concept", by_year(f + f",language:{lang}"))
        add("T5", lang, "all papers", by_year(f"language:{lang}"))
    df = pd.DataFrame(rows)
    df.to_csv(CLEAN / "hypothesis_counts.csv", index=False)
    print(len(df), "rows")


if __name__ == "__main__":
    main()
