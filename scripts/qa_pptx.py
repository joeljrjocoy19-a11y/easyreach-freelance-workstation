#!/usr/bin/env python3
"""Structural QA for editable PowerPoint files. Visual inspection remains required."""
from __future__ import annotations
import argparse
from pathlib import Path
from pptx import Presentation

def inspect(path):
    prs=Presentation(path); issues=[]; slide_summaries=[]
    if not prs.slides: issues.append("Presentation contains no slides.")
    for i,slide in enumerate(prs.slides,1):
        texts=[]; images=0; tables=0; charts=0
        for shape in slide.shapes:
            if getattr(shape,"has_text_frame",False):
                text=shape.text.strip()
                if text: texts.append(text)
            if getattr(shape,"shape_type",None)==13: images+=1
            if getattr(shape,"has_table",False): tables+=1
            if getattr(shape,"has_chart",False): charts+=1
        if not texts and not images and not tables and not charts:
            issues.append(f"Slide {i} appears empty.")
        for shape in slide.shapes:
            if shape.left < 0 or shape.top < 0 or shape.left+shape.width > prs.slide_width or shape.top+shape.height > prs.slide_height:
                issues.append(f"Slide {i}: shape '{getattr(shape,'name','unnamed')}' extends beyond slide bounds.")
        slide_summaries.append({"slide":i,"text_chars":sum(map(len,texts)),"images":images,"tables":tables,"charts":charts})
    if path.stat().st_size < 5000: issues.append("File is unusually small; verify generated content.")
    return {"slides":len(prs.slides),"size":path.stat().st_size,"slide_summaries":slide_summaries,"issues":issues}

def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument("files",nargs="+",type=Path); args=ap.parse_args(); failed=False
    for path in args.files:
        if not path.is_file(): print(f"FAIL {path}: file not found"); failed=True; continue
        try:
            result=inspect(path); status="FAIL" if result["issues"] else "PASS"; failed |= bool(result["issues"])
            print(f"{status} {path}: {result['slides']} slides, {result['size']} bytes")
            for issue in result["issues"]: print("  - "+issue)
        except Exception as exc: failed=True; print(f"FAIL {path}: {type(exc).__name__}: {exc}")
    raise SystemExit(1 if failed else 0)
if __name__=="__main__": main()
