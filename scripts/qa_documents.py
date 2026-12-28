#!/usr/bin/env python3
"""Basic structural QA for generated DOCX and PDF files.

Usage:
  python scripts/qa_documents.py file.docx [file.pdf ...]
Exit status is non-zero when a critical structural problem is found.
This does not replace visual inspection of rendered pages.
"""
from __future__ import annotations
import argparse
from pathlib import Path
from docx import Document
from pypdf import PdfReader

def inspect_docx(path: Path):
    doc = Document(path)
    text = "\n".join(p.text for p in doc.paragraphs)
    table_text = "\n".join(cell.text for table in doc.tables for row in table.rows for cell in row.cells)
    combined = (text + "\n" + table_text).strip()
    issues = []
    if not combined:
        issues.append("No readable text was found.")
    if path.stat().st_size < 5000:
        issues.append("File is unusually small; verify that content was generated.")
    return {"format":"DOCX","size":path.stat().st_size,"paragraphs":len(doc.paragraphs),"tables":len(doc.tables),"characters":len(combined),"issues":issues}

def inspect_pdf(path: Path):
    reader = PdfReader(str(path))
    pages = reader.pages
    texts = [(page.extract_text() or "").strip() for page in pages]
    issues = []
    if not pages:
        issues.append("PDF contains no pages.")
    if not any(texts):
        issues.append("No extractable text found; if this is an intentional image-only PDF, document that limitation.")
    blank = [i+1 for i, text in enumerate(texts) if not text]
    if blank:
        issues.append("Pages with no extractable text: " + ", ".join(map(str, blank)))
    if path.stat().st_size < 1000:
        issues.append("File is unusually small; verify that content was generated.")
    return {"format":"PDF","size":path.stat().st_size,"pages":len(pages),"characters":sum(map(len,texts)),"issues":issues}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path)
    args = parser.parse_args()
    failed = False
    for path in args.files:
        if not path.is_file():
            print(f"FAIL {path}: file not found"); failed = True; continue
        try:
            ext = path.suffix.lower()
            result = inspect_docx(path) if ext == ".docx" else inspect_pdf(path) if ext == ".pdf" else None
            if result is None:
                print(f"SKIP {path}: unsupported extension"); continue
            status = "FAIL" if result["issues"] else "PASS"
            failed |= bool(result["issues"])
            print(f"{status} {path}: " + "; ".join(f"{k}={v}" for k,v in result.items() if k not in ("format","issues")))
            for issue in result["issues"]:
                print("  - " + issue)
        except Exception as exc:
            failed = True
            print(f"FAIL {path}: {type(exc).__name__}: {exc}")
    raise SystemExit(1 if failed else 0)

if __name__ == "__main__":
    main()
