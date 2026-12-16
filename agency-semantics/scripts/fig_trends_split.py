"""Figure 3 (round 9): the bare adjective 'agentic' vs the phrase 'agentic AI', by country, loanword vs local word.
Google Trends, weekly 2024-2026; each country is one request with all its terms on one 0-100 scale (100 = that country's
peak term-week), so compare lines within a row, not across rows. Output: figures/F25_agentic_vs_agentic_ai_search.*"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))

import matplotlib.pyplot as plt
import pandas as pd
from viz import TEXT, TEXT2, frame, save

C = Path(__file__).parents[1] / "data/clean"
LOAN, LOCAL, LOCAL2 = "#1757ac", "#f47230", "#00b894"
ROWS = [  # geo, name, file, (left: bare loan, bare local terms), (right: phrase loan, phrase local)
    ("US", "United States", "us_agentic_split", ("agentic", []), ("agentic AI", [])),
    ("DE", "Germany", "de_agentic_split", ("agentic", ["agentisch"]), ("agentic AI", ["agentische KI"])),
    ("FR", "France", "fr_agentic_split", ("agentic", ["agentique"]), ("agentic AI", ["IA agentique"])),
    ("IT", "Italy", "it_agentic_split", ("agentic", ["agentico"]), ("agentic AI", ["IA agentica"])),
    ("CH", "Switzerland", "ch_agentic_split", ("agentic", ["agentisch", "agentique"]), ("agentic AI", [])),
]


def ratio(loc, loan):
    a, b = loc.loc["2026-07":].mean(), loan.loc["2026-07":].mean()
    return a / b if b else float("nan")


def main():
    t = pd.read_csv(C / "trends.csv"); t["period"] = pd.to_datetime(t.period)
    fig, axes = plt.subplots(len(ROWS), 2, figsize=(14, 12.5), sharex=True, gridspec_kw=dict(hspace=0.42, wspace=0.08))
    rows = []
    for r, (geo, name, f, left, right) in enumerate(ROWS):
        x = t[(t.file == f) & (t.geo == geo)].pivot_table(index="period", columns="term", values="interest")
        x = x.rolling(4, min_periods=1).mean().loc["2024-01":]
        shown = [left[0], right[0]] + left[1] + right[1]
        x = x[shown] / x[shown].max().max() * 100  # rescale the row: 100 = peak of the terms shown (ratios unchanged)
        ymax = 108
        for c, (loan, locs) in enumerate((left, right)):
            ax = axes[r, c]
            s = x[loan]
            ax.fill_between(s.index, 0, s.values, color=LOAN, alpha=0.16, lw=0)
            ax.plot(s.index, s.values, color=LOAN, lw=2.2)
            rows += [dict(geo=geo, term=loan, week=k.date(), interest_4wk=v) for k, v in s.items()]
            notes = []
            for i, lt in enumerate(locs):
                ls = x[lt]
                ax.plot(ls.index, ls.values, color=(LOCAL, LOCAL2)[i], lw=2.2)
                rows += [dict(geo=geo, term=lt, week=k.date(), interest_4wk=v) for k, v in ls.items()]
                rr = ratio(ls, s)
                notes.append((f"'{lt}': {rr * 100:.0f}% of '{loan}'" if rr >= 0.05 else f"'{lt}': under 5% of '{loan}'", (LOCAL, LOCAL2)[i]))
            if not locs:
                notes.append(("no local word" if geo != "US" else "English: no translation needed", TEXT2))
            for j, (txt, col) in enumerate(notes):
                ax.text(0.015, 0.80 - j * 0.2, txt, transform=ax.transAxes, fontsize=11, color=col,
                        fontweight="bold" if col != TEXT2 else "normal")
            ax.set_ylim(0, ymax); ax.set_yticks([0, 50, 100])
            ax.tick_params(labelsize=10)
            if c == 1:
                ax.set_yticklabels([])
            if r == 0:
                ax.set_title(("The bare adjective: 'agentic'", "The phrase: 'agentic AI'")[c], fontsize=14, fontweight="bold",
                             loc="left", color=TEXT, pad=12)
        axes[r, 0].text(-0.13, 0.5, name, transform=axes[r, 0].transAxes, fontsize=13, fontweight="bold", color=TEXT,
                        rotation=90, va="center", ha="center")
        rel = x["agentic AI"].loc["2026-07":].mean() / x["agentic"].loc["2026-07":].mean()
        axes[r, 1].text(0.015, 0.60 if right[1] else 0.60, f"'agentic AI' = {rel * 100:.0f}% of 'agentic' searches",
                        transform=axes[r, 1].transAxes, fontsize=10.5, color=LOAN)
    for ax in axes[-1]:
        ax.set_xticks(pd.to_datetime(["2024-01-01", "2025-01-01", "2026-01-01"]), ["2024", "2025", "2026"])
    frame(fig, "Europe searches the bare English adjective too: 'agentic' outsearches 'agentic AI' everywhere, "
               "and only France grows a word of its own",
          sub="Google Trends, weekly web searches, 4-week average, Jan 2024 to mid-Dec 2026. Each row is one country on its own "
              "0–100 scale, so compare lines within a row. Blue: the English loanword. Orange and green: the local word. "
              "Shares are Jul–Dec 2026 averages.",
          source="Source: Google Trends, one request per country (pulled 16 Dec 2026). 'agentic' also counts searches that contain "
                 "'agentic AI'. Swiss rows: German and French local words. US steps are coarse because its request also held 'agency', "
                 "which is searched far more.", top=0.86)
    save(fig, "F25_agentic_vs_agentic_ai_search", pd.DataFrame(rows))


if __name__ == "__main__":
    main()
