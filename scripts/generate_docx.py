#!/usr/bin/env python3
"""Generate a styled editable DOCX from Markdown-like project content.
Usage: python scripts/generate_docx.py input.md output.docx [--title TITLE] [--author AUTHOR]
Supports headings, paragraphs, bullets, numbered lists, simple pipe tables,
horizontal rules, blockquotes, and inline bold/italic/code. Complex Markdown and
image placement are not inferred; follow the approved page-by-page design guide.
"""
from __future__ import annotations
import argparse, re
from pathlib import Path
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

def inline(p, text):
    pattern = re.compile(r"(\*\*.+?\*\*|\*.+?\*|`.+?`)")
    pos = 0
    for m in pattern.finditer(text):
        if m.start() > pos: p.add_run(text[pos:m.start()])
        token=m.group()
        if token.startswith("**"): p.add_run(token[2:-2]).bold=True
        elif token.startswith("*"): p.add_run(token[1:-1]).italic=True
        else:
            r=p.add_run(token[1:-1]); r.font.name="Aptos Mono"; r.font.size=Pt(9)
        pos=m.end()
    if pos < len(text): p.add_run(text[pos:])

def separator(line):
    cells=[c.strip() for c in line.strip().strip("|").split("|")]
    return bool(cells) and all(re.fullmatch(r":?-{3,}:?", c or "") for c in cells)

def add_table(doc, rows):
    if not rows: return
    cols=max(map(len,rows))
    table=doc.add_table(rows=1, cols=cols)
    table.style="Table Grid"; table.alignment=WD_TABLE_ALIGNMENT.CENTER
    for ri,row in enumerate(rows):
        cells=table.rows[0].cells if ri==0 else table.add_row().cells
        for ci,cell in enumerate(cells):
            cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
            p=cell.paragraphs[0]; inline(p,row[ci] if ci<len(row) else "")
            tcPr=cell._tc.get_or_add_tcPr(); shd=OxmlElement("w:shd")
            shd.set(qn("w:fill"),"17243C" if ri==0 else ("F3F6FB" if ri%2==0 else "FFFFFF")); tcPr.append(shd)
            if ri==0:
                for run in p.runs: run.bold=True; run.font.color.rgb=RGBColor(255,255,255)
    doc.add_paragraph()

def add_page_field(p):
    p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    p.add_run("Page ")
    fld=OxmlElement("w:fldSimple"); fld.set(qn("w:instr"),"PAGE"); p._p.append(fld)

def build(source,target,title=None,author=None):
    lines=source.read_text(encoding="utf-8-sig").splitlines()
    doc=Document(); sec=doc.sections[0]
    sec.top_margin=Inches(.72); sec.bottom_margin=Inches(.72)
    sec.left_margin=Inches(.82); sec.right_margin=Inches(.82)
    normal=doc.styles["Normal"]; normal.font.name="Aptos"; normal.font.size=Pt(10.5)
    normal.font.color.rgb=RGBColor(35,45,62); normal.paragraph_format.space_after=Pt(6)
    for name,size,color in [("Title",25,"17243C"),("Heading 1",18,"17243C"),("Heading 2",14,"3157B7"),("Heading 3",11,"45516A")]:
        st=doc.styles[name]; st.font.name="Aptos Display"; st.font.size=Pt(size); st.font.bold=True; st.font.color.rgb=RGBColor.from_string(color); st.paragraph_format.keep_with_next=True
    header=sec.header.paragraphs[0]; header.text=title or source.stem.replace("_"," ").title(); header.alignment=WD_ALIGN_PARAGRAPH.RIGHT
    for r in header.runs: r.font.size=Pt(8); r.font.color.rgb=RGBColor(105,115,135)
    add_page_field(sec.footer.paragraphs[0])
    doc.core_properties.title=title or source.stem
    doc.core_properties.author=author or "EasyReach Digital Studio"
    i=0; first=True
    while i<len(lines):
        s=lines[i].strip()
        if not s: i+=1; continue
        if s.startswith("|") and i+1<len(lines) and "|" in lines[i+1] and separator(lines[i+1]):
            rows=[]; j=i
            while j<len(lines) and "|" in lines[j] and lines[j].strip():
                if not separator(lines[j]): rows.append([x.strip() for x in lines[j].strip().strip("|").split("|")])
                j+=1
            add_table(doc,rows); i=j; continue
        if s=="---":
            p=doc.add_paragraph("─"*48); p.paragraph_format.space_after=Pt(8)
        elif s.startswith("### "): inline(doc.add_heading(level=3),s[4:])
        elif s.startswith("## "): inline(doc.add_heading(level=2),s[3:])
        elif s.startswith("# "):
            p=doc.add_paragraph(style="Title" if first else "Heading 1"); inline(p,s[2:]); first=False
        elif s.startswith("> "):
            p=doc.add_paragraph(); p.paragraph_format.left_indent=Inches(.25); inline(p,s[2:])
            for r in p.runs: r.italic=True; r.font.color.rgb=RGBColor(88,101,125)
        elif re.match(r"^[-*] ",s): inline(doc.add_paragraph(style="List Bullet"),s[2:])
        elif re.match(r"^\d+[.)] ",s): inline(doc.add_paragraph(style="List Number"),re.sub(r"^\d+[.)] ","",s))
        else: inline(doc.add_paragraph(),s)
        i+=1
    target.parent.mkdir(parents=True,exist_ok=True); doc.save(target)
    return len(doc.paragraphs),len(doc.tables),target.stat().st_size

def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument("input",type=Path); ap.add_argument("output",type=Path); ap.add_argument("--title"); ap.add_argument("--author"); a=ap.parse_args()
    if not a.input.is_file(): ap.error(f"Input file not found: {a.input}")
    p,t,b=build(a.input,a.output,a.title,a.author)
    print(f"Created {a.output} ({b} bytes; {p} paragraphs; {t} tables)")
if __name__=="__main__": main()
