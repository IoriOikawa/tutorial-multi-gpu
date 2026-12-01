"""Render the English/Japanese cheatsheets from shared commands and prose.

Requires ReportLab and embeddable TrueType fonts. See README.md for font options.
Only PDF layout is executed; the displayed debugging commands are never run.
"""
from pathlib import Path
from xml.sax.saxutils import escape
import argparse
import json
import os
import re
import subprocess

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Flowable, Paragraph, Table, TableStyle


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    source = Path(__file__).resolve().parent
    commands = json.loads((source / "commands.json").read_text())
    args.output_dir.mkdir(parents=True, exist_ok=True)
    report = []
    for language in ("en", "ja"):
        content = json.loads((source / f"content.{language}.json").read_text())
        register_fonts(language)
        for kind, basename in [("gpu", "SC26_GPU_Debugging_Profiling_Cheatsheet"), ("ucx", "UCX_Debugging_Cheatsheet_SC26")]:
            path = args.output_dir / f"{basename}.{language}.pdf"
            pdf = canvas.Canvas(str(path), pagesize=A4, pageCompression=1, invariant=1)
            pdf.setTitle(content[kind][0]["title"])
            pdf.setAuthor("IoriOikawa - AI-assisted study-note translations")
            pdf.setSubject(f"{language} translation of supplied Chinese SC26 field notes; commands not revalidated")
            for index, page in enumerate(content[kind], 1):
                result = render_page(pdf, page, commands, language, content["footer"], index, len(content[kind]))
                report.append({"file": path.name, "page": index, **result})
                pdf.showPage()
            pdf.save()
            print(path.name)
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(report, indent=2) + "\n")


INK = colors.HexColor("#18384b")
TEAL = colors.HexColor("#00838a")
MUTED = colors.HexColor("#536c80")
PALE = colors.HexColor("#edf4f7")
RULE = colors.HexColor("#bad1dd")
BODY_FONT = "BodyEN"
BODY_BOLD = "BodyENBold"
LANGUAGE = "en"


def font_path(variable, family):
    if os.environ.get(variable):
        path = Path(os.environ[variable])
    else:
        try:
            path = Path(subprocess.check_output(["fc-match", "-f", "%{file}", family], text=True))
        except (FileNotFoundError, subprocess.CalledProcessError) as error:
            raise RuntimeError(f"Set {variable} to an embeddable TrueType font file.") from error
    if not path.is_file():
        raise FileNotFoundError(f"Font file for {variable} is missing; set that environment variable.")
    return path


def register_fonts(language):
    global BODY_FONT, BODY_BOLD, LANGUAGE
    LANGUAGE = language
    BODY_FONT = "BodyJA" if language == "ja" else "BodyEN"
    BODY_BOLD = BODY_FONT + "Bold"
    regular = font_path("SC26_LATIN_FONT", "Arial:style=Regular")
    bold = font_path("SC26_LATIN_BOLD_FONT", "Arial:style=Bold")
    mono = font_path("SC26_MONO_FONT", "Andale Mono")
    pdfmetrics.registerFont(TTFont("Latin", str(regular)))
    pdfmetrics.registerFont(TTFont("LatinBold", str(bold)))
    pdfmetrics.registerFont(TTFont("Mono", str(mono)))
    if language == "ja":
        regular = font_path("SC26_JAPANESE_FONT", "BIZ UDGothic:style=Regular")
        bold = font_path("SC26_JAPANESE_BOLD_FONT", "BIZ UDGothic:style=Bold")
        index = int(os.environ.get("SC26_JAPANESE_BOLD_INDEX", "1" if bold.suffix.lower() == ".ttc" else "0"))
        pdfmetrics.registerFont(TTFont(BODY_FONT, str(regular), subfontIndex=0))
        pdfmetrics.registerFont(TTFont(BODY_BOLD, str(bold), subfontIndex=index))
    else:
        pdfmetrics.registerFont(TTFont(BODY_FONT, str(regular)))
        pdfmetrics.registerFont(TTFont(BODY_BOLD, str(bold)))
    pdfmetrics.registerFontFamily(BODY_FONT, normal=BODY_FONT, bold=BODY_BOLD, italic=BODY_FONT, boldItalic=BODY_BOLD)
    if language == "ja":
        for name in (BODY_FONT, BODY_BOLD):
            if any(ord(char) not in pdfmetrics.getFont(name).face.charWidths for char in "日本語検証"):
                raise ValueError("The selected Japanese font lacks Japanese glyphs; set a Japanese TrueType font.")


def rich_text(text):
    return text.replace("<code>", '<font name="Mono">').replace("</code>", "</font>")


def paragraph(text, size=8.15, leading=None, bold=False, color=INK):
    style = ParagraphStyle(
        "note", fontName=BODY_BOLD if bold else BODY_FONT, fontSize=size,
        leading=leading or size * 1.30, textColor=color, alignment=TA_LEFT,
        wordWrap="CJK" if LANGUAGE == "ja" else None, splitLongWords=True, allowWidows=0, allowOrphans=0,
    )
    return Paragraph(rich_text(text), style)


class CodeBox(Flowable):
    def __init__(self, text, width, scale):
        Flowable.__init__(self)
        self.lines = text.splitlines()
        longest = max(pdfmetrics.stringWidth(line, "Mono", 1) for line in self.lines)
        self.size = min(7.15 * scale, (width - 15) / max(longest, 1))
        self.leading = self.size * 1.26
        self.width = width
        self.height = self.leading * len(self.lines) + 11
        if self.size < 6:
            raise ValueError("A code line is too long for legible output; reflow its shell continuation.")

    def draw(self):
        pdf = self.canv
        pdf.setFillColor(PALE)
        pdf.rect(0, 0, self.width, self.height, fill=1, stroke=0)
        pdf.setFillColor(TEAL)
        pdf.rect(0, 0, 1.4, self.height, fill=1, stroke=0)
        pdf.setFillColor(INK)
        pdf.setFont("Mono", self.size)
        baseline = self.height - 6 - self.size
        for line in self.lines:
            pdf.drawString(7, baseline, line)
            baseline -= self.leading


def note_box(text, width, scale):
    body = paragraph(text, 8.05 * scale)
    table = Table([[body]], colWidths=[width])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), PALE),
        ("BOX", (0, 0), (-1, -1), 0.5, RULE),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    return table


def column_items(blocks, commands, width, scale):
    items = []
    for kind, value in blocks:
        gap = 4.1 * scale
        if kind == "h3":
            flow = paragraph(escape(value), 11.0 * scale, leading=13.2 * scale, bold=True, color=TEAL)
            gap = 4.8 * scale
        elif kind == "label":
            flow = paragraph(escape(value), 8.4 * scale, bold=True)
        elif kind == "p":
            flow = paragraph(value, 8.15 * scale)
        elif kind == "callout":
            flow = note_box(value, width, scale)
        elif kind == "code":
            flow = CodeBox(commands[value], width, scale)
        elif kind == "rows":
            data = [[paragraph(escape(label), 7.8 * scale, bold=True), paragraph(description, 7.8 * scale)] for label, description in value]
            first_width = width * (0.32 if max(len(label) for label, _ in value) < 14 else 0.39)
            flow = Table(data, colWidths=[first_width, width - first_width])
            flow.setStyle(TableStyle([
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 2),
                ("RIGHTPADDING", (0, 0), (-1, -1), 3),
                ("TOPPADDING", (0, 0), (-1, -1), 2),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
                ("LINEBELOW", (0, 0), (-1, -1), 0.4, RULE),
            ]))
        else:
            raise ValueError("Unknown content block type.")
        _, height = flow.wrap(width, 2000)
        items.append((flow, height, gap))
    return items


def draw_items(pdf, items, x, y):
    for flow, height, gap in items:
        y -= height
        flow.drawOn(pdf, x, y)
        y -= gap
    return y


def render_page(pdf, page, commands, language, footer, number, total):
    width, height = A4
    margin = 32
    full = width - margin * 2
    column = (full - 17) / 2
    pdf.setFillColor(TEAL)
    pdf.setFont("LatinBold", 8)
    pdf.drawString(margin, height - 35, page["eyebrow"])
    title = paragraph(escape(page["title"]), 22 if language == "en" else 21, bold=True)
    _, title_h = title.wrap(full, 100)
    title.drawOn(pdf, margin, height - 45 - title_h)
    subtitle = paragraph(escape(page["subtitle"]), 8, color=MUTED)
    _, sub_h = subtitle.wrap(full, 60)
    subtitle_y = height - 52 - title_h - sub_h
    subtitle.drawOn(pdf, margin, subtitle_y)
    strap = paragraph(escape(page["strap"]), 8.0, color=colors.white)
    _, strap_h = strap.wrap(full - 12, 60)
    strap_y = subtitle_y - 10 - strap_h - 9
    pdf.setFillColor(INK)
    pdf.rect(margin, strap_y, full, strap_h + 9, fill=1, stroke=0)
    strap.drawOn(pdf, margin + 6, strap_y + 4.5)
    top = strap_y - 10

    notes = paragraph(page["notes"], 6.65, leading=8.8, color=MUTED)
    _, notes_h = notes.wrap(full, 120)
    notes_y = 42
    bottom = notes_y + notes_h + 12
    final_callout = None
    if page.get("bottom"):
        final_callout = note_box(page["bottom"], full, 1)
        _, callout_h = final_callout.wrap(full, 200)
        bottom += callout_h + 9

    chosen = None
    for scale in (1.00, 0.98, 0.96, 0.94, 0.92, 0.90, 0.88):
        left = column_items(page["left"], commands, column, scale)
        right = column_items(page["right"], commands, column, scale)
        used = max(sum(h + gap for _, h, gap in side) for side in (left, right))
        if used <= top - bottom:
            chosen = (scale, left, right, used)
            break
    if chosen is None:
        raise ValueError(f"Page {number} ({language}) overflows; revise spacing without dropping content.")
    scale, left, right, used = chosen
    draw_items(pdf, left, margin, top)
    draw_items(pdf, right, margin + column + 17, top)
    if final_callout:
        final_callout.drawOn(pdf, margin, notes_y + notes_h + 12)
    notes.drawOn(pdf, margin, notes_y)
    pdf.setStrokeColor(RULE)
    pdf.setLineWidth(0.55)
    pdf.line(margin, notes_y + notes_h + 4, width - margin, notes_y + notes_h + 4)
    pdf.setFont("Latin", 6.6)
    pdf.setFillColor(MUTED)
    pdf.drawString(margin, 22, footer)
    pdf.drawRightString(width - margin, 22, f"{number} / {total}")
    code_sizes = [item.size for side in (left, right) for item, _, _ in side if isinstance(item, CodeBox)]
    return {"body_pt": round(8.15 * scale, 3), "min_code_pt": round(min(code_sizes), 3), "spare_vertical_pt": round(top - bottom - used, 3)}


if __name__ == "__main__":
    main()
