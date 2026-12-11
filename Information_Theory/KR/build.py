import re
from pathlib import Path

from PIL import Image
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (Image as RLImage, KeepTogether, PageBreak, Paragraph, SimpleDocTemplate, Spacer,
                                Table, TableStyle)
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

HERE = Path(__file__).parent
NAME = "Лунгул Денис ШІ-23 КР"
FONT_DIR = Path("/System/Library/Fonts/Supplemental")
SIZE = 12
TEXT_WIDTH_CM = 21 - 2.5 - 1.5

TITLE = [
    ("МІНІСТЕРСТВО ОСВІТИ І НАУКИ УКРАЇНИ", 0),
    ("НАЦІОНАЛЬНИЙ УНІВЕРСИТЕТ «ЛЬВІВСЬКА ПОЛІТЕХНІКА»", 0),
    ("Інститут комп'ютерних наук та інформаційних технологій", 0),
    ("Кафедра систем штучного інтелекту", 0),
    ("", 5),
    ("<b>Контрольна робота</b>", 0),
    ("з дисципліни «Теорія інформації»", 0),
]
SIGN = ["Виконав:", "студ. гр. ШІ-23", "Лунгул Денис", "", "Викладач:", "Матвійчук Я. М."]


def blocks(text):
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
        elif line.startswith("# "):
            yield "h1", line[2:]
            i += 1
        elif line.startswith("## "):
            yield "h2", line[3:]
            i += 1
        elif line.startswith("$$ "):
            yield "formula", line[3:]
            i += 1
        elif line.startswith("!["):
            m = re.match(r"!\[(.*)\]\((.*)\)\{(.*)\}", line)
            yield "image", (m.group(1), HERE / m.group(2), float(m.group(3)))
            i += 1
        elif line.startswith("Таблиця ") and i + 1 < len(lines) and not lines[i + 1].strip():
            yield "caption", line
            i += 1
        elif line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                if not re.match(r"^\|[-| ]+\|$", lines[i]):
                    rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            yield "table", rows
        elif line.startswith("- "):
            yield "item", line[2:]
            i += 1
        else:
            yield "p", line
            i += 1


def inline_rl(s):
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"`(.+?)`", r"<font face='Courier'>\1</font>", s)
    s = re.sub(r"[₀-₉]+", lambda m: "<sub>" + "".join(str(ord(c) - 0x2080) for c in m.group()) + "</sub>", s)
    s = re.sub(r"\^\(([^)]+)\)", r"<super>\1</super>", s)
    s = re.sub(r"\^([0-9A-Za-z]+)", r"<super>\1</super>", s)
    s = re.sub(r"(?<=[A-Za-z])_([A-Za-z0-9]+)", r"<sub>\1</sub>", s)
    s = s.replace("⁴", "<super>4</super>").replace("⊕", "<font face='ArialUni'>⊕</font>")
    return s


def build_pdf(items, out):
    for style, file in [("", "Times New Roman.ttf"), ("B", "Times New Roman Bold.ttf"),
                        ("I", "Times New Roman Italic.ttf"), ("BI", "Times New Roman Bold Italic.ttf")]:
        pdfmetrics.registerFont(TTFont("TNR" + style, str(FONT_DIR / file)))
    pdfmetrics.registerFont(TTFont("ArialUni", str(FONT_DIR / "Arial Unicode.ttf")))
    pdfmetrics.registerFontFamily("TNR", normal="TNR", bold="TNRB", italic="TNRI", boldItalic="TNRBI")
    lead = SIZE * 1.25
    body = ParagraphStyle("body", fontName="TNR", fontSize=SIZE, leading=lead, alignment=TA_JUSTIFY,
                          firstLineIndent=1.0 * cm, spaceAfter=3)
    item = ParagraphStyle("item", parent=body, firstLineIndent=0, leftIndent=1.0 * cm, bulletIndent=0.45 * cm)
    h1 = ParagraphStyle("h1", fontName="TNRB", fontSize=SIZE + 2, leading=lead + 2, spaceBefore=10, spaceAfter=6,
                        alignment=TA_LEFT, keepWithNext=1)
    h2 = ParagraphStyle("h2", fontName="TNRB", fontSize=SIZE, leading=lead, spaceBefore=6, spaceAfter=3,
                        alignment=TA_LEFT, keepWithNext=1, firstLineIndent=1.0 * cm)
    center = ParagraphStyle("center", fontName="TNR", fontSize=SIZE, leading=lead, alignment=TA_CENTER)
    formula = ParagraphStyle("formula", parent=center, fontName="TNRI", spaceBefore=3, spaceAfter=6)
    caption = ParagraphStyle("caption", fontName="TNR", fontSize=SIZE - 1, leading=lead - 1, alignment=TA_CENTER,
                             spaceBefore=2, spaceAfter=8)
    tcaption = ParagraphStyle("tcaption", fontName="TNR", fontSize=SIZE, leading=lead, alignment=TA_LEFT,
                              spaceBefore=4, spaceAfter=3, keepWithNext=1)
    cell = ParagraphStyle("cell", fontName="TNR", fontSize=SIZE - 2, leading=SIZE, alignment=TA_CENTER)
    title_big = ParagraphStyle("tb", parent=center, fontSize=SIZE + 5, leading=SIZE + 9)
    sign = ParagraphStyle("sign", fontName="TNR", fontSize=SIZE + 1, leading=lead + 1, leftIndent=10 * cm)

    story = []
    for text, gap in TITLE:
        if gap:
            story.append(Spacer(1, gap * cm))
        else:
            story.append(Paragraph(text, title_big if "Контрольна" in text or "дисципліни" in text else center))
    story.append(Spacer(1, 4.5 * cm))
    story += [Paragraph(t or "&nbsp;", sign) for t in SIGN]
    story.append(Spacer(1, 5.2 * cm))
    story.append(Paragraph("Львів – 2026", center))
    story.append(PageBreak())

    for kind, val in items:
        if kind == "h1":
            story.append(Paragraph(inline_rl(val), h1))
        elif kind == "h2":
            story.append(Paragraph(inline_rl(val), h2))
        elif kind == "p":
            story.append(Paragraph(inline_rl(val), body))
        elif kind == "item":
            story.append(Paragraph(inline_rl(val), item, bulletText="–"))
        elif kind == "formula":
            story.append(Paragraph(inline_rl(val), formula))
        elif kind == "caption":
            story.append(Paragraph(inline_rl(val), tcaption))
        elif kind == "image":
            cap, path, frac = val
            w, h = Image.open(path).size
            width = frac * TEXT_WIDTH_CM * cm
            story.append(KeepTogether([RLImage(str(path), width=width, height=width * h / w),
                                       Paragraph(inline_rl(cap), caption)]))
        elif kind == "table":
            data = [[Paragraph(inline_rl(c), cell) for c in row] for row in val]
            first = max(len(r[0]) for r in val)
            ncol = len(val[0])
            total = TEXT_WIDTH_CM * cm
            w0 = min(3.2 * cm, max(1.2 * cm, first * 0.2 * cm))
            widths = [w0] + [(total - w0) / (ncol - 1)] * (ncol - 1)
            t = Table(data, colWidths=widths, repeatRows=1)
            t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.5, "black"),
                                   ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                                   ("TOPPADDING", (0, 0), (-1, -1), 1.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
                                   ("LEFTPADDING", (0, 0), (-1, -1), 2), ("RIGHTPADDING", (0, 0), (-1, -1), 2)]))
            story.append(t)
            story.append(Spacer(1, 6))

    def page_number(canvas, doc):
        if doc.page > 1:
            canvas.setFont("TNR", SIZE - 1)
            canvas.drawCentredString(A4[0] / 2, 1.2 * cm, str(doc.page))

    doc = SimpleDocTemplate(str(out), pagesize=A4, leftMargin=2.5 * cm, rightMargin=1.5 * cm, topMargin=1.8 * cm,
                            bottomMargin=2.0 * cm, title=NAME, author="Лунгул Денис")
    doc.build(story, onFirstPage=page_number, onLaterPages=page_number)


def add_runs(par, s, size=SIZE, italic=False):
    for part in re.split(r"(\*\*.+?\*\*|`.+?`|\^\([^)]+\)|\^[0-9A-Za-z]+|(?<=[A-Za-z])_[A-Za-z0-9]+)", s):
        if not part:
            continue
        if part.startswith("^"):
            run = par.add_run(part[1:].strip("()").replace("_", ""))
            run.font.superscript = True
        elif part.startswith("_"):
            run = par.add_run(part[1:])
            run.font.subscript = True
        elif part.startswith("**"):
            run = par.add_run(part[2:-2])
            run.bold = True
        elif part.startswith("`"):
            run = par.add_run(part[1:-1])
            run.font.name = "Courier New"
        else:
            run = par.add_run(part)
        run.font.size = Pt(size)
        run.italic = italic or None


def page_number_field(par):
    run = par.add_run()
    for tag, text in [("begin", None), (None, "PAGE"), ("end", None)]:
        if tag:
            el = OxmlElement("w:fldChar")
            el.set(qn("w:fldCharType"), tag)
        else:
            el = OxmlElement("w:instrText")
            el.set(qn("xml:space"), "preserve")
            el.text = text
        run._r.append(el)


def build_docx(items, out):
    d = Document()
    st = d.styles["Normal"]
    st.font.name = "Times New Roman"
    st.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    st.font.size = Pt(SIZE)
    st.paragraph_format.line_spacing = 1.15
    st.paragraph_format.space_after = Pt(3)
    sec = d.sections[0]
    sec.page_width, sec.page_height = Cm(21), Cm(29.7)
    sec.left_margin, sec.right_margin, sec.top_margin, sec.bottom_margin = Cm(2.5), Cm(1.5), Cm(1.8), Cm(2.0)
    sec.different_first_page_header_footer = True
    fp = sec.footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    page_number_field(fp)

    def centered(text, size=SIZE, bold=False, before=0):
        p = d.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(before)
        r = p.add_run(text)
        r.font.size = Pt(size)
        r.bold = bold or None
        return p

    for text, gap in TITLE:
        if gap:
            d.add_paragraph().paragraph_format.space_before = Pt(gap * 28)
        elif "Контрольна" in text:
            centered("Контрольна робота", SIZE + 5, True)
        elif "дисципліни" in text:
            centered(text, SIZE + 5)
        else:
            centered(text)
    d.add_paragraph().paragraph_format.space_before = Pt(110)
    for t in SIGN:
        p = d.add_paragraph()
        p.paragraph_format.left_indent = Cm(10)
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(t)
        r.font.size = Pt(SIZE + 1)
    centered("Львів – 2026", before=140)
    d.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

    for kind, val in items:
        if kind in ("h1", "h2"):
            p = d.add_paragraph()
            p.paragraph_format.keep_with_next = True
            p.paragraph_format.space_before = Pt(10 if kind == "h1" else 6)
            if kind == "h2":
                p.paragraph_format.first_line_indent = Cm(1)
            r = p.add_run(val)
            r.bold = True
            r.font.size = Pt(SIZE + 2 if kind == "h1" else SIZE)
        elif kind in ("p", "item"):
            p = d.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            if kind == "p":
                p.paragraph_format.first_line_indent = Cm(1)
                add_runs(p, val)
            else:
                p.paragraph_format.left_indent = Cm(1)
                p.paragraph_format.first_line_indent = Cm(-0.55)
                add_runs(p, "–  " + val)
        elif kind == "formula":
            p = d.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            add_runs(p, val, italic=True)
        elif kind == "caption":
            p = d.add_paragraph()
            p.paragraph_format.keep_with_next = True
            add_runs(p, val)
        elif kind == "image":
            cap, path, frac = val
            p = d.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.keep_with_next = True
            p.add_run().add_picture(str(path), width=Cm(frac * TEXT_WIDTH_CM))
            c = d.add_paragraph()
            c.alignment = WD_ALIGN_PARAGRAPH.CENTER
            add_runs(c, cap, size=SIZE - 1)
        elif kind == "table":
            t = d.add_table(rows=len(val), cols=len(val[0]))
            t.style = "Table Grid"
            t.alignment = WD_TABLE_ALIGNMENT.CENTER
            for r, row in enumerate(val):
                for c, text in enumerate(row):
                    cp = t.cell(r, c).paragraphs[0]
                    cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    cp.paragraph_format.space_after = Pt(0)
                    add_runs(cp, text, size=SIZE - 2)
            d.add_paragraph()
    d.save(out)


if __name__ == "__main__":
    items = list(blocks((HERE / "КР.md").read_text()))
    build_pdf(items, HERE / f"{NAME}.pdf")
    build_docx(items, HERE / f"{NAME}.docx")
