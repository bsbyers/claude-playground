"""F1: contextual embeddings of the ladder words in three languages.
Each term = mean of its sentence embeddings (paraphrase-multilingual-mpnet-base-v2, normalised). We then
(1) project to 2D (PCA, fixed seed), (2) test whether an axis recovers the hand-built ladder (Spearman vs rung),
(3) measure cross-language similarity of translation equivalents and compare it with Europarl translation entropy.
Output: data/clean/f1_term_vectors.npz, f1_coords.csv, f1_xling.csv
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))  # allow `python -I` runs
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import spearmanr
from sklearn.decomposition import PCA

ROOT = Path(__file__).parents[1]
MODEL = "sentence-transformers/paraphrase-multilingual-mpnet-base-v2"


def main():
    ctx = pd.read_csv(ROOT / "data/clean/f1_contexts.csv")
    cache = ROOT / "data/clean/f1_sentence_emb.npy"
    if cache.exists():
        E = np.load(cache)
    else:
        from sentence_transformers import SentenceTransformer
        m = SentenceTransformer(MODEL, device="cpu")
        E = m.encode(ctx.sentence.tolist(), batch_size=32, normalize_embeddings=True, show_progress_bar=False)
        np.save(cache, E)
    ctx["i"] = range(len(ctx))
    terms = ctx.groupby(["concept", "lang", "term"], sort=False).agg(rung=("rung", "first"), idx=("i", list),
                                                                      origin=("origin", lambda s: s.mode()[0])).reset_index()
    V = np.stack([E[ix].mean(0) for ix in terms.idx])
    V = V / np.linalg.norm(V, axis=1, keepdims=True)
    # genre check: share of each term's sentences from Europarl
    terms["europarl_share"] = [float((ctx.origin.iloc[ix] == "europarl").mean()) for ix in terms.idx]
    xy = PCA(n_components=2, random_state=0).fit_transform(V)
    terms["x"], terms["y"] = xy[:, 0], xy[:, 1]
    # does any direction recover the ladder? best linear axis via correlation of PCs with rung (ladder terms only)
    lad = terms.rung.notna()
    pcs = PCA(n_components=10, random_state=0).fit_transform(V)
    rho = [spearmanr(pcs[lad, k], terms.rung[lad])[0] for k in range(10)]
    # within-language ladder recovery: project ladder terms on (sovereignty − capacity) axis per language
    rows = []
    for lang in ("en", "de", "fr"):
        sub = terms[lad & (terms.lang == lang)]
        a = V[sub.index[sub.concept == "capacity"][0]]
        b = V[sub.index[sub.concept == "sovereignty"][0]]
        proj = V[sub.index] @ (b - a)
        r, p = spearmanr(proj, sub.rung)
        rows.append(dict(lang=lang, spearman_rung_vs_capacity_to_sovereignty_axis=round(r, 2), p=round(p, 3), n_terms=len(sub)))
    ladder_fit = pd.DataFrame(rows)
    # cross-language similarity of equivalents
    xl = []
    for c, g in terms.groupby("concept"):
        for i in g.index:
            for j in g.index:
                if i < j and terms.lang[i] != terms.lang[j]:
                    xl.append(dict(concept=c, a=terms.term[i], b=terms.term[j], la=terms.lang[i], lb=terms.lang[j],
                                   cos=float(V[i] @ V[j]), same_origin=terms.origin[i] == terms.origin[j]))
    xl = pd.DataFrame(xl)
    # nearest neighbour per term
    S = V @ V.T
    np.fill_diagonal(S, -1)
    terms["nearest"] = [terms.term[int(np.argmax(S[i]))] + f" ({terms.lang[int(np.argmax(S[i]))]})" for i in range(len(terms))]
    terms.drop(columns="idx").to_csv(ROOT / "data/clean/f1_coords.csv", index=False)
    xl.to_csv(ROOT / "data/clean/f1_xling.csv", index=False)
    ladder_fit.to_csv(ROOT / "data/clean/f1_ladder_fit.csv", index=False)
    np.savez(ROOT / "data/clean/f1_term_vectors.npz", V=V, terms=terms.term.values, langs=terms.lang.values)
    print("PC~rung spearman:", [round(x, 2) for x in rho])
    print(ladder_fit.to_string())
    print(xl.sort_values("cos").to_string())
    print(terms[["lang", "term", "nearest", "europarl_share"]].to_string())


if __name__ == "__main__":
    main()
