"""Build OUTLINE.docx and OUTLINE_ADDENDUM.docx (for Google Docs import) from the markdown, with figures embedded where the outline places them.
Real heading styles, real bullet / numbered lists (each numbered list restarts), clickable links, captioned figures.
Usage: python -I scripts/make_outline_docx.py  →  agency-semantics/OUTLINE.docx
"""
import copy
import io
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))  # allow `python -I` runs

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor
from PIL import Image

from make_gallery import ITEMS

ROOT = Path(__file__).parents[1]
FIG = ROOT / "figures"
HEAD = {fid.split("_")[0]: (fid, head) for fid, _, head, _, _, _ in ITEMS}
# (markdown source, output, figure placement by section number, figures for the closing appendix, title, subtitle, how-to note)
DOCS = [
    ("OUTLINE.md", "OUTLINE.docx", {"1.": ["F15"], "2.": ["U2"], "3.": ["F3"], "4.": ["F17"], "5.": ["F16"]}, [],
     "Agents Without Principals", "Outline for comments (~1,000 words) · EN / DE / FR / IT, with Switzerland at the centre · 15 Dec 2026",
     "How to use this doc: comment anywhere. Each section lists its claims with confidence, its figure, and questions for each of us. "
     "Numbers come from FINDINGS.md; everything that did not fit, including both red-team passes, is in the companion addendum.", ""),
    ("OUTLINE_ADDENDUM.md", "OUTLINE_ADDENDUM.docx", {},
     ["F1", "F12", "T1", "F14", "F13", "F7", "F4", "U1", "U3", "F8", "F10", "F4b", "F5", "F6", "F11", "F2"],
     "Agents Without Principals: addendum", "Red-team notes, full claims, earlier structure, cut list and sources · 15 Dec 2026",
     "Companion to the ~1,000-word outline. Nothing here is lost; it is the reservoir we draw on while writing.", "A"),
]
TOKEN = re.compile(r"(\*\*.+?\*\*|(?<![\w*])\*[^*\s][^*]*?\*(?![\w*])|`[^`]+`|https?://(?:[^\s()·]|\([^\s()]*\))+)")  # URLs may contain balanced parentheses


def hyperlink(par, url, text):
    part = par.part
    rid = part.relate_to(url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True)
    h = OxmlElement("w:hyperlink")
    h.set(qn("r:id"), rid)
    r = OxmlElement("w:r")
    rpr = OxmlElement("w:rPr")
    c = OxmlElement("w:color"); c.set(qn("w:val"), "1155CC"); rpr.append(c)
    u = OxmlElement("w:u"); u.set(qn("w:val"), "single"); rpr.append(u)
    r.append(rpr)
    t = OxmlElement("w:t"); t.text = text; t.set(qn("xml:space"), "preserve"); r.append(t)
    h.append(r)
    par._p.append(h)


def inline(par, text, bold=False, italic=False):
    pos = 0
    for m in TOKEN.finditer(text):
        if m.start() > pos:
            run = par.add_run(text[pos:m.start()]); run.bold = bold or None; run.italic = italic or None
        tok = m.group(0)
        if tok.startswith("**"):
            inline(par, tok[2:-2], True, italic)
        elif tok.startswith("`"):
            run = par.add_run(tok[1:-1]); run.font.name = "Roboto Mono"; run.bold = bold or None
        elif tok.startswith("http"):
            hyperlink(par, tok.rstrip(".,;"), tok.rstrip(".,;"))
        else:
            inline(par, tok[1:-1], bold, True)
        pos = m.end()
    if pos < len(text):
        run = par.add_run(text[pos:]); run.bold = bold or None; run.italic = italic or None


def new_numbering(doc, par):
    """Give this numbered list its own w:num so it restarts at 1."""
    numbering = doc.part.numbering_part.numbering_definitions._numbering
    style_numpr = doc.styles["List Number"]._element.pPr.numPr
    base_num = style_numpr.numId.val
    num = next(n for n in numbering.findall(qn("w:num")) if n.get(qn("w:numId")) == str(base_num))
    abstract = num.find(qn("w:abstractNumId")).get(qn("w:val"))
    new_id = max(int(n.get(qn("w:numId"))) for n in numbering.findall(qn("w:num"))) + 1
    n = OxmlElement("w:num"); n.set(qn("w:numId"), str(new_id))
    a = OxmlElement("w:abstractNumId"); a.set(qn("w:val"), abstract); n.append(a)
    ov = OxmlElement("w:lvlOverride"); ov.set(qn("w:ilvl"), "0")
    st = OxmlElement("w:startOverride"); st.set(qn("w:val"), "1"); ov.append(st); n.append(ov)
    numbering.append(n)
    return new_id


def set_num(par, num_id):
    ppr = par._p.get_or_add_pPr()
    numpr = OxmlElement("w:numPr")
    il = OxmlElement("w:ilvl"); il.set(qn("w:val"), "0"); numpr.append(il)
    ni = OxmlElement("w:numId"); ni.set(qn("w:val"), str(num_id)); numpr.append(ni)
    ppr.append(numpr)


def figure(doc, fig_id, done, prefix=""):
    """Embed a figure with a sequential reader-facing number (Figure 1, 2… or A1, A2…), not the internal file ID."""
    if fig_id in done or fig_id not in HEAD:
        return
    done.add(fig_id)
    num = f"{prefix}{len(done)}"
    fid, head = HEAD[fig_id]
    im = Image.open(FIG / f"{fid}.png").convert("RGB")
    im.thumbnail((1800, 4000))
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=90, optimize=True)
    buf.seek(0)
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.keep_with_next = True
    p.add_run().add_picture(buf, width=Inches(6.5))
    cap = doc.add_paragraph(style="Caption")
    r = cap.add_run(f"Figure {num}. "); r.bold = True
    cap.add_run(head + ".")
    cap.paragraph_format.space_after = Pt(14)


def build(src, dst, PLACE, APPENDIX, title, subtitle, howto, prefix=""):
    md = (ROOT / src).read_text().splitlines()
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Inches(8.27), Inches(11.69)  # A4
    sec.left_margin = sec.right_margin = Inches(0.9)
    normal = doc.styles["Normal"]
    normal.font.name = "Arial"; normal.font.size = Pt(11)
    normal.element.rPr.rFonts.set(qn("w:eastAsia"), "Arial")
    for s in ("Heading 1", "Heading 2", "Heading 3", "Title"):
        st = doc.styles[s]; st.font.name = "Arial"; st.font.color.rgb = RGBColor(0x19, 0x19, 0x19)
        st.paragraph_format.keep_with_next = True
    doc.styles["Caption"].font.color.rgb = RGBColor(0x55, 0x55, 0x55)
    doc.styles["Caption"].font.size = Pt(9.5)
    done, cur_sec, pending_figs, num_id, in_numbered, intro_done = set(), None, None, None, False, False
    table_rows = []
    for line in md + [""]:
        s = line.rstrip()
        if s.startswith("|"):  # markdown table: collect, then emit as a Word table
            cells = [c.strip() for c in s.strip("|").split("|")]
            if not all(re.fullmatch(r":?-+:?", c) for c in cells):
                table_rows.append(cells)
            continue
        if table_rows:
            t = doc.add_table(rows=len(table_rows), cols=len(table_rows[0]))
            t.style = "Light Grid Accent 1"
            t.autofit = False
            ncol = len(table_rows[0])
            lens = [max(4, sum(len(r[j]) for r in table_rows if j < len(r)) / len(table_rows)) ** 0.8 for j in range(ncol)]
            mins = [0.3 if len(table_rows[0][j]) <= 2 else 0.85 for j in range(ncol)]
            widths = [max(m, 6.45 * l / sum(lens)) for m, l in zip(mins, lens)]
            extra = sum(widths) - 6.45  # take the overflow from the widest column
            widths[widths.index(max(widths))] -= extra
            for j, col in enumerate(t.columns):
                col.width = Inches(widths[j])
            grid = t._tbl.tblGrid
            for j, gc in enumerate(grid.findall(qn("w:gridCol"))):
                gc.set(qn("w:w"), str(int(widths[j] * 1440)))
            lay = OxmlElement("w:tblLayout"); lay.set(qn("w:type"), "fixed"); t._tbl.tblPr.append(lay)
            for i, row in enumerate(table_rows):
                for j, c in enumerate(row[:len(table_rows[0])]):
                    cell = t.cell(i, j); cell.text = ""; cell.width = Inches(widths[j])
                    inline(cell.paragraphs[0], c)
                    for r_ in cell.paragraphs[0].runs:
                        r_.font.size = Pt(9)
                        if i == 0:
                            r_.bold = True
            doc.add_paragraph()
            table_rows = []
        is_num = bool(re.match(r"^\d+\. ", s))
        if not is_num:
            in_numbered = False
        if pending_figs and not s.startswith("- "):
            for f in pending_figs:
                figure(doc, f, done, prefix)
            pending_figs = None
        if not s or s == "---":
            continue
        if s.startswith("# "):
            doc.add_paragraph(title, style="Title")
            sub = doc.add_paragraph(style="Subtitle")
            sub.add_run(subtitle)
            continue
        if s.startswith("## "):
            doc.add_heading(s[3:], level=1); cur_sec = None; continue
        if s.startswith("### "):
            title = s[4:]
            doc.add_heading(re.sub(r"\*", "", title), level=2)
            m = re.match(r"(\d\.)", title)
            cur_sec = m.group(1) if m else None
            continue
        if s.startswith("> "):
            p = doc.add_paragraph(style="Quote"); inline(p, s[2:]); continue
        if s.startswith("- "):
            p = doc.add_paragraph(style="List Bullet"); inline(p, s[2:])
            if cur_sec in PLACE and re.match(r"- \*\*Figures?:", s):
                pending_figs = PLACE[cur_sec]
            continue
        if is_num:
            p = doc.add_paragraph(style="List Number")
            if not in_numbered:
                num_id = new_numbering(doc, p); in_numbered = True
            set_num(p, num_id)
            inline(p, re.sub(r"^\d+\. ", "", s)); continue
        p = doc.add_paragraph()
        if s.startswith("*") and s.endswith("*") and not s.startswith("**"):
            inline(p, s[1:-1], italic=True)  # whole-paragraph italics that contain bold markers
        else:
            inline(p, s)
        if s.startswith("*") and not intro_done:
            intro_done = True
            n = doc.add_paragraph()
            inline(n, howto)
    if pending_figs:
        for f in pending_figs:
            figure(doc, f, done, prefix)
    if APPENDIX:
        doc.add_heading("Supporting figures", level=1)
        p = doc.add_paragraph()
        inline(p, "Figures that back the claims but are not in the main outline. All figures with captions: the gallery and `figures/`.")
        for f in APPENDIX:
            figure(doc, f, done, prefix)
    out = ROOT / dst
    doc.save(out)
    print(out, round(out.stat().st_size / 1e6, 2), "MB; figures:", sorted(done))


def main():
    for d in DOCS:
        build(*d)


if __name__ == "__main__":
    main()
