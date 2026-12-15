"""F1 fallback / sanity check (SPEC §6.7): an analyst's hand placement of each term on two interpretable axes,
compared with the embedding geometry.
  scale: 1 = the individual … 5 = the state
  mode : 1 = freedom-from (a protected space, choice) … 5 = power-to (capacity, authority to act)
Rationale per term in the table. Output: data/clean/f1_hand_placement.csv, f1_hand_vs_embed.csv
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))  # allow `python -I` runs

import numpy as np
import pandas as pd
from scipy.stats import spearmanr

C = Path(__file__).parents[1] / "data/clean"
H = [  # term, scale, mode, rationale
    ("agency (human)", 1, 5, "a person's capacity to act"), ("Handlungsfähigkeit", 2, 5, "capacity to act; in EU usage often the Union's"),
    ("pouvoir d'agir", 1, 5, "power to act; Québec rendering of empowerment"), ("agentivité", 1, 5, "academic calque of agency"),
    ("empowerment", 1.5, 4, "giving people power; development jargon"), ("Ermächtigung", 4, 4, "legal authorisation by an authority"),
    ("autonomisation", 1.5, 4, "French administrative rendering of empowerment"), ("freedom of choice", 1, 2, "a protected choice set"),
    ("Entscheidungsfreiheit", 1, 2, "freedom to decide (consumer, patient)"), ("libre arbitre", 1, 1.5, "metaphysical free will"),
    ("Mündigkeit", 1, 3, "the competence to judge for oneself (Kant)"), ("emancipation", 2, 2, "release from a dependency"),
    ("émancipation", 2, 2, "release from a dependency"), ("self-determination", 4, 3, "mostly of peoples"),
    ("Selbstbestimmung", 2.5, 3, "personal, data and national senses"), ("autodétermination", 4.5, 3, "of peoples"),
    ("autonomy", 3, 2.5, "self-rule, of persons or regions"), ("Autonomie", 3, 2.5, "self-rule"), ("autonomie", 3, 2.5, "self-rule"),
    ("co-determination", 3, 4, "workers' share in decisions"), ("Mitbestimmung", 3, 4, "co-determination; also EU codecision"),
    ("cogestion", 3, 4, "co-management"), ("decision-making power", 4, 5, "formal power to decide"),
    ("Entscheidungsgewalt", 4, 5, "authority to decide; top-down"), ("pouvoir de décision", 4, 5, "power to decide"),
    ("sovereignty", 5, 4, "final authority of a state"), ("Souveränität", 5, 4, "final authority; also 'poise' as adjective"),
    ("souveraineté", 5, 4, "final authority"), ("Eigenverantwortung", 1, 3, "taking responsibility for oneself"),
    ("ownership", 2, 3, "taking responsibility (development aid)"), ("agentic AI", 1, 5, "a tool that acts for a person"),
    ("KI-Agent", 1, 5, "a tool that acts for a person"), ("IA agentique", 1, 5, "a tool that acts for a person"),
    ("digital sovereignty", 4.5, 3.5, "a state's or firm's control of its stack"), ("digitale Souveränität", 4.5, 3.5, "same, often = Handlungsfähigkeit"),
    ("souveraineté numérique", 4.5, 3.5, "same"),
]


def main():
    h = pd.DataFrame(H, columns=["term", "scale", "mode", "rationale"])
    e = pd.read_csv(C / "f1_coords.csv")
    z = np.load(C / "f1_term_vectors.npz", allow_pickle=True)
    V, terms = z["V"], list(z["terms"])
    m = e.merge(h, on="term")
    rows = []
    for ax in ("x", "y"):
        for hv in ("scale", "mode"):
            r, p = spearmanr(m[ax], m[hv])
            rows.append(dict(embedding_axis="PC1" if ax == "x" else "PC2", hand_axis=hv, spearman=round(r, 2), p=round(p, 3), n=len(m)))
    # best linear fit of each hand axis from the full embedding (leave-one-out ridge)
    from sklearn.linear_model import RidgeCV
    from sklearn.model_selection import cross_val_predict
    X = np.stack([V[terms.index(t)] for t in m.term])
    for hv in ("scale", "mode"):
        pred = cross_val_predict(RidgeCV(alphas=np.logspace(-2, 3, 20)), X, m[hv].values, cv=len(m))
        r, p = spearmanr(pred, m[hv])
        rows.append(dict(embedding_axis="ridge LOO (768-d)", hand_axis=hv, spearman=round(r, 2), p=round(p, 3), n=len(m)))
    out = pd.DataFrame(rows)
    h.to_csv(C / "f1_hand_placement.csv", index=False)
    out.to_csv(C / "f1_hand_vs_embed.csv", index=False)
    print(out.to_string())


if __name__ == "__main__":
    main()
