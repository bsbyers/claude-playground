"""Shared figure style (dataviz skill reference palette, light mode, static export).

Language colours = categorical slots 1–3 (validated all-pairs): EN blue, DE orange, FR aqua.
Ladder rungs = ordinal blue ramp (5 steps, validated --ordinal). Collocation buckets = slots 4/7/8 + grey.
Text never wears series colour; identity is carried by direct labels (contrast WARN relief).
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

FIG = Path(__file__).parents[1] / "figures"
FIG.mkdir(exist_ok=True)

LANG = {"en": "#257de0", "de": "#f47230", "fr": "#00b894"}
LANG_NAME = {"en": "English", "de": "German", "fr": "French"}
CH = "#6a4ce2"  # Swiss slices when a 4th identity is needed in a separate panel
RUNG5 = ["#84b9f3", "#338ced", "#2370cd", "#1757ac", "#0e3d7e"]
BUCKET = {"finance": "#f2a600", "state / legal": "#6a4ce2", "tech": "#ec4647", "other": "#c8c8c8"}
TEXT, TEXT2, GRID, AXIS = "#191919", "#666666", "#ececec", "#cfcfcf"

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 11, "text.color": TEXT, "axes.labelcolor": TEXT2,
    "xtick.color": TEXT2, "ytick.color": TEXT2, "axes.edgecolor": AXIS, "axes.linewidth": 0.6,
    "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.color": GRID,
    "grid.linewidth": 0.6, "axes.axisbelow": True, "lines.linewidth": 2, "lines.solid_capstyle": "round",
    "svg.fonttype": "none", "axes.titlesize": 12, "axes.titleweight": "bold", "axes.titlelocation": "left",
    "legend.frameon": False, "xtick.major.size": 0, "ytick.major.size": 0,
})


def frame(fig, headline, sub=None, source=None, top=0.86, bottom=0.11, extra_bottom_pt=0):
    """Headline (states the finding), optional subtitle, source line. Reserves plot space from real line counts."""
    import textwrap
    h_pt = fig.get_figheight() * 72
    width_chars = lambda fs: int(fig.get_figwidth() * 72 * 0.97 / (fs * 0.56))
    wrap = lambda t, fs: "\n".join(textwrap.fill(par, width=width_chars(fs)) for par in t.split("\n"))
    hw = int(fig.get_figwidth() * 72 * 0.97 / (16 * 0.62))  # bold 16 pt ≈ 0.62 em per character
    headline = textwrap.fill(" ".join(headline.split()), width=hw)
    fig.text(0.012, 0.985, headline, ha="left", va="top", fontsize=16, fontweight="bold", color=TEXT, linespacing=1.25)
    used = 0.015 * h_pt + (headline.count("\n") + 1) * 16 * 1.3
    if sub:
        sub = wrap(sub, 12)
        fig.text(0.012, 1 - (used + 6) / h_pt, sub, ha="left", va="top", fontsize=12, color=TEXT2, linespacing=1.3)
        used += 6 + (sub.count("\n") + 1) * 12 * 1.3
    used += 36  # room for panel titles
    foot = 8
    if source:
        source = wrap(source, 9.5)
        fig.text(0.012, 0.012, source, ha="left", va="bottom", fontsize=9.5, color=TEXT2, linespacing=1.3)
        foot += (source.count("\n") + 1) * 9.5 * 1.3
    foot += 34 + extra_bottom_pt  # tick labels
    fig.subplots_adjust(top=min(top, 1 - used / h_pt), bottom=max(bottom, foot / h_pt))


def save(fig, fid, data=None, meta=None):
    fig.savefig(FIG / f"{fid}.svg")
    fig.savefig(FIG / f"{fid}.png", dpi=200)  # base 100 dpi × deviceScaleFactor 2
    if data is not None:
        data.to_csv(FIG / f"{fid}.csv", index=False)
    if meta is not None:
        import json
        (FIG / f"{fid}.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1))
    plt.close(fig)


def end_label(ax, x, y, text, color=TEXT, dx=4, **kw):
    kw.setdefault("fontsize", 10.5)
    ax.annotate(text, (x, y), xytext=(dx, 0), textcoords="offset points", va="center", color=color, **kw)


def stack_labels(ax, x, items, min_gap, hi=None, fontsize=9.5, dx_frac=0.015):
    """items: list of (y, text, color). Labels sit right of x, spread >= min_gap apart (data units),
    with a short coloured leader from the line end to the label (identity never by colour alone)."""
    import matplotlib.transforms as mt
    items = sorted(items, key=lambda t: t[0])
    ys = [t[0] for t in items]
    for i in range(1, len(ys)):
        ys[i] = max(ys[i], ys[i - 1] + min_gap)
    if hi is not None and ys and ys[-1] > hi:
        ys[-1] = hi
        for i in range(len(ys) - 2, -1, -1):
            ys[i] = min(ys[i], ys[i + 1] - min_gap)
    x0, x1 = ax.get_xlim()
    dx = (x1 - x0) * dx_frac
    for (y0, text, color), y in zip(items, ys):
        ax.plot([x, x + dx * 0.6, x + dx], [y0, y, y], color=color, lw=0.8, clip_on=False)
        ax.text(x + dx * 1.3, y, text, va="center", ha="left", fontsize=fontsize, color=TEXT, clip_on=False)


def vline(ax, x, label=None, y=1.0, color="#9a9a9a"):
    ax.axvline(x, color=color, lw=0.7, zorder=0)
    if label:
        ax.text(x, y, f" {label}", transform=ax.get_xaxis_transform(), fontsize=9.5, color=TEXT2, va="top", ha="left")
