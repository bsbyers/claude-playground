"""Le Monde (1944–2022) via the Gallicagram API (shiny.ens-paris-saclay.fr/guni/query), yearly counts.
French press series for the 'souverain(e) + X' collocations (F5, RQ3/RQ4) and ladder words, pre-AI backdrop.
Output: data/clean/lemonde_terms.csv  (rate = per million 1-grams in that year's Le Monde corpus)
"""
import io
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
from common import get, write_tidy  # noqa: E402

TERMS = {  # term: bucket
    "dette souveraine": "finance", "dettes souveraines": "finance", "fonds souverain": "finance", "fonds souverains": "finance",
    "notation souveraine": "finance", "risque souverain": "finance",
    "état souverain": "state/legal", "états souverains": "state/legal", "peuple souverain": "state/legal", "nation souveraine": "state/legal",
    "cloud souverain": "tech", "ia souveraine": "tech", "numérique souverain": "tech", "souveraineté numérique": "tech",
    "souveraineté technologique": "tech", "souveraineté des données": "tech", "système d'exploitation souverain": "tech",
    "souveraineté": "ladder", "autodétermination": "ladder", "autonomie": "ladder", "libre arbitre": "ladder", "émancipation": "ladder",
    "agentivité": "ladder", "autogestion": "ladder", "cogestion": "ladder", "développement durable": "sustainability",
    "greenwashing": "sustainability", "agentique": "agent", "intelligence artificielle": "ai",
}


def main():
    rows = []
    for t, bucket in TERMS.items():
        txt = get("lemonde", "https://shiny.ens-paris-saclay.fr/guni/query",
                  {"mot": t, "corpus": "lemonde", "from": 1945, "to": 2026, "resolution": "annee"}, as_json=False, min_interval=1.0,
                  ok_check=lambda s: s.startswith("n,"))
        d = pd.read_csv(io.StringIO(txt))
        for _, r in d.iterrows():
            rows.append(dict(source="lemonde", lang="fr", country="FR", term=t, period=int(r.annee), count=int(r.n),
                             total=int(r.total), rate=r.n / r.total * 1e6 if r.total else None, bucket=bucket))
        print(t, int(d.n.sum()), flush=True)
    write_tidy(pd.DataFrame(rows), "lemonde_terms.csv")


if __name__ == "__main__":
    main()
