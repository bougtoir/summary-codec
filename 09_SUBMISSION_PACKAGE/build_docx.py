import re
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

SUP = "⁰¹²³⁴⁵⁶⁷⁸⁹⁻"

def add_runs(p, text):
    # join hard-wrapped md lines already handled; parse `code` and *italics* and superscripts
    i = 0
    while i < len(text):
        ch = text[i]
        if ch == "`":
            j = text.index("`", i + 1)
            r = p.add_run(text[i + 1:j])
            r.font.name = "Courier New"
            i = j + 1
        elif ch == "*":
            j = text.index("*", i + 1)
            seg = text[i + 1:j]
            _emit(p, seg, italic=True)
            i = j + 1
        else:
            j = i
            while j < len(text) and text[j] not in "`*":
                j += 1
            _emit(p, text[i:j])
            i = j

def _emit(p, seg, italic=False):
    # split on superscript digit runs
    parts = re.split(f"([{SUP}]+)", seg)
    for part in parts:
        if not part:
            continue
        r = p.add_run(part)
        r.font.name = "Times New Roman"
        r.font.size = Pt(12)
        r.font.color.rgb = RGBColor(0, 0, 0)
        if italic:
            r.italic = True
        if all(c in SUP for c in part):
            r.font.superscript = True
            # convert unicode sup digits to normal digits for Word rendering
            r.text = part.translate(str.maketrans(SUP, "0123456789-"))

def set_line_numbers(sec):
    # continuous line numbering
    sectPr = sec._sectPr
    ln = OxmlElement("w:lnNumType")
    ln.set(qn("w:countBy"), "1")
    ln.set(qn("w:start"), "0")
    ln.set(qn("w:distance"), "240")
    ln.set(qn("w:restart"), "continuous")
    sectPr.append(ln)

def build(src, dst, body_size=12, line_numbers=True):
    doc = Document()
    for s in doc.sections:
        s.left_margin = Inches(1); s.right_margin = Inches(1)
        s.top_margin = Inches(1); s.bottom_margin = Inches(1)
        # page numbers
        footer = s.footer
        fp = footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        fld = OxmlElement("w:fldSimple"); fld.set(qn("w:instr"), "PAGE")
        fp._p.append(fld)
        if line_numbers:
            set_line_numbers(s)
    raw = open(src).read()
    # join hard-wrapped lines inside paragraphs (no hard-wrap rule)
    blocks = re.split(r"\n\n+", raw)
    for blk in blocks:
        lines = [l for l in blk.strip().split("\n") if l.strip()]
        if not lines:
            continue
        if lines[0].startswith("# "):
            h = doc.add_heading(level=0)
            r = h.add_run(" ".join(l.strip("# ") for l in lines))
            r.font.name = "Times New Roman"; r.font.size = Pt(16); r.bold = True
            r.font.color.rgb = RGBColor(0,0,0)
            continue
        if lines[0].startswith("## "):
            h = doc.add_heading(level=1)
            r = h.add_run(" ".join(l.strip("# ") for l in lines))
            r.font.name = "Times New Roman"; r.font.size = Pt(14); r.bold = True
            r.font.color.rgb = RGBColor(0,0,0)
            continue
        if lines[0].startswith("### "):
            h = doc.add_heading(level=2)
            r = h.add_run(" ".join(l.strip("# ") for l in lines))
            r.font.name = "Times New Roman"; r.font.size = Pt(12); r.bold = True
            r.font.color.rgb = RGBColor(0,0,0)
            continue
        if lines[0].startswith("|"):
            rows = [[c.strip() for c in l.strip("|").split("|")] for l in lines]
            rows = [r for r in rows if not all(set(c) <= set("-: ") for c in r)]
            t = doc.add_table(rows=len(rows), cols=len(rows[0]))
            t.style = "Table Grid"
            for ri, row in enumerate(rows):
                for ci, cell in enumerate(row):
                    cp = t.cell(ri, ci).paragraphs[0]
                    add_runs(cp, cell)
                    for r in cp.runs: r.font.size = Pt(10)
            continue
        text = " ".join(l.strip() for l in lines)
        p = doc.add_paragraph()
        # **bold** handling
        segs = re.split(r"\*\*([^*]+)\*\*", text)
        for k, sg in enumerate(segs):
            if not sg:
                continue
            if k % 2 == 1:
                r = p.add_run(sg); r.bold = True
                r.font.name = "Times New Roman"; r.font.size = Pt(body_size)
                r.font.color.rgb = RGBColor(0,0,0)
            else:
                add_runs(p, sg)
        for r in p.runs:
            if r.font.size is None or r.font.size.pt not in (10,):
                r.font.size = Pt(body_size)
            if r.font.name not in ("Courier New",):
                r.font.name = "Times New Roman"
            r.font.color.rgb = RGBColor(0,0,0)
        p.paragraph_format.space_after = Pt(6)
    doc.save(dst)
    print("wrote", dst)

if __name__ == "__main__":
    build("MAIN_MANUSCRIPT.md", "MAIN_MANUSCRIPT.docx")
    if os.path.exists("COVER_LETTER.md"):  # cover letter is kept out of the public repository
        build("COVER_LETTER.md", "COVER_LETTER.docx", line_numbers=False)
    build("TITLE_ABSTRACT_KEYWORDS.md", "TITLE_ABSTRACT_KEYWORDS.docx", line_numbers=False)
    build("FIGURE_LEGENDS.md", "FIGURE_LEGENDS.docx", body_size=10, line_numbers=False)
