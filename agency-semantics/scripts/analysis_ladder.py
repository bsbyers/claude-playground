"""F11 / RQ-within-language: share of ladder-rung mentions per year, per language and source.
Five rung groups (validated 5-step ordinal ramp). English bare 'agency' is excluded (mostly organisations);
'human agency' + 'empowerment' stand in for the capacity rung.
Output: data/clean/ladder_mix.csv
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))  # allow `python -I` runs
from pathlib import Path

import pandas as pd

C = Path(__file__).parents[1] / "data/clean"
GROUPS = ["capacity", "choice & maturity", "self-government", "co-decision & power", "sovereignty"]
MAP = {
    "en": {"capacity": ["human agency", "empowerment"], "choice & maturity": ["freedom of choice", "emancipation"],
           "self-government": ["self-determination", "autonomy"], "co-decision & power": ["co-determination", "decision-making power"],
           "sovereignty": ["sovereignty"]},
    "de": {"capacity": ["Handlungsfähigkeit", "Handlungsmacht"], "choice & maturity": ["Entscheidungsfreiheit", "Mündigkeit"],
           "self-government": ["Selbstbestimmung", "Autonomie"], "co-decision & power": ["Mitbestimmung", "Entscheidungsgewalt"],
           "sovereignty": ["Souveränität"]},
    "fr": {"capacity": ["agentivité", "capacité d'agir", "pouvoir d'agir"], "choice & maturity": ["liberté de choix", "libre arbitre", "émancipation"],
           "self-government": ["autodétermination", "autonomie"], "co-decision & power": ["cogestion", "autogestion", "pouvoir de décision"],
           "sovereignty": ["souveraineté"]},
}
SWISS = {  # transcript substring terms (pull_swiss.py) → groups
    "DE": {"capacity": ["Handlungsfähigkeit", "Handlungsmacht"], "choice & maturity": ["Entscheidungsfreiheit", "Mündigkeit"],
           "self-government": ["Selbstbestimmung", "Autonomie"], "co-decision & power": ["Mitbestimmung", "Entscheidungsgewalt", "Entscheidungsbefugnis"],
           "sovereignty": ["Souveränität"]},
    "FR": {"capacity": ["capacité d'agir", "pouvoir d'agir"], "choice & maturity": ["liberté de choix", "libre arbitre", "émancipation"],
           "self-government": ["autodétermination", "autonomie"], "co-decision & power": ["cogestion", "autogestion", "pouvoir de décision"],
           "sovereignty": ["souveraineté"]},
}


def openalex():
    d = pd.read_csv(C / "openalex_terms.csv")
    d = d[d.scope != "any"]
    rows = []
    for lang, groups in MAP.items():
        for g, terms in groups.items():
            x = d[(d.lang == lang) & d.term.isin(terms)].groupby("period")["count"].sum()
            for y, c in x.items():
                rows.append(dict(source="openalex", lang=lang, group=g, period=int(y), count=c))
    return pd.DataFrame(rows)


def swiss():
    import json
    raw = Path(__file__).parents[1] / "data/raw/swiss"
    rows = []
    for lang, groups in SWISS.items():
        for g, terms in groups.items():
            ids = {}
            for t in terms:
                p = raw / f"tr_{lang}_{t.replace(' ', '_').replace(chr(39), '')}.json"
                if not p.exists():
                    continue
                for x in json.loads(p.read_text()):
                    if x.get("LanguageOfText") == lang:
                        ids[x["ID"]] = int(str(x["MeetingDate"])[:4])
            for y, c in pd.Series(ids).value_counts().items():
                rows.append(dict(source="swiss_parliament", lang=lang.lower(), group=g, period=int(y), count=int(c)))
    return pd.DataFrame(rows)


def main():
    parts = [openalex()]
    try:
        parts.append(swiss())
    except Exception as e:  # Swiss pull may not have finished
        print("swiss skipped:", e)
    d = pd.concat(parts)
    d["share"] = d["count"] / d.groupby(["source", "lang", "period"])["count"].transform("sum")
    d.to_csv(C / "ladder_mix.csv", index=False)
    return d


if __name__ == "__main__":
    d = main()
    for (s, l), g in d.groupby(["source", "lang"]):
        pv = g.pivot(index="period", columns="group", values="share").reindex(columns=GROUPS).loc[2000:]
        print(s, l); print((pv.iloc[::5] * 100).round(0).to_string()); print((pv.loc[[2023, 2024, 2025, 2026]] * 100).round(1).to_string())
