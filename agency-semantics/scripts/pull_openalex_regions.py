"""RQ3: who used the tech sense of 'sovereign' first — by author-institution country (OpenAlex, yearly, any language).
Output: data/clean/openalex_regions.csv (rate = per 10k works from that region-year)
"""
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
from common import MAILTO, get, write_tidy  # noqa: E402

BASE = "https://api.openalex.org/works"
EU = "AT|BE|BG|HR|CY|CZ|DK|EE|FI|FR|DE|GR|HU|IE|IT|LV|LT|LU|MT|NL|PL|PT|RO|SK|SI|ES|SE"
REGIONS = {"US": "US", "EU27": EU, "DE": "DE", "FR": "FR", "CH": "CH", "GB": "GB", "CN": "CN", "IN": "IN"}
FAM = {
    "sovereign_tech": ['"sovereign AI"', '"sovereign cloud"', '"sovereign compute"', '"digital sovereignty"', '"tech sovereignty"',
                       '"technological sovereignty"', '"data sovereignty"', '"digitale Souveränität"', '"Datensouveränität"',
                       '"souveraineté numérique"', '"cloud souverain"', '"IA souveraine"', '"souveräne KI"'],
    "sovereign AI": ['"sovereign AI"', '"IA souveraine"', '"souveräne KI"'],
    "data/digital sovereignty": ['"digital sovereignty"', '"data sovereignty"', '"digitale Souveränität"', '"Datensouveränität"', '"souveraineté numérique"'],
    "agent": ['"agentic"', '"AI agent"', '"AI agents"', '"agentique"', '"KI-Agent"', '"KI-Agenten"'],
    # Round 9: the four words of the Atlantic figure
    "sovereignty (any)": ['"sovereignty"', '"Souveränität"', '"souveraineté"', '"sovranità"'],
    "AI agents": ['"AI agent"', '"AI agents"', '"agentic AI"', '"LLM agent"', '"LLM agents"', '"KI-Agent"', '"KI-Agenten"',
                  '"agent IA"', '"agents IA"', '"IA agentique"', '"agente IA"', '"agenti IA"'],
    "agency (human sense)": ['"human agency"', '"sense of agency"', '"personal agency"', '"individual agency"', '"agentivité"',
                             '"pouvoir d\'agir"', '"Handlungsfähigkeit"', '"agentività"'],
    "agency (any)": ['"agency"'],
    "agentic (any)": ['"agentic"', '"agentique"', '"agentisch"', '"agentische"', '"agentico"', '"agentica"'],
}


def grouped(filt):
    d = get("openalex", BASE, {"filter": filt, "group_by": "publication_year", "mailto": MAILTO}, min_interval=0.12)
    return {int(x["key"]): x["count"] for x in d["group_by"] if x["key"].isdigit()}


def main():
    rows = []
    for reg, cc in REGIONS.items():
        # denominator: papers with an abstract (the phrase search reads titles and abstracts). All-records totals jump for the
        # US in 2019-2022 (records without abstracts), which would deflate US rates.
        tot = grouped(f"authorships.institutions.country_code:{cc},has_abstract:true")
        for fam, phr in FAM.items():
            c = grouped("title_and_abstract.search.exact:" + "|".join(phr) + f",authorships.institutions.country_code:{cc}")
            for y in range(2005, 2027):
                rows.append(dict(source="openalex", lang="any", country=reg, term=fam, period=y, count=c.get(y, 0), total=tot.get(y),
                                 rate=c.get(y, 0) / tot[y] * 1e4 if tot.get(y) else None))
        print(reg, flush=True)
    write_tidy(pd.DataFrame(rows), "openalex_regions.csv")


if __name__ == "__main__":
    main()
