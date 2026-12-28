#!/usr/bin/env python3
"""Generate a clean A4/Letter PDF from a practical Markdown subset.

Usage:
  python scripts/generate_pdf.py input.md output.pdf [--title TITLE] [--author AUTHOR] [--page-size A4|LETTER]
Requires reportlab. Supported: headings, paragraphs, lists, simple pipe tables,
horizontal rules, blockquotes, and inline **bold**, *italic*, and `code`.
"""
from __future__ import annotations
import argparse
import html
import re
from pathlib import Path
from xml.sax.saxutils import escape
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.lib.pagesizes import A4, LETTER
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable, KeepTogether

def inline_markup(text: str) -> str:
    value = escape(text)
    value = re.sub(r"`(.+?)`", r'<font name="Courier" size="8">\1</font>', value)
    value = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", value)
    value = re.sub(r"\*(.+?)\*", r"<i>\1</i>", value)
    return value

def is_separator(line: str) -> bool:
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    return bool(cells) and all(re.fullmatch(r":?-{3,}:?", c or "") for c in cells)

def read_table(lines, start):
    rows, i = [], start
    while i < len(lines) and "|" in lines[i] and lines[i].strip():
        if not is_separator(lines[i]):
            rows.append([inline_markup(c.strip()) for c in lines[i].strip().strip("|").split("|")])
        i += 1
    return rows, i

def make_styles():
    base = getSampleStyleSheet()
    base.add(ParagraphStyle(name="ERTitle", parent=base["Title"], fontName="Helvetica-Bold", fontSize=23, leading=28, textColor=colors.HexColor("#17243C"), alignment=TA_LEFT, spaceAfter=15))
    base.add(ParagraphStyle(name="ERH1", parent=base["Heading1"], fontName="Helvetica-Bold", fontSize=17, leading=21, textColor=colors.HexColor("#17243C"), spaceBefore=13, spaceAfter=7, keepWithNext=True))
    base.add(ParagraphStyle(name="ERH2", parent=base["Heading2"], fontName="Helvetica-Bold", fontSize=13, leading=17, textColor=colors.HexColor("#3157B7"), spaceBefore=10, spaceAfter=5, keepWithNext=True))
    base.add(ParagraphStyle(name="ERH3", parent=base["Heading3"], fontName="Helvetica-Bold", fontSize=10.5, leading=14, textColor=colors.HexColor("#45516A"), spaceBefore=8, spaceAfter=4, keepWithNext=True))
    base.add(ParagraphStyle(name="ERBody", parent=base["BodyText"], fontName="Helvetica", fontSize=9.5, leading=14, textColor=colors.HexColor("#232D3E"), spaceAfter=6, splitLongWords=1))
    base.add(ParagraphStyle(name="ERQuote", parent=base["BodyText"], fontName="Helvetica-Oblique", fontSize=9, leading=13, textColor=colors.HexColor("#58657D"), leftIndent=12, borderColor=colors.HexColor("#D9E1F0"), borderWidth=1, borderPadding=7, spaceBefore=4, spaceAfter=8))
    base.add(ParagraphStyle(name="ERTableHeader", parent=base["BodyText"], fontName="Helvetica-Bold", fontSize=8, leading=11, textColor=colors.white))
    base.add(ParagraphStyle(name="ERTableCell", parent=base["BodyText"], fontName="Helvetica", fontSize=8, leading=11, textColor=colors.HexColor("#232D3E")))
    return base

def footer(canvas, doc, title):
    canvas.saveState()
    width, height = doc.pagesize
    canvas.setStrokeColor(colors.HexColor("#E6EAF1"))
    canvas.line(doc.leftMargin, 14*mm, width-doc.rightMargin, 14*mm)
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#68738A"))
    canvas.drawString(doc.leftMargin, 9*mm, title[:90])
    canvas.drawRightString(width-doc.rightMargin, 9*mm, f"Page {doc.page}")
    canvas.restoreState()

def build_pdf(source: Path, target: Path, title: str | None, author: str | None, page_size: str):
    content = source.read_text(encoding="utf-8-sig").splitlines()
    size = A4 if page_size == "A4" else LETTER
    resolved_title = title or source.stem.replace("_", " ").replace("-", " ").title()
    styles = make_styles()
    story = []
    i = 0
    first_heading = True
    while i < len(content):
        line = content[i].strip()
        if not line:
            story.append(Spacer(1, 3))
        elif line == "---":
            story.append(HRFlowable(width="100%", thickness=0.7, color=colors.HexColor("#D9E1F0"), spaceBefore=4, spaceAfter=8))
        elif line.startswith("|") and i + 1 < len(content) and "|" in content[i+1] and is_separator(content[i+1]):
            rows, i = read_table(content, i)
            if rows:
                cols = max(len(row) for row in rows)
                normalized = [[Paragraph(cell, styles["ERTableHeader"] if ri == 0 else styles["ERTableCell"]) for cell in (row + [""]*(cols-len(row)))] for ri, row in enumerate(rows)]
                table = Table(normalized, repeatRows=1, hAlign="LEFT")
                table.setStyle(TableStyle([
                    ("BACKGROUND",(0,0),(-1,0),colors.HexColor("#17243C")),
                    ("TEXTCOLOR",(0,0),(-1,0),colors.white),
                    ("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),
                    ("FONTNAME",(0,1),(-1,-1),"Helvetica"),
                    ("FONTSIZE",(0,0),(-1,-1),8),
                    ("LEADING",(0,0),(-1,-1),11),
                    ("GRID",(0,0),(-1,-1),0.4,colors.HexColor("#D9E1F0")),
                    ("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,colors.HexColor("#F3F6FB")]),
                    ("VALIGN",(0,0),(-1,-1),"TOP"),
                    ("LEFTPADDING",(0,0),(-1,-1),6),("RIGHTPADDING",(0,0),(-1,-1),6),
                    ("TOPPADDING",(0,0),(-1,-1),5),("BOTTOMPADDING",(0,0),(-1,-1),5)
                ]))
                story.append(table); story.append(Spacer(1, 8))
            continue
        elif line.startswith("### "):
            story.append(Paragraph(inline_markup(line[4:]), styles["ERH3"]))
        elif line.startswith("## "):
            story.append(Paragraph(inline_markup(line[3:]), styles["ERH2"]))
        elif line.startswith("# "):
            style = styles["ERTitle"] if first_heading else styles["ERH1"]
            story.append(Paragraph(inline_markup(line[2:]), style))
            first_heading = False
        elif line.startswith("> "):
            story.append(Paragraph(inline_markup(line[2:]), styles["ERQuote"]))
        elif re.match(r"^[-*] ", line):
            story.append(Paragraph("&#8226;&nbsp;&nbsp;" + inline_markup(line[2:]), styles["ERBody"]))
        elif re.match(r"^\d+[.)] ", line):
            match = re.match(r"^(\d+[.)])\s+(.*)$", line)
            story.append(Paragraph(escape(match.group(1)) + "&nbsp;&nbsp;" + inline_markup(match.group(2)), styles["ERBody"]))
        else:
            story.append(Paragraph(inline_markup(line), styles["ERBody"]))
        i += 1

    target.parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(str(target), pagesize=size, rightMargin=18*mm, leftMargin=18*mm, topMargin=19*mm, bottomMargin=21*mm, title=resolved_title, author=author or "EasyReach Digital Studio", subject="Generated from approved project content")
    doc.build(story, onFirstPage=lambda c,d: footer(c,d,resolved_title), onLaterPages=lambda c,d: footer(c,d,resolved_title))
    return target.stat().st_size

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--title")
    parser.add_argument("--author")
    parser.add_argument("--page-size", choices=["A4","LETTER"], default="A4")
    args = parser.parse_args()
    if not args.input.is_file():
        parser.error(f"Input file not found: {args.input}")
    size = build_pdf(args.input, args.output, args.title, args.author, args.page_size)
    print(f"Created {args.output} ({size} bytes; {args.page_size})")

if __name__ == "__main__":
    main()
