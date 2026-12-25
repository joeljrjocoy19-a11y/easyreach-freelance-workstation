#!/usr/bin/env python3
"""Create a simple editable DOCX from a UTF-8 text/Markdown-like file.

Usage:
  python scripts/generate_docx.py input.md output.docx

This is a basic text-to-Word utility, not a page-layout/design engine.
"""
from pathlib import Path
import sys
from docx import Document
from docx.shared import Inches, Pt

def main():
    if len(sys.argv) != 3:
        raise SystemExit("Usage: python scripts/generate_docx.py input.md output.docx")
    source = Path(sys.argv[1])
    target = Path(sys.argv[2])
    if not source.is_file():
        raise SystemExit(f"Input file not found: {source}")

    doc = Document()
    section = doc.sections[0]
    section.top_margin = Inches(0.75)
    section.bottom_margin = Inches(0.75)
    section.left_margin = Inches(0.85)
    section.right_margin = Inches(0.85)

    normal = doc.styles["Normal"]
    normal.font.name = "Aptos"
    normal.font.size = Pt(10.5)

    for raw in source.read_text(encoding="utf-8").splitlines():
        line = raw.rstrip()
        if not line:
            doc.add_paragraph("")
        elif line.startswith("# "):
            doc.add_heading(line[2:].strip(), level=1)
        elif line.startswith("## "):
            doc.add_heading(line[3:].strip(), level=2)
        elif line.startswith("### "):
            doc.add_heading(line[4:].strip(), level=3)
        elif line.startswith("- ") or line.startswith("* "):
            doc.add_paragraph(line[2:].strip(), style="List Bullet")
        elif len(line) > 3 and line[0].isdigit() and line[1:3] == ". ":
            doc.add_paragraph(line[3:].strip(), style="List Number")
        elif line == "---":
            p = doc.add_paragraph()
            p.add_run("─" * 40)
        else:
            # Basic bold-marker cleanup; Word styling is intentionally minimal.
            doc.add_paragraph(line.replace("**", "").replace("`", ""))
    target.parent.mkdir(parents=True, exist_ok=True)
    doc.save(target)
    print(f"Created: {target}")

if __name__ == "__main__":
    main()
