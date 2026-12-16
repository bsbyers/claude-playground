"""Google Trends by country: the English loanword 'agentic AI' vs the local word, weekly 2022–2026, one shared scale.
Both requests contain 'agentic AI' in the US (peak = 100 in both), so the loanword and native series are on one scale.
Vertical lines: verified techno-cultural moments (FINDINGS §13).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))  # allow `python -I` runs

import matplotlib.pyplot as plt
import pandas as pd
from viz import TEXT, TEXT2, frame, save

C = Path(__file__).parents[1] / "data/clean"
PANELS = [("US", "United States", None), ("DE", "Germany", "agentische KI"), ("FR", "France", "IA agentique"),
          ("IT", "Italy", "IA agentica"), ("CH", "Switzerland", None)]
MOMENTS = [("2023-03-30", "AutoGPT"), ("2024-03-20", "Ng: 'agentic\nworkflows'"), ("2024-10-21", "Gartner: top\ntrend 2025"),
           ("2025-01-23", "OpenAI\nOperator")]
LOAN, NATIVE = "#1757ac", "#f47230"


def main():
    t = pd.read_csv(C / "trends.csv")
    t["period"] = pd.to_datetime(t.period)
    loan = t[(t.file == "xc_agentic_loan") & (t.term == "agentic AI")]
    nat = t[t.file == "xc_agentic_native"]
    fig, axes = plt.subplots(len(PANELS), 1, figsize=(12.5, 12), sharex=True, gridspec_kw=dict(hspace=0.35))
    rows = []
    for ax, (geo, name, native) in zip(axes, PANELS):
        l = loan[loan.geo == geo].set_index("period").interest.rolling(4, min_periods=1).mean()
        ax.fill_between(l.index, 0, l.values, color=LOAN, alpha=0.18, lw=0)
        ax.plot(l.index, l.values, color=LOAN, lw=2)
        half = l[l >= 0.5 * l.max()].index.min()
        ax.plot([half], [l.max() * 0.5], "o", color=LOAN, ms=6, mec="white")
        ax.annotate(f"half its peak: {half:%b %Y}", (half, l.max() * 0.5), xytext=(-8, 0), textcoords="offset points",
                    ha="right", va="center", fontsize=10, color=LOAN)
        rows += [dict(geo=geo, term="agentic AI", week=k.date(), interest_4wk=v) for k, v in l.items()]
        note = "local word: none tracked"
        if native:
            n = nat[(nat.geo == geo) & (nat.term == native)].set_index("period").interest.rolling(4, min_periods=1).mean()
            ax.plot(n.index, n.values, color=NATIVE, lw=2)
            rows += [dict(geo=geo, term=native, week=k.date(), interest_4wk=v) for k, v in n.items()]
            last = slice("2026-09-01", "2026-11-30")
            ratio = l.loc[last].mean() / max(n.loc[last].mean(), 0.1)
            note = f"'agentic AI' outsearches '{native}' by more than 30 to 1 (Sep–Nov 2026)" if ratio >= 30 else \
                   f"'{native}' holds its own: {n.loc[last].mean():.0f} vs {l.loc[last].mean():.0f} for 'agentic AI'"
        ax.text(0.005, 0.93, name, transform=ax.transAxes, fontsize=13, fontweight="bold", color=TEXT, va="top")
        ax.text(0.005, 0.70, note, transform=ax.transAxes, fontsize=10.5, color=NATIVE if native else TEXT2, va="top")
        ax.set_ylim(0, 105); ax.set_yticks([0, 50, 100]); ax.grid(axis="x", visible=False)
        for d, lab in MOMENTS:
            ax.axvline(pd.Timestamp(d), color="#9a9a9a", lw=0.8, ls=":", zorder=0)
    for k, (d, lab) in enumerate(MOMENTS):
        axes[0].text(pd.Timestamp(d), 108 + (24 if k == 2 else 0), lab, fontsize=9.5, color=TEXT2,
                     ha="right" if k == 2 else ("left" if k == 3 else "center"), va="bottom")
    axes[-1].set_xlim(pd.Timestamp("2022-01-01"), pd.Timestamp("2026-12-15"))
    axes[0].plot([], [], color=LOAN, lw=2, label="'agentic AI' (English loanword)")
    axes[0].plot([], [], color=NATIVE, lw=2, label="the local word")
    axes[0].legend(loc="center left", bbox_to_anchor=(0.005, 0.38), fontsize=10.5)
    frame(fig, "Europe searches the English word: Germany and Italy type 'agentic AI', only France also searches its own word, "
               "and Germany arrived four months late",
          sub="Google Trends, weekly web searches, 4-week average, January 2022 to mid-December 2026. One shared 0–100 scale "
              "across all panels (100 = peak US week for 'agentic AI').",
          source="Source: Google Trends (two requests sharing the US 'agentic AI' series, so all lines are on one scale), pulled "
                 "15 Dec 2026. Moments: AutoGPT release (30 Mar 2023); Andrew Ng's 'agentic workflows' talk, Sequoia AI Ascent "
                 "(20 Mar 2024); Gartner's top trend for 2025 (21 Oct 2024); OpenAI Operator (23 Jan 2025).", top=0.86)
    save(fig, "F19_trends_by_country", pd.DataFrame(rows))


if __name__ == "__main__":
    main()
