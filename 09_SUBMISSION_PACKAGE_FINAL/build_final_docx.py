"""Build FINAL package docx from md, with real OMML for $$...$$ segments.
Reuses the 09_SUBMISSION_PACKAGE/build_docx.py machinery."""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "09_SUBMISSION_PACKAGE"))
import build_docx
from build_docx import SUP, _emit, set_line_numbers
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement, parse_xml

M = 'http://schemas.openxmlformats.org/officeDocument/2006/math'

def _mrun(text, italic=True):
    sty = '' if italic else '<m:rPr><m:sty m:val="p"/></m:rPr>'
    esc = text.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
    return f'<m:r>{sty}<m:t xml:space="preserve">{esc}</m:t></m:r>'

def _latex_to_omml_runs(src):
    """Restricted LaTeX -> list of (text, italic) run segments."""
    out = []
    i = 0
    while i < len(src):
        if src.startswith(r'\mathrm{', i):
            j = src.index('}', i); out.append((src[i+8:j].replace(r'\_','_'), False)); i = j+1
        elif src.startswith(r'\mathit{', i):
            j = src.index('}', i); out.append((src[i+8:j].replace(r'\_','_'), True)); i = j+1
        elif src.startswith(r'\Sigma', i):
            out.append(('Σ', True)); i += 6
        elif src.startswith(r'\,', i):
            i += 2
        elif src[i] == '|':
            out.append(('‖', False)); i += 1
        elif src[i] in '\\':
            i += 1
        else:
            j = i
            while j < len(src) and src[j] not in '\\|' and not src.startswith(r'\,', j):
                j += 1
            seg = src[i:j]
            for ch in seg:
                out.append((ch, ch.isalpha()))
            i = j
    return out

def add_omml(p, src):
    xml = f'<m:oMathPara xmlns:m="{M}"><m:oMath>'
    for text, ital in _latex_to_omml_runs(src):
        xml += _mrun(text, ital)
    xml += '</m:oMath></m:oMathPara>'
    p._p.append(parse_xml(xml))

def add_runs(p, text):
    """add_runs with $$...$$ OMML support."""
    while '$$' in text:
        a = text.index('$$'); b = text.index('$$', a + 2)
        build_docx.add_runs(p, text[:a])
        add_omml(p, text[a+2:b])
        text = text[b+2:]
    if text:
        build_docx.add_runs(p, text)

def build(src, dst, body_size=12, line_numbers=True):
    doc = Document()
    for s in doc.sections:
        s.left_margin = Inches(1); s.right_margin = Inches(1)
        s.top_margin = Inches(1); s.bottom_margin = Inches(1)
        fp = s.footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        fld = OxmlElement("w:fldSimple"); fld.set(qn("w:instr"), "PAGE")
        fp._p.append(fld)
        if line_numbers:
            set_line_numbers(s)
    raw = open(src).read()
    blocks = re.split(r"\n\n+", raw)
    for blk in blocks:
        lines = [l for l in blk.strip().split("\n") if l.strip()]
        if not lines:
            continue
        if lines[0].startswith("#"):
            level = 0 if lines[0].startswith("# ") else (1 if lines[0].startswith("## ") else 2)
            h = doc.add_heading(level=level)
            r = h.add_run(" ".join(l.strip("# ") for l in lines))
            r.font.name = "Times New Roman"; r.bold = True
            r.font.size = Pt(16 if level == 0 else (14 if level == 1 else 12))
            r.font.color.rgb = RGBColor(0, 0, 0)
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
        if re.match(r"\d+\. ", lines[0]):
            items = []
            for l in lines:
                if re.match(r"\d+\. ", l) or not items:
                    items.append([l])
                else:
                    items[-1].append(l)
            texts = [" ".join(l.strip() for l in it) for it in items]
        else:
            texts = [" ".join(l.strip() for l in lines)]
        for text in texts:
            _paragraph(doc, text, body_size)
    doc.save(dst)
    print("wrote", dst)

def _paragraph(doc, text, body_size):
        p = doc.add_paragraph()
        segs = re.split(r"\*\*([^*]+)\*\*", text)
        for k, sg in enumerate(segs):
            if not sg:
                continue
            if k % 2 == 1:
                r = p.add_run(sg); r.bold = True
                r.font.name = "Times New Roman"; r.font.size = Pt(body_size)
                r.font.color.rgb = RGBColor(0, 0, 0)
            else:
                add_runs(p, sg)
        for r in p.runs:
            if r.font.size is None or r.font.size.pt not in (10,):
                r.font.size = Pt(body_size)
            if r.font.name not in ("Courier New",):
                r.font.name = "Times New Roman"
            r.font.color.rgb = RGBColor(0, 0, 0)
        p.paragraph_format.space_after = Pt(6)

if __name__ == "__main__":
    d = Path(__file__).resolve().parent
    build(d/"MAIN_MANUSCRIPT_FINAL.md", d/"MAIN_MANUSCRIPT_FINAL.docx")
    if (d/"COVER_LETTER_FINAL.md").exists():  # cover letter is kept out of the public repository
        build(d/"COVER_LETTER_FINAL.md", d/"COVER_LETTER_FINAL.docx", line_numbers=False)
