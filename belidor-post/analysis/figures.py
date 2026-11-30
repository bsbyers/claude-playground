"""Build the LinkedIn figures as HTML and render them to PNG.

Figures, all 1080 x 1350 CSS px, the 4 to 5 portrait size LinkedIn shows largest in feed,
exported at 2x so the PNGs are 2160 x 2700.

1. workflow_relay_handshake.png  Today's precon relay beside an agent handshake. Conceptual,
                                 no data. The lead visual.
2. timeline_standards_agents.png Thirty years of exchange standards and contract forms beside
                                 two years of agent releases. Every date is in stats.csv.
3. nist_restated.png             The 2002 NIST figure and its 2026 restatements as a stat card.
4. sheet_counts.png              Sheet counts as a unit chart, one square per sheet.

Usage:  python3 figures.py
Needs Python 3 with pandas, Node with the playwright package, and Chromium. HTML sources
are written to ../charts/src so they can be edited and re-rendered.
"""
import contextlib
import io
import json
import subprocess
from pathlib import Path

import nist_restatement

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "charts"
SRC = OUT / "src"
SRC.mkdir(parents=True, exist_ok=True)

W, H = 1080, 1350
INK, INK2, INK3 = "#191919", "#5c5c5c", "#8a8a8a"
LINE, PANEL = "#d9dde3", "#f4f6f9"
BLUE, BLUE_DARK, BLUE_WASH = "#257de0", "#1757ac", "#e8f1fc"
ORANGE = "#f47230"

BASE_CSS = f"""
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: {W}px; height: {H}px; background: #ffffff; }}
body {{ font-family: Inter, sans-serif; color: {INK}; -webkit-font-smoothing: antialiased; }}
.wrap {{ position: relative; width: {W}px; height: {H}px; padding: 64px 64px 48px; }}
h1 {{ font-size: 62px; font-weight: 800; letter-spacing: -1.5px; line-height: 1.02; }}
.sub {{ font-size: 30px; color: {INK2}; margin-top: 18px; line-height: 1.3; font-weight: 450; }}
.source {{ position: absolute; left: 64px; right: 64px; bottom: 44px; font-size: 19px;
          color: {INK3}; line-height: 1.45; }}
svg text {{ font-family: Inter, sans-serif; }}
"""


def page(body: str, extra_css: str = "") -> str:
    return (f"<!doctype html><html><head><meta charset='utf-8'><style>{BASE_CSS}{extra_css}"
            f"</style></head><body><div class='wrap'>{body}</div></body></html>")


# ---------- 1. workflow ----------------------------------------------------------------

def node(x, y, w, h, lines, kind, icon=False):
    """kind is 'person' for manual steps or 'agent' for agent steps."""
    if kind == "agent":
        rect = f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='18' fill='{BLUE}'/>"
        color = "#ffffff"
    else:
        rect = (f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='18' fill='#ffffff' "
                f"stroke='{INK3}' stroke-width='2.5'/>")
        color = INK
    n = len(lines)
    lh = 33
    y0 = y + h / 2 - (n - 1) * lh / 2 + 10
    text = "".join(f"<text x='{x + w / 2}' y='{y0 + i * lh}' text-anchor='middle' "
                   f"font-size='28' font-weight='600' fill='{color}'>{t}</text>"
                   for i, t in enumerate(lines))
    badge = ""
    if icon:  # person decides
        cx, cy = x + w - 6, y + 6
        badge = (f"<circle cx='{cx}' cy='{cy}' r='22' fill='#ffffff' stroke='{BLUE_DARK}' "
                 f"stroke-width='2.5'/>"
                 f"<circle cx='{cx}' cy='{cy - 6}' r='6' fill='{BLUE_DARK}'/>"
                 f"<path d='M{cx - 11} {cy + 13} q11 -16 22 0' fill='{BLUE_DARK}'/>")
    return rect + text + badge


def rekey(x, y):
    return (f"<circle cx='{x}' cy='{y}' r='13' fill='{ORANGE}' stroke='#ffffff' "
            f"stroke-width='3'/>")


def arrow(d, color, label=None, lx=0, ly=0, anchor="middle", dashed=False):
    dash = "stroke-dasharray='2 9' stroke-linecap='round'" if dashed else ""
    s = (f"<path d='{d}' fill='none' stroke='{color}' stroke-width='4' {dash} "
         f"marker-end='url(#head-{'b' if color == BLUE else 'g'})'/>")
    if label:
        s += (f"<text x='{lx}' y='{ly}' text-anchor='{anchor}' font-size='24' "
              f"font-weight='600' fill='{color}'>{label}</text>")
    return s


def workflow():
    nw, nh = 188, 108
    cols = [92, 328, 564, 800]  # left edges before the lane-label shift
    gc_y, sub_y = 84, 266      # node tops, relative to each panel

    def panel(y_off, title, title_color, inner):
        return (f"<g transform='translate(0,{y_off})'>"
                f"<rect x='24' y='0' width='1032' height='430' rx='28' fill='{PANEL}'/>"
                f"<text x='60' y='58' font-size='32' font-weight='700' fill='{title_color}'>"
                f"{title}</text>"
                f"<text x='60' y='{gc_y + nh / 2 + 9}' font-size='22' font-weight='700' "
                f"fill='{INK3}' letter-spacing='1.5'>GC</text>"
                f"<text x='60' y='{sub_y + nh / 2 + 9}' font-size='22' font-weight='700' "
                f"fill='{INK3}' letter-spacing='1.5'>SUB</text>"
                f"<line x1='118' y1='{gc_y + nh / 2}' x2='1030' y2='{gc_y + nh / 2}' "
                f"stroke='{LINE}' stroke-width='2'/>"
                f"<line x1='118' y1='{sub_y + nh / 2}' x2='1030' y2='{sub_y + nh / 2}' "
                f"stroke='{LINE}' stroke-width='2'/>"
                f"{inner}</g>")

    gx = lambda i: cols[i] + 36  # noqa: E731  shift right of lane labels
    # relay
    r = ""
    r += node(gx(0), gc_y, nw, nh, ["Read the", "drawings"], "person")
    r += node(gx(1), gc_y, nw, nh, ["Type the", "scope"], "person")
    r += node(gx(2), sub_y, nw, nh, ["Reread and", "retype"], "person")
    r += node(gx(3), gc_y, nw, nh, ["Level letters", "by hand"], "person")
    r += arrow(f"M{gx(0) + nw + 6} {gc_y + nh / 2} H{gx(1) - 12}", INK3)
    r += arrow(f"M{gx(1) + nw / 2} {gc_y + nh + 6} V{sub_y + nh / 2} H{gx(2) - 12}", INK3,
               "PDF", gx(1) + nw / 2 + 14, sub_y - 22, "start")
    r += arrow(f"M{gx(2) + nw + 6} {sub_y + nh / 2} H{gx(3) + nw / 2} V{gc_y + nh + 14}",
               INK3, "Letter", gx(2) + nw + 18, sub_y + nh / 2 - 16, "start")
    for i, lane in [(1, gc_y), (2, sub_y), (3, gc_y)]:
        r += rekey(gx(i) + 18, lane + 4)
    r += (f"<text x='{gx(3) + nw}' y='{sub_y + nh + 34}' text-anchor='end' font-size='24' "
          f"font-weight='700' fill='{ORANGE}'>Gaps surface after award</text>")

    # handshake
    h = ""
    h += node(gx(0), gc_y, nw, nh, ["Scope as", "data"], "agent", icon=True)
    h += node(gx(1), sub_y, nw, nh, ["Checks it", "against plans"], "agent")
    h += node(gx(2), gc_y, nw, nh, ["Answers", "before bid"], "agent")
    h += node(gx(3), sub_y, nw, nh, ["Prices and", "replies"], "agent", icon=True)
    # down GC->Sub, up Sub->GC, down GC->Sub, then up to record
    h += arrow(f"M{gx(0) + nw / 2} {gc_y + nh + 6} V{sub_y + nh / 2} H{gx(1) - 12}", BLUE,
               "Data", gx(0) + nw / 2 + 14, sub_y - 22, "start")
    h += arrow(f"M{gx(1) + nw / 2} {sub_y - 6} V{gc_y + nh / 2} H{gx(2) - 12}", BLUE,
               "Questions", gx(1) + nw / 2 + 14, gc_y + nh / 2 - 18, "start")
    h += arrow(f"M{gx(2) + nw / 2} {gc_y + nh + 6} V{sub_y + nh / 2} H{gx(3) - 12}", BLUE,
               "Answers", gx(2) + nw / 2 + 14, sub_y - 22, "start")
    h += arrow(f"M{gx(3) + nw / 2} {sub_y - 6} V{gc_y + nh + 14}", BLUE,
               "Bid", gx(3) + nw / 2 + 14, gc_y + nh + 62, "start")
    h += node(gx(3), gc_y, nw, nh, ["Levels like", "for like"], "agent", icon=True)
    h += (f"<text x='{gx(3) + nw}' y='{sub_y + nh + 34}' text-anchor='end' font-size='24' "
          f"font-weight='700' fill='{BLUE_DARK}'>Signed PDF kept as the record</text>")

    defs = (f"<defs>"
            f"<marker id='head-g' viewBox='0 0 10 10' refX='7' refY='5' markerWidth='4.5' "
            f"markerHeight='4.5' orient='auto'><path d='M0 0 L10 5 L0 10 z' fill='{INK3}'/></marker>"
            f"<marker id='head-b' viewBox='0 0 10 10' refX='7' refY='5' markerWidth='4.5' "
            f"markerHeight='4.5' orient='auto'><path d='M0 0 L10 5 L0 10 z' fill='{BLUE}'/></marker>"
            f"</defs>")
    legend = (f"<g transform='translate(64,920)' font-size='22' fill='{INK2}'>"
              f"<rect x='0' y='-22' width='44' height='30' rx='8' fill='#fff' stroke='{INK3}' "
              f"stroke-width='2.5'/><text x='58' y='0'>A person reads and types</text>"
              f"<circle cx='22' cy='38' r='12' fill='{ORANGE}'/>"
              f"<text x='58' y='46'>Scope retyped by hand</text>"
              f"<rect x='500' y='-22' width='44' height='30' rx='8' fill='{BLUE}'/>"
              f"<text x='558' y='0'>An agent passes data</text>"
              f"<circle cx='522' cy='38' r='15' fill='#fff' stroke='{BLUE_DARK}' stroke-width='2.5'/>"
              f"<circle cx='522' cy='34' r='4.5' fill='{BLUE_DARK}'/>"
              f"<path d='M514 47 q8 -12 16 0' fill='{BLUE_DARK}'/>"
              f"<text x='558' y='46'>A person decides</text></g>")
    svg = (f"<svg width='{W}' height='990' viewBox='0 0 {W} 990' "
           f"style='position:absolute;left:0;top:236px'>{defs}"
           f"{panel(0, 'Today, a relay', INK, r)}"
           f"{panel(454, 'With agents, a handshake', BLUE_DARK, h)}"
           f"{legend}</svg>")
    body = (f"<h1>From relay to handshake</h1>"
            f"<div class='sub'>How scope moves between a GC and a sub in precon</div>"
            f"{svg}"
            f"<div class='source'>Conceptual diagram by the author. Agents draft and check. "
            f"People approve, price and award.</div>")
    return page(body)


# ---------- 2. timeline -----------------------------------------------------------------

STANDARDS = [  # year, label lines, stats.csv row
    (1994, ["IFC effort", "begins"]),
    (2004, ["NIST counts", "$15.8B in waste"]),
    (2008, ["First BIM", "contract addendum"]),
    (2013, ["AIA BIM", "exhibits"]),
    (2018, ["IFC becomes", "ISO 16739-1"]),
    (2022, ["AIA lets a model", "be a contract doc"]),
]
AGENTS = [  # year as decimal, date label, text
    (2024.90, "Nov 2024", "Anthropic releases MCP, an open agent protocol"),
    (2025.86, "Nov 2025", "Trimble pilots Agent Studio"),
    (2026.05, "Jan 2026", "Procore buys Datagrid for construction agents"),
    (2026.29, "Apr 2026", "Autodesk previews its first MCP servers"),
    (2026.44, "Jun 2026", "Bluebeam widens MCP in Revu"),
    (2026.88, "Nov 2026", "Bentley opens MicroStation MCP to all users"),
]


def timeline():
    x0, x1, y0, y1 = 96, 984, 1994, 2027
    sx = lambda y: x0 + (y - y0) / (y1 - y0) * (x1 - x0)  # noqa: E731
    axis_y = 230
    g = (f"<line x1='{x0}' y1='{axis_y}' x2='{x1}' y2='{axis_y}' stroke='{INK3}' "
         f"stroke-width='3' stroke-linecap='round'/>")
    for i, (yr, lines) in enumerate(STANDARDS):
        x = sx(yr + 0.5)
        up = i % 2 == 0
        anchor = "start" if i == 0 else ("end" if yr in (2013, 2022) else "middle")
        tx = x - 12 if anchor == "start" else (x + 12 if anchor == "end" else x)
        if up:
            year_y, text_y, tick = axis_y - 34, axis_y - 128, (axis_y - 26, axis_y)
        else:
            year_y, text_y, tick = axis_y + 54, axis_y + 90, (axis_y, axis_y + 28)
        g += (f"<line x1='{x}' y1='{tick[0]}' x2='{x}' y2='{tick[1]}' stroke='{LINE}' "
              f"stroke-width='2'/>"
              f"<circle cx='{x}' cy='{axis_y}' r='11' fill='{INK2}' stroke='#fff' "
              f"stroke-width='3'/>"
              f"<text x='{tx}' y='{year_y}' text-anchor='{anchor}' font-size='22' "
              f"fill='{INK3}' font-weight='700'>{yr}</text>")
        for j, t in enumerate(lines):
            g += (f"<text x='{tx}' y='{text_y + j * 28}' text-anchor='{anchor}' "
                  f"font-size='23' font-weight='{700 if j == 0 else 500}' fill='{INK}'>"
                  f"{t}</text>")
    for yr, _, _ in AGENTS:
        g += (f"<circle cx='{sx(yr)}' cy='{axis_y}' r='9' fill='{BLUE}' stroke='#fff' "
              f"stroke-width='2.5'/>")
    zx0, zx1 = sx(2024.55), sx(2027.2)
    g += (f"<rect x='{zx0}' y='{axis_y - 21}' width='{zx1 - zx0}' height='42' rx='21' "
          f"fill='none' stroke='{BLUE}' stroke-width='3'/>")
    zoom_top, row = 390, 66
    panel_h = 96 + len(AGENTS) * row
    zc = (zx0 + zx1) / 2
    g += (f"<line x1='{zc}' y1='{axis_y + 23}' x2='{zc}' y2='{zoom_top}' stroke='{BLUE}' "
          f"stroke-width='3'/>"
          f"<rect x='{x0 - 32}' y='{zoom_top}' width='{x1 - x0 + 64}' height='{panel_h}' "
          f"rx='28' fill='{BLUE_WASH}'/>"
          f"<text x='{x0}' y='{zoom_top + 54}' font-size='26' font-weight='700' "
          f"fill='{BLUE_DARK}'>The last two years, zoomed in</text>")
    line_x = x0 + 150
    top = zoom_top + 104
    g += (f"<line x1='{line_x}' y1='{top}' x2='{line_x}' y2='{top + (len(AGENTS) - 1) * row}' "
          f"stroke='{BLUE}' stroke-width='3' opacity='0.35'/>")
    for k, (_, date, text) in enumerate(AGENTS):
        y = top + k * row
        g += (f"<text x='{line_x - 28}' y='{y + 9}' text-anchor='end' font-size='24' "
              f"font-weight='700' fill='{BLUE_DARK}'>{date}</text>"
              f"<circle cx='{line_x}' cy='{y}' r='11' fill='{BLUE}' stroke='{BLUE_WASH}' "
              f"stroke-width='4'/>"
              f"<text x='{line_x + 30}' y='{y + 9}' font-size='26' font-weight='500' "
              f"fill='{INK}'>{text}</text>")
    svg = (f"<svg width='{W}' height='1000' viewBox='0 0 {W} 1000' "
           f"style='position:absolute;left:0;top:300px'>{g}</svg>")
    key = (f"<div class='key'><span class='k1'>Standards and contract forms</span>"
           f"<span class='k2'>Agent releases, mostly previews</span></div>")
    body = ("<h1>Decades of standards,<br>two years of agents</h1>"
            "<div class='sub'>Data exchange in building, 1994 to 2026</div>"
            f"{key}{svg}"
            "<div class='source'>Sources. buildingSMART, NIST, ConsensusDocs, AIA, ISO and "
            "company announcements, with links in stats.csv. Agent releases are previews and "
            "pilots, not proof of adoption.</div>")
    css = f"""
    .key {{ display: flex; gap: 40px; margin-top: 26px; font-size: 24px; color: {INK2}; }}
    .key span::before {{ content: ''; display: inline-block; width: 20px; height: 20px;
                        border-radius: 50%; margin-right: 12px; vertical-align: -2px; }}
    .k1::before {{ background: {INK2}; }} .k2::before {{ background: {BLUE}; }}
    """
    return page(body, css)


# ---------- 3. NIST stat card -----------------------------------------------------------

def nist_card():
    with contextlib.redirect_stdout(io.StringIO()):
        v = nist_restatement.main()
    orig, price, market = (v["original_2002_B"], v["price_A009RD3Q086SBEA_B"],
                           v["market_scaled_B"])
    css = f"""
    .card {{ margin-top: 84px; display: grid; gap: 32px; }}
    .row {{ border-radius: 28px; padding: 50px 48px; display: flex; align-items: center;
            gap: 40px; }}
    .num {{ font-size: 124px; font-weight: 800; letter-spacing: -4px; line-height: 1;
            min-width: 420px; font-variant-numeric: tabular-nums; }}
    .lbl {{ font-size: 32px; line-height: 1.3; font-weight: 500; flex: 1; }}
    .lbl b {{ display: block; font-weight: 700; }}
    .then {{ background: {PANEL}; color: {INK2}; }}
    .then .num {{ color: {INK2}; }}
    .now {{ background: {BLUE_WASH}; }}
    .now .num {{ color: {BLUE_DARK}; }}
    .bar {{ height: 18px; border-radius: 9px; margin-top: 18px; }}
    """
    def bar(val, color):
        return (f"<div class='bar' style='width:{val / market * 100:.1f}%;"
                f"background:{color}'></div>")
    body = (f"<h1>The cost of bad<br>data exchange</h1>"
            f"<div class='sub'>Yearly cost of poor interoperability in US commercial, "
            f"institutional and industrial building</div>"
            f"<div class='card'>"
            f"<div class='row then'><div class='num'>${orig:.1f}B</div>"
            f"<div class='lbl'><b>NIST estimate</b>in 2002 dollars{bar(orig, INK3)}</div></div>"
            f"<div class='row now'><div class='num'>${price:.0f}B</div>"
            f"<div class='lbl'><b>Same waste</b>at 2026 prices{bar(price, BLUE)}</div></div>"
            f"<div class='row now'><div class='num'>${market:.0f}B</div>"
            f"<div class='lbl'><b>Scaled to</b>the 2025 market{bar(market, BLUE)}</div></div>"
            f"</div>"
            f"<div class='source'>Source NIST GCR 04-867, 2004. Restated by the author with the "
            f"BEA nonresidential structures deflator and Census construction spending via FRED. "
            f"A restatement of a 2004 estimate, not a new measurement.</div>")
    return page(body, css)


# ---------- 4. sheet unit chart --------------------------------------------------------

def sheets():
    def grid(total, arch, cols=40):
        cells = "".join(
            f"<i style='background:{BLUE if k < arch else '#d6dae0'}'></i>" for k in range(total))
        return f"<div class='grid' style='grid-template-columns:repeat({cols},1fr)'>{cells}</div>"
    css = """
    .blk { margin-top: 56px; }
    .hd { display: flex; align-items: baseline; gap: 20px; margin-bottom: 16px; }
    .yr { font-size: 34px; font-weight: 800; }
    .ct { font-size: 28px; color: #5c5c5c; font-weight: 500; }
    .ct b { color: #191919; font-weight: 800; }
    .grid { display: grid; gap: 5px; width: 952px; }
    .grid i { display: block; aspect-ratio: 1; border-radius: 4px; }
    .key { margin-top: 48px; display: flex; gap: 40px; font-size: 24px; color: #5c5c5c; }
    .key span::before { content: ''; display: inline-block; width: 22px; height: 22px;
                        border-radius: 5px; margin-right: 12px; vertical-align: -3px; }
    .k1::before { background: #257de0; } .k2::before { background: #d6dae0; }
    """
    body = ("<h1>Six times the sheets</h1>"
            "<div class='sub'>Two residential towers by the same architect. One square is one "
            "drawing sheet</div>"
            "<div class='blk'><div class='hd'><span class='yr'>1987</span>"
            "<span class='ct'><b>126</b> sheets, 36 stories</span></div>"
            f"{grid(126, 38)}</div>"
            "<div class='blk'><div class='hd'><span class='yr'>2005</span>"
            "<span class='ct'><b>768</b> sheets, 64 stories, about twice the floor area</span>"
            f"</div>{grid(768, 354)}</div>"
            "<div class='key'><span class='k1'>Architectural sheets</span>"
            "<span class='k2'>All other sheets</span></div>"
            "<div class='source'>Source AIA Best Practices, When more is less, Why do we draw so "
            "many sheets, by Michael J. Lough, AIA. One firm and two projects, so illustrative "
            "rather than a trend.</div>")
    return page(body, css)


FIGS = {
    "workflow_relay_handshake": workflow,
    "timeline_standards_agents": timeline,
    "nist_restated": nist_card,
    "sheet_counts": sheets,
}

if __name__ == "__main__":
    jobs = []
    for name, fn in FIGS.items():
        src = SRC / f"{name}.html"
        src.write_text(fn())
        jobs.append({"html": str(src), "png": str(OUT / f"{name}.png")})
    subprocess.run(["node", str(HERE / "render.js"), json.dumps(jobs),
                    str(W), str(H)], check=True)
