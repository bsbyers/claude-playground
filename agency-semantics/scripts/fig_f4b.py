"""F4b — Trait vs machine: did 'high agency' and 'agentic' rise together, in the same community?"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))  # allow `python -I` runs
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from viz import TEXT, TEXT2, frame, save

C = Path(__file__).parents[1] / "data/clean"
TRAIT, MACHINE = "#6a4ce2", "#ec4647"


def main():
    hn = pd.read_csv(C / "hn_terms.csv")
    hn["year"] = hn.period.str[:4].astype(int)
    y = hn.groupby(["source", "term", "year"]).agg(count=("count", "sum"), total=("total", "sum")).reset_index()
    y["rate"] = y["count"] / y.total * 1e5
    oa = pd.read_csv(C / "openalex_terms.csv")
    oa = oa[(oa.scope == "en") & oa.term.isin(["high agency", "agentic"])]
    ov = pd.read_csv(C / "hn_highagency_overlap.csv").pivot(index="year", columns="subset", values="count")
    fig, axes = plt.subplots(1, 3, figsize=(13.5, 5), gridspec_kw=dict(wspace=0.62, width_ratios=[1, 1, 0.8]))
    rows = []
    for ax, (src, title, unit) in zip(axes[:2], [("hn", "Hacker News comments", "per 100k HN items"), ("openalex", "English papers (OpenAlex)", "per 10k papers")]):
        for term, col, lab in (("agentic", MACHINE, "agentic (machine)"), ("high agency", TRAIT, "high agency (trait)")):
            if src == "hn":
                s = y[(y.source == "hn_comment") & (y.term == term)].set_index("year").rate.loc[2016:2026]
            else:
                s = oa[oa.term == term].set_index("period").rate.loc[2016:2026]
            s = s.where(s > 0).dropna()
            ax.plot(s.index, s.values, color=col, marker="o", ms=3.5)
            ax.text(2026.3, s.iloc[-1], lab, color=TEXT, fontsize=10, va="center")
            rows += [dict(panel=title, term=term, year=k, rate=v) for k, v in s.items()]
        ax.set_yscale("log"); ax.set_xlim(2016, 2026); ax.set_title(title, fontsize=11); ax.set_ylabel(unit + " (log)")
        ax.axvline(2022.9, color="#bbbbbb", lw=0.7); ax.text(2022.95, 0.97, " ChatGPT", transform=ax.get_xaxis_transform(), fontsize=9, color=TEXT2, va="top")
    a = axes[0]
    a.text(2016.2, 0.9 * a.get_ylim()[1], "2026: 'agentic' ×51 more frequent", fontsize=9.5, color=TEXT2, va="top")
    ax = axes[2]
    share = (ov["with AI"] / ov["all"] * 100).loc[2019:2026]
    ax.bar(share.index, share.values, color=TRAIT, width=0.7)
    for k, v in share.items():
        ax.text(k, v + 1.5, f"{v:.0f}%\nn={int(ov.loc[k, 'all'])}", ha="center", fontsize=8.5, color=TEXT2)
    ax.set_ylim(0, 70); ax.set_title("Share of 'high agency' HN comments\nthat also mention 'AI'", fontsize=11)
    ax.set_ylabel("%"); ax.set_xticks(list(share.index), [str(x)[2:] if x != 2019 else "2019" for x in share.index])
    frame(fig, "The human trait rose with the machine: 'high agency' on Hacker News went from ~7 comments a year to 128\n"
               "as 'agentic' exploded, and half of those comments are now about AI. In papers it barely moved",
          "'high agency' comments: 7 (2022) → 10 → 37 → 103 → 128 (2026); 'agentic': 12 → 98 → 505 → 4,807 → 13,043. In English papers 'high agency' "
          "stays tiny (0.04 → 0.08 per 10k; includes some 'high agency costs' finance uses). In German and French papers the untranslated loanword 'high agency' appears 0 times (2015–2026).",
          "Source: Hacker News via Algolia (exact phrase, typo tolerance off; denominator = HN items/month from item-ID differences); OpenAlex "
          "title+abstract exact phrase. 2026 = to 15 Dec.")
    fig.subplots_adjust(left=0.06, right=0.97)
    save(fig, "F4b_trait_vs_machine", pd.DataFrame(rows))


if __name__ == "__main__":
    main()
