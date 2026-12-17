"""Build JBI submission DOCX files from Markdown with native Word OMML equations,
normalized Times New Roman (zero theme-font/theme-color attrs), booktabs-style
editable tables (no vertical rules, no shading, fixed twip widths), zero hard-wrap
newlines inside runs, and automated pre-delivery QC checks.
"""
import re
import zipfile
from pathlib import Path
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

DIR = Path(__file__).resolve().parent
SUP = "⁰¹²³⁴⁵⁶⁷⁸⁹⁻ᵃ"
SUP_MAP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻ᵃ", "0123456789-a")
M_NS = "http://schemas.openxmlformats.org/officeDocument/2006/math"


def normalize_theme_and_styles(doc):
    """Strip theme font/color attributes and enforce explicit Times New Roman + black."""
    styles_el = doc.styles.element
    # Fix docDefaults
    doc_defaults = styles_el.find(qn("w:docDefaults"))
    if doc_defaults is not None:
        rpr_def = doc_defaults.find(qn("w:rPrDefault"))
        if rpr_def is not None:
            rpr = rpr_def.find(qn("w:rPr"))
            if rpr is not None:
                rf = rpr.find(qn("w:rFonts"))
                if rf is None:
                    rf = OxmlElement("w:rFonts")
                    rpr.insert(0, rf)
                for attr in list(rf.attrib):
                    del rf.attrib[attr]
                for k in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
                    rf.set(qn(k), "Times New Roman")
    # Strip all theme attrs from styles
    for el in styles_el.iter():
        for attr in list(el.attrib):
            if "Theme" in attr or "theme" in attr:
                del el.attrib[attr]
        if el.tag == qn("w:rFonts"):
            for k in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
                if el.get(qn(k)) != "Courier New":
                    el.set(qn(k), "Times New Roman")
        if el.tag == qn("w:color"):
            el.set(qn("w:val"), "000000")


def strip_theme_xml_post(docx_path):
    """Normalize word/theme/theme1.xml major/minor fonts to Times New Roman."""
    tmp = docx_path.with_suffix(".tmp.docx")
    with zipfile.ZipFile(docx_path, "r") as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == "word/theme/theme1.xml":
                s = data.decode("utf-8")
                s = re.sub(r'typeface="Calibri[^"]*"', 'typeface="Times New Roman"', s)
                s = re.sub(r'typeface="Cambria[^"]*"', 'typeface="Times New Roman"', s)
                s = re.sub(r'typeface="Aptos[^"]*"', 'typeface="Times New Roman"', s)
                data = s.encode("utf-8")
            zout.writestr(item, data)
    tmp.replace(docx_path)


def set_run_font(r, size_pt=12, bold=False, italic=False, mono=False):
    name = "Courier New" if mono else "Times New Roman"
    r.font.name = name
    r.font.size = Pt(size_pt)
    r.font.color.rgb = RGBColor(0, 0, 0)
    if bold:
        r.bold = True
    if italic:
        r.italic = True
    rpr = r._r.get_or_add_rPr()
    rf = rpr.find(qn("w:rFonts"))
    if rf is None:
        rf = OxmlElement("w:rFonts")
        rpr.insert(0, rf)
    for attr in list(rf.attrib):
        del rf.attrib[attr]
    for k in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rf.set(qn(k), name)


def _mrun(text, italic=True):
    sty = "" if italic else '<m:rPr><m:sty m:val="p"/></m:rPr>'
    esc = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return f'<m:r>{sty}<m:t xml:space="preserve">{esc}</m:t></m:r>'


def _read_braced(src, pos):
    """Read a balanced {...} group starting at pos (where src[pos] == '{')."""
    depth = 0
    for j in range(pos, len(src)):
        if src[j] == "{":
            depth += 1
        elif src[j] == "}":
            depth -= 1
            if depth == 0:
                return src[pos + 1 : j], j + 1
    return src[pos + 1 :], len(src)


def _latex_to_omml_xml(src):
    """Convert LaTeX math subset into valid OOXML OMML XML, including <m:sSub> subscripts."""
    parts = []
    i = 0
    while i < len(src):
        if src.startswith(r"\mathrm{", i):
            inner, i = _read_braced(src, i + 7)
            parts.append(_mrun(inner.replace(r"\_", "_"), False))
        elif src.startswith(r"\mathit{", i):
            inner, i = _read_braced(src, i + 7)
            parts.append(_mrun(inner.replace(r"\_", "_"), True))
        elif src.startswith(r"\text{", i):
            inner, i = _read_braced(src, i + 5)
            parts.append(_mrun(inner, False))
        elif src.startswith(r"\qquad", i):
            parts.append(_mrun("    ", False))
            i += 6
        elif src.startswith(r"\Sigma", i):
            parts.append(_mrun("Σ", True))
            i += 6
        elif src.startswith(r"\dots", i):
            parts.append(_mrun("…", False))
            i += 5
        elif src.startswith(r"\left(", i):
            parts.append(_mrun("(", False))
            i += 6
        elif src.startswith(r"\right)", i):
            parts.append(_mrun(")", False))
            i += 7
        elif src.startswith(r"\,", i) or src.startswith(r"\!", i):
            i += 2
        elif src.startswith(r"\|", i):
            parts.append(_mrun("‖", False))
            i += 2
        elif src[i] == "_":
            if i + 1 < len(src) and src[i + 1] == "{":
                sub_src, i = _read_braced(src, i + 1)
            else:
                sub_src = src[i + 1 : i + 2]
                i += 2
            base_xml = parts.pop() if parts else _mrun("", False)
            sub_xml = _latex_to_omml_xml(sub_src)
            parts.append(f"<m:sSub><m:e>{base_xml}</m:e><m:sub>{sub_xml}</m:sub></m:sSub>")
        elif src[i] == "\\":
            i += 1
        else:
            ch = src[i]
            parts.append(_mrun(ch, ch.isalpha()))
            i += 1
    return "".join(parts)


def add_omml(p, src, display=False):
    inner = _latex_to_omml_xml(src)
    if display:
        xml = f'<m:oMathPara xmlns:m="{M_NS}"><m:oMath>{inner}</m:oMath></m:oMathPara>'
    else:
        xml = f'<m:oMath xmlns:m="{M_NS}">{inner}</m:oMath>'
    p._p.append(parse_xml(xml))


def _emit_plain(p, seg, size_pt=12, bold=False, italic=False):
    parts = re.split(f"([{SUP}]+)", seg)
    for part in parts:
        if not part:
            continue
        if all(c in SUP for c in part):
            r = p.add_run(part.translate(SUP_MAP))
            set_run_font(r, size_pt=size_pt, bold=bold, italic=italic)
            r.font.superscript = True
        else:
            r = p.add_run(part)
            set_run_font(r, size_pt=size_pt, bold=bold, italic=italic)


def add_inline_runs(p, text, size_pt=12, bold=False):
    # Handle $$...$$ OMML first
    while "$$" in text:
        a = text.index("$$")
        b = text.index("$$", a + 2)
        if a > 0:
            add_inline_runs(p, text[:a], size_pt=size_pt, bold=bold)
        add_omml(p, text[a + 2 : b], display=False)
        text = text[b + 2 :]
    # Handle **bold**
    if not bold and "**" in text:
        segs = re.split(r"\*\*([^*]+)\*\*", text)
        for k, sg in enumerate(segs):
            if sg:
                add_inline_runs(p, sg, size_pt=size_pt, bold=(k % 2 == 1))
        return
    # Handle `code` and *italic*
    i = 0
    while i < len(text):
        ch = text[i]
        if ch == "`" and "`" in text[i + 1 :]:
            j = text.index("`", i + 1)
            r = p.add_run(text[i + 1 : j])
            set_run_font(r, size_pt=max(size_pt - 1, 9), bold=bold, mono=True)
            i = j + 1
        elif ch == "*" and "*" in text[i + 1 :]:
            j = text.index("*", i + 1)
            _emit_plain(p, text[i + 1 : j], size_pt=size_pt, bold=bold, italic=True)
            i = j + 1
        else:
            j = i + 1
            while j < len(text) and text[j] not in "`*":
                j += 1
            _emit_plain(p, text[i:j], size_pt=size_pt, bold=bold, italic=False)
            i = j


def set_line_numbers(sec):
    ln = OxmlElement("w:lnNumType")
    ln.set(qn("w:countBy"), "1")
    ln.set(qn("w:start"), "0")
    ln.set(qn("w:distance"), "240")
    ln.set(qn("w:restart"), "continuous")
    sec._sectPr.append(ln)


def add_booktabs_table(doc, rows, total_twips=9360, font_pt=9):
    """Editable JBI table: fixed twip widths, horizontal rules only (no vertical rules, no shading)."""
    ncols = len(rows[0])
    t = doc.add_table(rows=len(rows), cols=ncols)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    tblPr = t._tbl.tblPr
    # Replace existing tblW/tblLayout/tblBorders so no duplicate OOXML elements exist
    for tag in ("w:tblW", "w:tblLayout", "w:tblBorders"):
        for old in list(tblPr.findall(qn(tag))):
            tblPr.remove(old)
    tblW = OxmlElement("w:tblW")
    tblW.set(qn("w:w"), str(total_twips))
    tblW.set(qn("w:type"), "dxa")
    tblPr.append(tblW)
    tblLayout = OxmlElement("w:tblLayout")
    tblLayout.set(qn("w:type"), "fixed")
    tblPr.append(tblLayout)
    # Borders: top, bottom, insideH only; left/right/insideV = none
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        '<w:top w:val="single" w:sz="8" w:space="0" w:color="000000"/>'
        '<w:bottom w:val="single" w:sz="8" w:space="0" w:color="000000"/>'
        '<w:insideH w:val="single" w:sz="4" w:space="0" w:color="BFBFBF"/>'
        '<w:left w:val="none"/><w:right w:val="none"/><w:insideV w:val="none"/>'
        "</w:tblBorders>"
    )
    tblPr.append(borders)
    # Column widths proportional to max content length (with floor)
    if ncols == 2:
        col_ws = [int(total_twips * 0.28), int(total_twips * 0.72)]
    elif ncols == 5:
        col_ws = [int(total_twips * r) for r in (0.08, 0.28, 0.24, 0.20, 0.20)]
    elif ncols == 12:
        col_ws = [int(total_twips * 0.16)] + [int(total_twips * 0.84 / 11)] * 11
    else:
        col_ws = [total_twips // ncols] * ncols
    # Set tblGrid
    grid = t._tbl.tblGrid
    for gc in list(grid):
        grid.remove(gc)
    for w in col_ws:
        gc = OxmlElement("w:gridCol")
        gc.set(qn("w:w"), str(w))
        grid.append(gc)
    # Populate cells
    for ri, row in enumerate(rows):
        for ci, cell_txt in enumerate(row):
            cell = t.cell(ri, ci)
            tcPr = cell._tc.get_or_add_tcPr()
            for old in list(tcPr.findall(qn("w:tcW"))):
                tcPr.remove(old)
            tcW = OxmlElement("w:tcW")
            tcW.set(qn("w:w"), str(col_ws[ci]))
            tcW.set(qn("w:type"), "dxa")
            tcPr.append(tcW)
            if ri == 0:
                for old in list(tcPr.findall(qn("w:tcBorders"))):
                    tcPr.remove(old)
                tcB = parse_xml(
                    f'<w:tcBorders {nsdecls("w")}>'
                    '<w:bottom w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
                    "</w:tcBorders>"
                )
                tcPr.append(tcB)
            cp = cell.paragraphs[0]
            cp.paragraph_format.space_before = Pt(2)
            cp.paragraph_format.space_after = Pt(2)
            add_inline_runs(cp, cell_txt, size_pt=font_pt, bold=(ri == 0))
    return t


def setup_doc(line_numbers=True):
    doc = Document()
    normalize_theme_and_styles(doc)
    for s in doc.sections:
        s.left_margin = Inches(1.0)
        s.right_margin = Inches(1.0)
        s.top_margin = Inches(1.0)
        s.bottom_margin = Inches(1.0)
        fp = s.footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        fld = OxmlElement("w:fldSimple")
        fld.set(qn("w:instr"), "PAGE")
        fp._p.append(fld)
        if line_numbers:
            set_line_numbers(s)
    return doc


def build_from_md(src, dst, body_size=12, line_numbers=True, inline_figures=False):
    doc = setup_doc(line_numbers=line_numbers)
    raw = Path(src).read_text(encoding="utf-8")
    blocks = re.split(r"\n\n+", raw.strip())
    inserted_figs = set()
    in_captions = False

    # Pre-extract figure captions if inline_figures
    fig_caps = {}
    if inline_figures:
        for blk in blocks:
            m = re.match(r"\*\*Fig\.\s+(\d+)\.\*\*\s*(.*)", blk.strip(), re.S)
            if m:
                fig_caps[int(m.group(1))] = blk.strip()

    for blk in blocks:
        lines = [l for l in blk.strip().split("\n") if l.strip()]
        if not lines:
            continue
        if lines[0].startswith("# "):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(10)
            add_inline_runs(p, lines[0][2:].strip(), size_pt=15, bold=True)
            continue
        if lines[0].startswith("## "):
            heading = lines[0][3:].strip()
            in_captions = heading.lower().startswith("figure caption")
            if inline_figures and in_captions:
                continue
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(12)
            p.paragraph_format.space_after = Pt(4)
            add_inline_runs(p, heading, size_pt=13, bold=True)
            continue
        if lines[0].startswith("### "):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(8)
            p.paragraph_format.space_after = Pt(3)
            add_inline_runs(p, lines[0][4:].strip(), size_pt=12, bold=True)
            continue
        if inline_figures and in_captions:
            continue
        if lines[0].startswith("|"):
            rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in lines]
            rows = [r for r in rows if not all(set(c) <= set("-: ") for c in r)]
            ncols = len(rows[0])
            fpt = 7.5 if ncols >= 10 else 9.5
            add_booktabs_table(doc, rows, total_twips=9360, font_pt=fpt)
            continue
        # Display equation block
        if len(lines) == 1 and lines[0].startswith("$$") and lines[0].endswith("$$"):
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(4)
            p.paragraph_format.space_after = Pt(4)
            add_omml(p, lines[0][2:-2].strip(), display=True)
            continue
        # Bullet list
        if lines[0].startswith("- ") or re.match(r"^\d+\.\s", lines[0]):
            for l in lines:
                p = doc.add_paragraph()
                p.paragraph_format.left_indent = Inches(0.25)
                p.paragraph_format.space_after = Pt(3)
                add_inline_runs(p, l.strip(), size_pt=body_size)
            continue
        # Normal paragraph (single joined line — no hard-wrap!)
        text = " ".join(l.strip() for l in lines)
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(6)
        sz = 10 if in_captions or text.startswith("*Table ") else body_size
        add_inline_runs(p, text, size_pt=sz)

        # Inline figure insertion right after first-citing paragraph
        if inline_figures:
            for fm in re.finditer(r"Fig\.\s+(\d+)", text):
                fn = int(fm.group(1))
                if fn not in inserted_figs and (DIR / "FIGURES" / f"Figure_{fn}.png").exists():
                    inserted_figs.add(fn)
                    ip = doc.add_paragraph()
                    ip.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    ip.paragraph_format.space_before = Pt(6)
                    ip.paragraph_format.space_after = Pt(2)
                    ip.add_run().add_picture(str(DIR / "FIGURES" / f"Figure_{fn}.png"), width=Inches(6.2))
                    if fn in fig_caps:
                        cp = doc.add_paragraph()
                        cp.paragraph_format.space_after = Pt(8)
                        add_inline_runs(cp, fig_caps[fn], size_pt=10)

    doc.save(dst)
    strip_theme_xml_post(Path(dst))
    print(f"Wrote {dst}")


def run_qc(md_path, docx_path):
    raw = Path(md_path).read_text(encoding="utf-8")
    # 1. Abstract word count
    abs_m = re.search(r"## Abstract\n+(.*?)\n+\*\*Keywords:", raw, re.S)
    abs_words = len(abs_m.group(1).split()) if abs_m else -1
    # 2. Body word count (1. Introduction through end of 6. Conclusion)
    body_m = re.search(r"(## 1\. Introduction.*?)(?=\n## CRediT)", raw, re.S)
    body_words = len(body_m.group(1).split()) if body_m else -1
    # 3. Statement of Significance word count
    sos_m = re.search(r"### Statement of Significance\n+(.*?)(?=\n## 2\. Related Work)", raw, re.S)
    sos_cells = [l.split("|")[2].strip() for l in sos_m.group(1).splitlines() if l.startswith("| **")]
    sos_words = sum(len(c.split()) for c in sos_cells)
    # 4. Citation order & completeness
    pre_refs = raw.split("## References")[0]
    seen = []
    for m in re.finditer(r"\[(\d+(?:[–,-]\d+)*)\]", pre_refs):
        for tok in m.group(1).split(","):
            if "–" in tok or "-" in tok:
                a, b = re.split(r"[–-]", tok)
                for n in range(int(a), int(b) + 1):
                    if n not in seen:
                        seen.append(n)
            else:
                n = int(tok)
                if n not in seen:
                    seen.append(n)
    refs_sec = raw.split("## References")[1].split("## Tables")[0]
    ref_nums = [int(m.group(1)) for m in re.finditer(r"^\[(\d+)\]\s", refs_sec, re.M)]
    # 5. Figures/Tables citations
    fig_cites = sorted(set(int(m.group(1)) for m in re.finditer(r"\bFig\.\s+(\d+)", body_m.group(1))))
    tab_cites = sorted(set(int(m.group(1)) for m in re.finditer(r"\bTable\s+(\d+)", body_m.group(1))))
    sfig_cites = sorted(set(int(m.group(1)) for m in re.finditer(r"Supplementary Fig\.\s+S(\d+)", body_m.group(1))))
    stab_cites = sorted(set(int(m.group(1)) for m in re.finditer(r"Supplementary Table\s+S(\d+)", body_m.group(1))))
    # 6. First-person plural check
    we_hits = re.findall(r"\b(?:we|We|our|Our|us)\b", pre_refs)
    # 7. CJK check
    cjk_hits = re.findall(r"[\u3000-\u9fff\uff00-\uffef]", raw)
    # 8. DOCX run newline + theme-attr + OMML count check
    doc = Document(docx_path)
    nl_runs = sum(1 for p in doc.paragraphs for r in p.runs if "\n" in r.text or "\r" in r.text)
    with zipfile.ZipFile(docx_path) as z:
        doc_xml = z.read("word/document.xml").decode("utf-8")
        styles_xml = z.read("word/styles.xml").decode("utf-8")
        theme_xml = z.read("word/theme/theme1.xml").decode("utf-8")
    omml_cnt = doc_xml.count("<m:oMath")
    theme_attrs = len(re.findall(r'Theme="', doc_xml + styles_xml))
    bad_theme_fonts = re.findall(r'typeface="(?:Calibri|Cambria|Aptos)[^"]*"', theme_xml)

    print("=== JBI MANUSCRIPT QC ===")
    print(f"Abstract words: {abs_words} (limit <= 300) -> {'PASS' if abs_words <= 300 else 'FAIL'}")
    print(f"Body words (Sec 1-6): {body_words} (limit <= 6000) -> {'PASS' if body_words <= 6000 else 'FAIL'}")
    print(f"Statement of Significance words: {sos_words} (limit <= 150) -> {'PASS' if sos_words <= 150 else 'FAIL'}")
    print(f"Refs cited: {len(seen)} | Refs listed: {len(ref_nums)} | Strict first-appearance order: {seen == list(range(1, len(ref_nums)+1))}")
    if seen != list(range(1, len(ref_nums) + 1)):
        print("  seen order:", seen)
    print(f"Main Figs cited: {fig_cites} | Main Tables cited: {tab_cites} (total={len(fig_cites)+len(tab_cites)} <= 8)")
    print(f"Supp Figs cited: {sfig_cites} | Supp Tables cited: {stab_cites}")
    print(f"First-person plural (we/our/us) hits: {len(we_hits)} {we_hits}")
    print(f"CJK 2-byte chars: {len(cjk_hits)}")
    print(f"DOCX run newlines: {nl_runs} | OMML equations: {omml_cnt} | Theme attrs: {theme_attrs} | Bad theme fonts: {bad_theme_fonts}")


if __name__ == "__main__":
    build_from_md(DIR / "MAIN_MANUSCRIPT_JBI.md", DIR / "MAIN_MANUSCRIPT_JBI.docx", body_size=12, line_numbers=True, inline_figures=False)
    build_from_md(DIR / "MAIN_MANUSCRIPT_JBI.md", DIR / "MAIN_MANUSCRIPT_JBI_INLINE.docx", body_size=12, line_numbers=True, inline_figures=True)
    build_from_md(DIR / "COVER_LETTER_JBI.md", DIR / "COVER_LETTER_JBI.docx", body_size=12, line_numbers=False)
    build_from_md(DIR / "TABLES/Statement_of_Significance.md", DIR / "TABLES/Statement_of_Significance.docx", body_size=11, line_numbers=False)
    build_from_md(DIR / "TABLES/Table_1_STUP_recovery_levels.md", DIR / "TABLES/Table_1_STUP_recovery_levels.docx", body_size=11, line_numbers=False)
    build_from_md(DIR / "TABLES/Table_2_state_of_the_art_comparison.md", DIR / "TABLES/Table_2_state_of_the_art_comparison.docx", body_size=10, line_numbers=False)
    build_from_md(DIR / "SUPPLEMENTARY/SUPPLEMENTARY_MATERIAL_JBI.md", DIR / "SUPPLEMENTARY/SUPPLEMENTARY_MATERIAL_JBI.docx", body_size=11, line_numbers=False)
    run_qc(DIR / "MAIN_MANUSCRIPT_JBI.md", DIR / "MAIN_MANUSCRIPT_JBI.docx")
