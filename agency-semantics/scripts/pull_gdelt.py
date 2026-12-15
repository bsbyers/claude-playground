"""GDELT DOC 2.0 API: monthly news volume per phrase × slice (language / source country), 2017 → Dec 2026.

mode=timelinevolraw returns raw article counts per step plus 'norm' (all articles GDELT monitored
in that step, all languages). We aggregate to months. Because 'norm' is not per-language, compare
shapes and within-language shares, not cross-language levels (SPEC §3b).
Source countries use FIPS codes: US, GM (Germany), FR (France), SZ (Switzerland).
The API allows ~1 request / 5 s per IP; the egress IP is shared, so we space requests widely
and back off on HTTP 429.
Output: data/clean/gdelt_terms.csv
"""
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
from common import get, write_tidy  # noqa: E402

BASE = "https://api.gdeltproject.org/api/v2/doc/doc"
SLICES = {
    "EN": ("en", "", "sourcelang:english"), "EN-US": ("en", "US", "sourcelang:english sourcecountry:US"),
    "DE": ("de", "", "sourcelang:german"), "DE-DE": ("de", "GM", "sourcelang:german sourcecountry:GM"),
    "FR": ("fr", "", "sourcelang:french"), "FR-FR": ("fr", "FR", "sourcelang:french sourcecountry:FR"),
    "CH-DE": ("de", "CH", "sourcelang:german sourcecountry:SZ"), "CH-FR": ("fr", "CH", "sourcelang:french sourcecountry:SZ"),
}
OR = lambda *xs: "(" + " OR ".join(f'"{x}"' for x in xs) + ")"  # noqa: E731
FAM = {  # family queries per language (F4, F6)
    "en": {"agent": OR("agentic", "AI agent", "AI agents"),
           "sovereign_tech": OR("sovereign AI", "sovereign cloud", "sovereign compute", "digital sovereignty", "tech sovereignty", "technological sovereignty", "data sovereignty"),
           "trait": OR("high agency", "high-agency")},
    "de": {"agent": OR("KI-Agent", "KI-Agenten", "agentische", "agentischen", "AI Agents", "agentic"),
           "sovereign_tech": OR("digitale Souveränität", "digitalen Souveränität", "souveräne KI", "souveränen KI", "souveräne Cloud", "technologische Souveränität", "Datensouveränität"),
           "trait": OR("high agency", "High Agency")},
    "fr": {"agent": OR("agents IA", "agent IA", "IA agentique", "agentique", "agents d'IA", "agentic"),
           "sovereign_tech": OR("souveraineté numérique", "IA souveraine", "cloud souverain", "souveraineté technologique", "souveraineté des données"),
           "trait": OR("high agency")},
}
COLLOC = {  # F5: what does sovereign modify?  bucket in analysis
    "en": ["sovereign debt", "sovereign bond", "sovereign bonds", "sovereign wealth fund", "sovereign rating", "sovereign immunity",
           "sovereign state", "sovereign nation", "sovereign territory", "sovereign AI", "sovereign cloud", "sovereign compute",
           "sovereign data", "sovereign tech", "sovereign technology", "sovereign digital", "sovereign citizen", "sovereign citizens"],
    "de": ["souveräne KI", "souveränen KI", "souveräne Cloud", "souveränen Cloud", "souveräner Staat", "souveränen Staat",
           "souveräne Staaten", "souveränen Staaten", "souveräne Infrastruktur", "souveränen Infrastruktur", "souveräne Daten",
           "souverän gewonnen", "souveränen Sieg", "souveräner Sieg", "Staatsfonds", "Staatsanleihen"],
    "fr": ["dette souveraine", "dettes souveraines", "fonds souverain", "fonds souverains", "État souverain", "États souverains",
           "peuple souverain", "IA souveraine", "cloud souverain", "intelligence artificielle souveraine", "infrastructure souveraine",
           "solution souveraine", "solutions souveraines", "numérique souverain", "données souveraines", "notation souveraine"],
}
LADDER = {  # F11 rungs
    "en": {"capacity": OR("human agency", "agency over"), "choice": OR("freedom of choice"), "self-government": OR("self-determination", "autonomy"),
           "co-decision": OR("co-determination", "codetermination"), "power to decide": OR("decision-making power", "decision-making authority"),
           "sovereignty": OR("sovereignty")},
    "de": {"capacity": OR("Handlungsfähigkeit", "Handlungsmacht"), "choice": OR("Entscheidungsfreiheit"), "maturity": OR("Mündigkeit", "mündige", "mündigen"),
           "self-government": OR("Selbstbestimmung", "Autonomie"), "co-decision": OR("Mitbestimmung"),
           "power to decide": OR("Entscheidungsgewalt", "Entscheidungsbefugnis"), "sovereignty": OR("Souveränität")},
    "fr": {"capacity": OR("pouvoir d'agir", "capacité d'agir", "agentivité"), "choice": OR("libre arbitre", "liberté de choix"),
           "maturity": OR("émancipation"), "self-government": OR("autodétermination", "autonomie"), "co-decision": OR("cogestion", "autogestion"),
           "power to decide": OR("pouvoir de décision", "pouvoir décisionnel"), "sovereignty": OR("souveraineté")},
}


def pull(q, slice_q):
    def ok(t):
        return t.lstrip().startswith("{")
    d = get("gdelt", BASE, {"query": f"{q} {slice_q}", "mode": "timelinevolraw", "format": "json",
                            "STARTDATETIME": "20170101000000", "ENDDATETIME": "20261214235959"},
            min_interval=20, retries=12, backoff=45, timeout=180, ok_check=ok)
    tl = d.get("timeline") or []
    out = {}
    for pt in (tl[0]["data"] if tl else []):
        m = pt["date"][:6]
        c, n = out.get(m, (0, 0))
        out[m] = (c + pt["value"], n + pt.get("norm", 0))
    return out


def jobs():
    for s, (lang, ctry, sq) in SLICES.items():
        for fam, q in FAM[lang].items():
            yield s, lang, ctry, sq, "family", fam, q
    for s in ("EN", "EN-US", "DE", "FR", "CH-DE", "CH-FR"):
        lang, ctry, sq = SLICES[s]
        for rung, q in LADDER[lang].items():
            yield s, lang, ctry, sq, "rung", rung, q
    for s in ("EN", "EN-US", "DE", "FR", "CH-DE", "CH-FR"):
        lang, ctry, sq = SLICES[s]
        for phrase in COLLOC[lang]:
            yield s, lang, ctry, sq, "colloc", phrase, f'"{phrase}"'


def main():
    rows = []
    out = Path(__file__).parents[1] / "data/clean/gdelt_terms.csv"
    for s, lang, ctry, sq, kind, term, q in jobs():
        try:
            ser = pull(q, sq)
        except RuntimeError as e:
            print("FAIL", s, term, str(e)[-120:], flush=True)
            continue
        for m, (c, n) in ser.items():
            rows.append(dict(source="gdelt", lang=lang, country=ctry, term=term, period=f"{m[:4]}-{m[4:]}", count=c,
                             total=n, rate=c / n * 1e6 if n else None, slice=s, kind=kind, query=q))
        print("ok", s, kind, term, len(ser), flush=True)
        write_tidy(pd.DataFrame(rows), out.name)  # write progressively


if __name__ == "__main__":
    main()
