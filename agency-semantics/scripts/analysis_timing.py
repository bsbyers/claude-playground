"""Timing (SPEC §6.5): lead–lag on differenced monthly series + changepoints.
Cross-correlation of first differences of log(1+x), lags −12..+12 months; significance by circular-block permutation
(1,000 shifts of one series, block-preserving); 95% CI of the peak lag by moving-block bootstrap.
Changepoints: ruptures PELT (rbf cost) on log(1+x).
Output: data/clean/timing_leadlag.csv, data/clean/timing_changepoints.csv
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))  # allow `python -I` runs
from pathlib import Path

import numpy as np
import pandas as pd
import ruptures as rpt

C = Path(__file__).parents[1] / "data/clean"
RNG = np.random.default_rng(42)


def monthly_hn():
    d = pd.read_csv(C / "hn_terms.csv")
    d = d[d.source == "hn_comment"]
    fam = {"HN agent family": ["agentic", "AI agent(s)"], "HN sovereign-tech family": ["sovereign AI", "sovereign cloud", "digital sovereignty", "tech sovereignty", "data sovereignty"],
           "HN high agency": ["high agency"]}
    out = {}
    for k, ts in fam.items():
        x = d[d.term.isin(ts)].groupby("period")["count"].sum()
        tot = d[d.term == ts[0]].set_index("period").total
        out[k] = (x / tot * 1e5).rename(k)
    s = pd.DataFrame(out)
    s.index = pd.PeriodIndex(s.index, freq="M")
    return s[s.index < pd.Period("2026-12", "M")]  # drop partial month


def monthly_wiki():
    p = C / "wiki_pageviews.csv"
    if not p.exists():
        return pd.DataFrame()
    d = pd.read_csv(p)
    d["m"] = pd.to_datetime(d.period.astype(str), format="%Y%m%d").dt.to_period("M")
    want = {("en", "Digital sovereignty"): "Wiki EN Digital sovereignty", ("de", "Digitale Souveränität"): "Wiki DE Digitale Souveränität",
            ("fr", "Souveraineté numérique"): "Wiki FR Souveraineté numérique", ("en", "Intelligent agent"): "Wiki EN Intelligent agent",
            ("de", "KI-Agent"): "Wiki DE KI-Agent", ("en", "Sovereign AI"): "Wiki EN Sovereign AI"}
    out = {}
    for (l, t), name in want.items():
        x = d[(d.lang == l) & (d.term == t)]
        if len(x):
            g = x.groupby("m")["count"].sum()
            days = x.groupby("m").period.nunique()
            out[name] = g / days
    s = pd.DataFrame(out)
    return s[s.index < pd.Period("2026-12", "M")]


def xcorr(a, b, maxlag=12):
    """corr(a_t, b_{t+k}); positive k with high r = a leads b by k months."""
    res = {}
    for k in range(-maxlag, maxlag + 1):
        if k >= 0:
            x, y = a[: len(a) - k], b[k:]
        else:
            x, y = a[-k:], b[: len(b) + k]
        res[k] = np.corrcoef(x, y)[0, 1] if len(x) > 8 else np.nan
    return pd.Series(res)


def leadlag(s, a, b, start=None, block=6, nperm=1000):
    x = s[[a, b]].dropna()
    if start:
        x = x[x.index >= pd.Period(start, "M")]
    la, lb = np.diff(np.log1p(x[a].values)), np.diff(np.log1p(x[b].values))
    cc = xcorr(la, lb)
    kbest = int(cc.abs().idxmax())
    rbest = cc[kbest]
    # permutation: circularly shift b by random offsets ≥ block (destroys alignment, keeps autocorrelation)
    null = []
    n = len(lb)
    for _ in range(nperm):
        sh = RNG.integers(block, n - block)
        null.append(xcorr(la, np.roll(lb, sh)).abs().max())
    p = (np.sum(np.array(null) >= abs(rbest)) + 1) / (nperm + 1)
    # moving-block bootstrap for the peak lag
    lags = []
    idx = np.arange(n)
    for _ in range(500):
        starts = RNG.integers(0, n - block, size=n // block + 1)
        bi = np.concatenate([idx[s_: s_ + block] for s_ in starts])[:n]
        c = xcorr(la[bi], lb[bi])
        lags.append(int(c.abs().idxmax()))
    lo, hi = np.percentile(lags, [2.5, 97.5])
    return dict(a=a, b=b, start=str(x.index[0]), end=str(x.index[-1]), n_months=len(x), peak_lag_months=kbest, r=round(rbest, 3),
                r_lag0=round(cc[0], 3), perm_p=round(p, 3), lag_ci95=f"[{int(lo)}, {int(hi)}]",
                reading=(f"{a} leads {b} by {kbest} mo" if kbest > 0 else f"{b} leads {a} by {-kbest} mo" if kbest < 0 else "contemporaneous")), cc


def changepoints(s):
    rows = []
    for c in s.columns:
        x = s[c].dropna()
        x = x[x.index >= pd.Period("2016-01", "M")]
        if len(x) < 24:
            continue
        y = np.log1p(x.values).reshape(-1, 1)
        bk = rpt.Pelt(model="rbf", min_size=6).fit(y).predict(pen=8)
        for b in bk[:-1]:
            rows.append(dict(series=c, changepoint=str(x.index[b]), level_before=round(float(np.expm1(y[max(0, b - 6):b].mean())), 3),
                             level_after=round(float(np.expm1(y[b:b + 6].mean())), 3)))
    return pd.DataFrame(rows)


def main():
    hn = monthly_hn()
    wk = monthly_wiki()
    s = hn.join(wk, how="outer") if len(wk) else hn
    pairs = [("HN agent family", "HN sovereign-tech family", "2018-01"), ("HN agent family", "HN high agency", "2018-01")]
    for a, b in [("Wiki DE Digitale Souveränität", "Wiki EN Digital sovereignty"), ("Wiki FR Souveraineté numérique", "Wiki EN Digital sovereignty"),
                 ("Wiki DE Digitale Souveränität", "Wiki FR Souveraineté numérique"), ("Wiki DE Digitale Souveränität", "HN sovereign-tech family"),
                 ("Wiki EN Intelligent agent", "Wiki EN Digital sovereignty")]:
        if a in s and b in s:
            pairs.append((a, b, "2018-01"))
    rows, ccs = [], []
    for a, b, st in pairs:
        r, cc = leadlag(s, a, b, st)
        rows.append(r)
        ccs.append(cc.rename(f"{a} → {b}"))
    ll = pd.DataFrame(rows)
    ll.to_csv(C / "timing_leadlag.csv", index=False)
    pd.concat(ccs, axis=1).rename_axis("lag_months").to_csv(C / "timing_xcorr.csv")
    cp = changepoints(s)
    cp.to_csv(C / "timing_changepoints.csv", index=False)
    s.to_csv(C / "timing_monthly_series.csv")
    print(ll.to_string()); print(cp.to_string())


if __name__ == "__main__":
    main()
