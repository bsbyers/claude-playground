"""F3 — When did 'agentic' stop being a psychology word? (+ RQ8 loan vs native in DE/FR)"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))  # allow `python -I` runs
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from viz import LANG, LANG_NAME, TEXT2, frame, save, end_label, vline
from pathlib import Path

C = Path(__file__).parents[1] / "data/clean"
SENSE_COL = {"AI / computing": "#ec4647", "psychology / social science": "#6a4ce2", "other / unclear": "#c8c8c8"}


def main():
    s = pd.read_csv(C / "sense_agentic_by_year.csv")
    s.loc[s.label == "unclassified", "label"] = "other / unclear"
    en = s[s["sample"] == "agentic_en"].groupby(["year", "label"]).share.sum().unstack(fill_value=0).loc[1995:2026]
    oa = pd.read_csv(C / "openalex_terms.csv")
    oa = oa[oa.scope != "any"]
    def series(lang, terms):
        x = oa[(oa.lang == lang) & oa.term.isin(terms)].groupby("period")[["count", "total"]].agg({"count": "sum", "total": "first"})
        return x
    vol = {"en": series("en", ["agentic"]), "de": series("de", ["agentisch", "KI-Agent(en)"]), "fr": series("fr", ["agentique", "agent(s) IA"])}
    loan = {"de": (series("de", ["agentisch", "KI-Agent(en)"]), series("de", ["agentic (loan)", "AI agent (loan)"])),
            "fr": (series("fr", ["agentique", "agent(s) IA"]), series("fr", ["agentic (loan)", "AI agent (loan)"]))}

    fig = plt.figure(figsize=(15, 6.6))
    gs = fig.add_gridspec(1, 3, width_ratios=[1.3, 1, 0.62], wspace=0.55)
    ax = fig.add_subplot(gs[0])
    bottom = np.zeros(len(en))
    for lab in ["psychology / social science", "other / unclear", "AI / computing"]:
        v = en[lab].values * 100
        ax.fill_between(en.index, bottom, bottom + v, color=SENSE_COL[lab], lw=0, step=None)
        ax.plot(en.index, bottom + v, color="white", lw=1.2)  # 2px surface gap between fills
        bottom += v
    ax.set_xlim(1995, 2026); ax.set_ylim(0, 100); ax.set_ylabel("share of sampled English abstracts, %")
    ax.set_title("What 'agentic' means\nin English papers, 1995–2026")
    ax.text(2003, 40, "psychology /\nsocial science\n(Bandura, gender\n'agentic vs communal')", color="white", fontsize=10.5, fontweight="bold")
    ax.text(2025.55, 50, "AI / computing", color="white", fontsize=10.5, fontweight="bold", ha="center", va="center", rotation=90)
    ax.text(2003, 12, "AI share of sampled abstracts:\n2018–22: 1–4%  ·  2023: 8%  ·  2024: 24%\n2025: 74%  ·  2026: 84%", color="white", fontsize=10)
    ax.text(2012, 93, "other / unclear", color="#191919", fontsize=9.5, ha="center")
    ax.grid(False)

    ax2 = fig.add_subplot(gs[1])
    for l, x in vol.items():
        x = x.loc[2010:2026]
        r = x["count"] / x["total"] * 1e4
        ax2.plot(r.index, r.values, color=LANG[l], marker="o", ms=3.5)
        end_label(ax2, 2026, r.iloc[-1], {"en": "EN", "de": "DE", "fr": "FR"}[l], color=LANG[l], fontweight="bold")
    ax2.set_yscale("log"); ax2.set_xlim(2010, 2026); ax2.set_title("Papers per 10k\nin each language (log)")
    ax2.text(0.02, 0.97, "EN agentic · DE agentisch, KI-Agent ·\nFR agentique, agents IA", transform=ax2.transAxes, fontsize=9.5, color=TEXT2, va="top")
    ax2.set_ylabel("")
    ax2.text(2026, ax2.get_ylim()[0], "2026 = YTD", fontsize=9, color=TEXT2, ha="right", va="bottom")

    ax3 = fig.add_subplot(gs[2])
    yrs = [2025, 2026]
    w = 0.36
    rows = []
    for i, l in enumerate(["de", "fr"]):
        nat, lo = loan[l]
        sh = [lo["count"].get(y, 0) / (lo["count"].get(y, 0) + nat["count"].get(y, 0)) * 100 for y in yrs]
        ns = [int(lo["count"].get(y, 0) + nat["count"].get(y, 0)) for y in yrs]
        xs = np.arange(len(yrs)) + (i - 0.5) * w
        ax3.bar(xs, sh, width=w - 0.04, color=LANG[l])
        for xx, v, n in zip(xs, sh, ns):
            ax3.text(xx, v + 1.5, f"{v:.0f}%\nn={n}", ha="center", fontsize=9, color=TEXT2)
        for y, v, n in zip(yrs, sh, ns):
            rows.append(dict(lang=l, year=y, loan_share_pct=round(v, 1), n_works=n))
    ax3.set_xticks(range(len(yrs)), [str(y) for y in yrs]); ax3.set_ylim(0, 45)
    ax3.set_title("Share as English\nloanword")
    ax3.set_ylabel("% of agent-family papers using\n'agentic' / 'AI agent' untranslated")
    ax3.text(0.14, 0.97, "German", color=TEXT2, transform=ax3.transAxes, fontsize=10, va="top")
    ax3.text(0.14, 0.91, "French", color=TEXT2, transform=ax3.transAxes, fontsize=10, va="top")
    ax3.plot([0.03, 0.10], [0.955, 0.955], color=LANG["de"], lw=6, transform=ax3.transAxes, solid_capstyle="butt")
    ax3.plot([0.03, 0.10], [0.895, 0.895], color=LANG["fr"], lw=6, transform=ax3.transAxes, solid_capstyle="butt")
    frame(fig, "'Agentic' was a psychology word for 30 years. AI took it over in 2025, not 2023",
          "German and French borrowed the new sense mostly in native form (KI-Agent, agentique), not as an English loanword",
          "Source: OpenAlex exact-phrase search of titles+abstracts (language-filtered); senses from rule labels on 200 sampled abstracts/yr, "
          "hand-audited precision 92% (AI) / 100% (non-AI), n=50.\nDE/FR counts are small (≤500 papers). 2026 = year to date.", top=0.84, bottom=0.14)
    data = en.reset_index().melt(id_vars="year", var_name="sense", value_name="share")
    save(fig, "F3_agentic_senses", data)
    pd.DataFrame(rows).to_csv(Path(__file__).parents[1] / "figures/F3b_loan_share.csv", index=False)


if __name__ == "__main__":
    main()
