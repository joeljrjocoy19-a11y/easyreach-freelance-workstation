#!/usr/bin/env python3
"""Structural QA for XLSX files. Formula calculation and visual review remain external."""
import argparse
from pathlib import Path
from openpyxl import load_workbook
def inspect(path):
    wb=load_workbook(path,data_only=False); issues=[]; summaries=[]
    if not wb.sheetnames: issues.append("Workbook contains no worksheets.")
    for ws in wb.worksheets:
        formulas=sum(1 for row in ws.iter_rows() for c in row if isinstance(c.value,str) and c.value.startswith("="))
        if ws.max_row<1 or ws.max_column<1 or all(c.value is None for row in ws.iter_rows() for c in row): issues.append(f"Worksheet '{ws.title}' is empty.")
        if ws.max_row>1 and ws.max_column>1 and not ws.tables and ws.auto_filter.ref is None: issues.append(f"Worksheet '{ws.title}' has data but no filter/table; verify this is intentional.")
        summaries.append({"sheet":ws.title,"rows":ws.max_row,"columns":ws.max_column,"tables":len(ws.tables),"charts":len(ws._charts),"validations":len(ws.data_validations.dataValidation),"formulas":formulas})
    if path.stat().st_size<1500: issues.append("Workbook is unusually small; verify generated content.")
    return {"sheets":len(wb.worksheets),"size":path.stat().st_size,"summary":summaries,"issues":issues}
def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument("files",nargs="+",type=Path); args=ap.parse_args(); failed=False
    for p in args.files:
        if not p.is_file(): print(f"FAIL {p}: file not found"); failed=True; continue
        try:
            r=inspect(p); failed|=bool(r["issues"]); print(f"{'FAIL' if r['issues'] else 'PASS'} {p}: {r['sheets']} sheets, {r['size']} bytes")
            for s in r["summary"]: print("  - "+str(s))
            for issue in r["issues"]: print("  ! "+issue)
        except Exception as exc: failed=True; print(f"FAIL {p}: {type(exc).__name__}: {exc}")
    raise SystemExit(1 if failed else 0)
if __name__=="__main__": main()
