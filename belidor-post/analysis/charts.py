"""Make two LinkedIn chart candidates as 1200 x 1200 PNGs in ../charts/.

1. nist_restated.png  NIST 2002 interoperability cost beside two 2026 restatements.
                      Values come from nist_restatement.py, run here.
2. sheet_counts.png   Sheet counts in two drawing sets from one architect, 1987 and 2005,
                      from AIA Best Practices "When more is less".

Usage:  python3 charts.py      Requires pandas and matplotlib.
Colors follow the dataviz reference palette, light mode. Slot 1 blue, slot 2 orange.
Orange is under 3 to 1 contrast on white, so every bar carries a direct value label.
"""
import contextlib
import io
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle

import nist_restatement

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "charts"
OUT.mkdir(exist_ok=True)

SURFACE, TEXT, TEXT2, GRID = "#ffffff", "#191919", "#666666", "#e6e6e6"
BLUE, ORANGE, NEUTRAL = "#257de0", "#f47230", "#9c9c9c"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 13,
                     "text.color": TEXT, "axes.labelcolor": TEXT2,
                     "xtick.color": TEXT2, "ytick.color": TEXT2})


def bar(ax, x, h, w, color):
    """Bar with a 4px rounded top and a square baseline. Call after limits are set."""
    fig = ax.figure
    bbox = ax.get_window_extent()
    (x0, x1), (y0, y1) = ax.get_xlim(), ax.get_ylim()
    px = 4 * fig.dpi / 100  # 4 px at 1x, 8 device px at the 200 dpi export
    rx = (x1 - x0) / bbox.width * px
    aspect = ((y1 - y0) / bbox.height) / ((x1 - x0) / bbox.width)
    ry = rx * aspect
    ax.add_patch(FancyBboxPatch((x - w / 2, 0), w, h,
                                boxstyle=f"round,pad=0,rounding_size={rx}",
                                mutation_aspect=aspect, linewidth=0, facecolor=color))
    ax.add_patch(Rectangle((x - w / 2, 0), w, min(h, ry), linewidth=0, facecolor=color))


def frame(fig, ax, title, subtitle, source):
    fig.patch.set_facecolor(SURFACE)
    ax.set_facecolor(SURFACE)
    for s in ["top", "right", "left"]:
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(TEXT2)
    ax.yaxis.grid(True, color=GRID, linewidth=1)
    ax.set_axisbelow(True)
    ax.tick_params(axis="y", length=0)
    fig.text(0.07, 0.955, title, fontsize=22, fontweight="bold", color=TEXT, va="top")
    fig.text(0.07, 0.885, subtitle, fontsize=13.5, color=TEXT2, va="top", linespacing=1.4)
    fig.text(0.07, 0.025, source, fontsize=10, color=TEXT2, va="bottom", linespacing=1.4)


def nist_chart():
    with contextlib.redirect_stdout(io.StringIO()):
        v = nist_restatement.main()
    labels = ["NIST estimate\nin 2002 dollars",
              "Same waste at\n2026 prices",
              "Scaled to the\n2025 market"]
    vals = [v["original_2002_B"], v["price_A009RD3Q086SBEA_B"], v["market_scaled_B"]]
    colors = [NEUTRAL, BLUE, BLUE]

    fig, ax = plt.subplots(figsize=(6, 6), dpi=200)
    fig.subplots_adjust(left=0.12, right=0.95, top=0.76, bottom=0.25)
    ax.set_ylim(0, 55)
    ax.set_xlim(-0.6, 2.6)
    for i, (h, c) in enumerate(zip(vals, colors)):
        bar(ax, i, h, 0.42, c)
        ax.text(i, h + 1.2, f"${h:.1f}B", ha="center", va="bottom",
                fontsize=17, fontweight="bold", color=TEXT)
    ax.set_xticks(range(3), labels, fontsize=12.5, color=TEXT)
    ax.set_yticks([0, 10, 20, 30, 40, 50], ["0", "10", "20", "30", "40", "50"])
    ax.set_ylabel("Billions of US dollars per year")
    frame(fig, ax,
          "Bad data exchange, restated",
          "Annual cost of poor interoperability in US commercial,\n"
          "institutional and industrial building",
          "Source NIST GCR 04-867, 2004. Restated with the BEA nonresidential\n"
          "structures deflator and Census construction spending via FRED.\n"
          "A restatement of a 2004 estimate, not a new measurement.")
    fig.savefig(OUT / "nist_restated.png", facecolor=SURFACE)
    plt.close(fig)


def sheets_chart():
    years = ["1987 set\n36 stories", "2005 set\n64 stories"]
    total, arch = [126, 768], [38, 354]
    fig, ax = plt.subplots(figsize=(6, 6), dpi=200)
    fig.subplots_adjust(left=0.12, right=0.95, top=0.76, bottom=0.25)
    ax.set_ylim(0, 860)
    ax.set_xlim(-0.6, 1.6)
    w, gap = 0.3, 0.02
    for i in range(2):
        bar(ax, i - (w + gap) / 2, total[i], w, BLUE)
        bar(ax, i + (w + gap) / 2, arch[i], w, ORANGE)
        ax.text(i - (w + gap) / 2, total[i] + 15, f"{total[i]}", ha="center",
                fontsize=16, fontweight="bold", color=TEXT)
        ax.text(i + (w + gap) / 2, arch[i] + 15, f"{arch[i]}", ha="center",
                fontsize=16, fontweight="bold", color=TEXT)
    ax.set_xticks(range(2), years, fontsize=13, color=TEXT)
    ax.set_yticks([0, 200, 400, 600, 800])
    ax.set_ylabel("Sheets in the construction set")
    handles = [Rectangle((0, 0), 1, 1, color=BLUE), Rectangle((0, 0), 1, 1, color=ORANGE)]
    ax.legend(handles, ["All sheets", "Architectural sheets"], loc="upper left",
              frameon=False, fontsize=12.5, labelcolor=TEXT)
    frame(fig, ax,
          "Six times the sheets",
          "Two high-rise residential sets from the same architect.\n"
          "The 2005 building has about twice the floor area",
          "Source AIA Best Practices, When more is less, Why do we draw\n"
          "so many sheets, by Michael J. Lough, AIA. One firm, two projects.\n"
          "Illustrative, not a trend dataset.")
    fig.savefig(OUT / "sheet_counts.png", facecolor=SURFACE)
    plt.close(fig)


if __name__ == "__main__":
    nist_chart()
    sheets_chart()
    print("Wrote", OUT / "nist_restated.png", "and", OUT / "sheet_counts.png")
