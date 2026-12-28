#!/usr/bin/env python3
"""Generate a formatted, editable XLSX workbook from a JSON manifest."""
from __future__ import annotations
import argparse,json,re
from pathlib import Path
from openpyxl import Workbook
from openpyxl.chart import BarChart,LineChart,PieChart,Reference
from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.worksheet.table import Table,TableStyleInfo
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter
FORMULA_RE=re.compile(r"^=(?:SUM|AVERAGE|MIN|MAX|COUNT|COUNTA|IF|IFERROR|ROUND|AND|OR|VLOOKUP|XLOOKUP|INDEX|MATCH|SUBTOTAL|SUMIF|COUNTIF)\s*\(",re.I)
def safe_cell(value,allow_formula=False):
    if isinstance(value,str) and value.startswith("="):
        if not allow_formula or not FORMULA_RE.match(value): raise ValueError(f"Formula is not allowed or not in the supported whitelist: {value[:50]}")
        return value
    if isinstance(value,str) and value.startswith(("+","-","@")): return "'"+value
    return value
def add_sheet(wb,spec):
    ws=wb.create_sheet(str(spec.get("name","Sheet"))[:31]); headers=spec.get("headers",[]); rows=spec.get("rows",[])
    if not headers: raise ValueError(f"Worksheet '{ws.title}' must define headers.")
    ws.append([safe_cell(v) for v in headers])
    for row in rows:
        if len(row)!=len(headers): raise ValueError(f"Row width mismatch in worksheet '{ws.title}'.")
        ws.append([safe_cell(v,True) for v in row])
    ws.freeze_panes=spec.get("freeze_panes","A2"); ws.auto_filter.ref=ws.dimensions; ws.sheet_view.showGridLines=False
    for cell in ws[1]:
        cell.font=Font(bold=True,color="FFFFFF"); cell.fill=PatternFill("solid",fgColor="23395B"); cell.alignment=Alignment(vertical="center",wrap_text=True)
    ws.row_dimensions[1].height=30
    for idx,header in enumerate(headers,1):
        letter=get_column_letter(idx); width=min(max(len(str(header))+4,14),36)
        for cell in ws[letter][1:]:
            if cell.value is not None: width=min(max(width,min(len(str(cell.value))+2,36)),42); cell.alignment=Alignment(vertical="top",wrap_text=True)
        ws.column_dimensions[letter].width=width
    if rows:
        ref=f"A1:{get_column_letter(len(headers))}{len(rows)+1}"
        tab=Table(displayName="T_"+re.sub(r"[^A-Za-z0-9_]","",ws.title)[:20]+str(len(wb.worksheets)),ref=ref)
        tab.tableStyleInfo=TableStyleInfo(name="TableStyleMedium2",showRowStripes=True,showColumnStripes=False); ws.add_table(tab)
    for rule in spec.get("conditional_formatting",[]):
        col=int(rule["column"]); start=int(rule.get("start_row",2)); end=int(rule.get("end_row",len(rows)+1))
        ws.conditional_formatting.add(f"{get_column_letter(col)}{start}:{get_column_letter(col)}{end}",CellIsRule(operator=rule.get("operator","greaterThan"),formula=[str(rule["value"])],fill=PatternFill("solid",fgColor=rule.get("fill","FCE4D6"))))
    for validation in spec.get("validations",[]):
        col=int(validation["column"]); formula=validation.get("formula")
        if not formula: raise ValueError("Validation requires a formula1/list formula.")
        dv=DataValidation(type=validation.get("type","list"),formula1=formula,allow_blank=bool(validation.get("allow_blank",True)))
        dv.error=validation.get("error","Select a permitted value."); dv.errorTitle="Invalid entry"; ws.add_data_validation(dv)
        dv.add(f"{get_column_letter(col)}{validation.get('start_row',2)}:{get_column_letter(col)}{validation.get('end_row',max(len(rows)+1,200))}")
    for item in spec.get("charts",[]):
        kind=item.get("type","bar").lower(); cls={"bar":BarChart,"line":LineChart,"pie":PieChart}.get(kind)
        if cls is None: raise ValueError(f"Unsupported chart type: {kind}")
        chart=cls(); dc=int(item["data_column"]); cc=int(item["categories_column"]); first=int(item.get("min_row",1)); last=int(item.get("max_row",len(rows)+1))
        chart.add_data(Reference(ws,min_col=dc,min_row=first,max_row=last),titles_from_data=True)
        chart.set_categories(Reference(ws,min_col=cc,min_row=first+1,max_row=last)); chart.title=item.get("title","Chart")
        chart.height=float(item.get("height",8)); chart.width=float(item.get("width",14)); ws.add_chart(chart,item.get("anchor","G2"))
    return ws
def generate(manifest_path:Path,output:Path):
    spec=json.loads(manifest_path.read_text(encoding="utf-8"))
    if not isinstance(spec.get("sheets"),list) or not spec["sheets"]: raise ValueError("Manifest must contain a non-empty sheets array.")
    wb=Workbook(); wb.remove(wb.active); wb.properties.title=spec.get("title","Project Workbook")
    wb.properties.subject=spec.get("subject","Generated project workbook"); wb.properties.creator=spec.get("creator","EasyReach Digital Studio")
    wb.properties.description=spec.get("description","Generated from an approved project data manifest.")
    for sheet in spec["sheets"]: add_sheet(wb,sheet)
    output.parent.mkdir(parents=True,exist_ok=True); wb.save(output); return output
def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument("manifest",type=Path); ap.add_argument("output",type=Path); args=ap.parse_args()
    try:
        p=generate(args.manifest,args.output); print(f"Generated {p} ({p.stat().st_size} bytes)")
    except Exception as exc: ap.exit(1,f"ERROR: {exc}\n")
if __name__=="__main__": main()
