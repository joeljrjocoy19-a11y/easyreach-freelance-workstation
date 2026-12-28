# XLSX and ZIP Production Engine — Stage 5

## XLSX generation
Install dependencies with pip install -r requirements.txt, then run:

    python scripts/generate_xlsx.py samples/workbook-sample.json output/project-workbook.xlsx
    python scripts/qa_xlsx.py output/project-workbook.xlsx

The JSON manifest defines workbook metadata and worksheets. Each sheet supports headers, rows, freeze panes, Excel tables/filters, column sizing, list/data validation, simple conditional formatting, and native bar, line, or pie charts. Formulas are accepted only when they begin with a function in the generator's explicit whitelist.

Formula limitations: openpyxl writes formulas but does not calculate them. Excel or LibreOffice must recalculate formulas when opened. Structural QA verifies formula strings are present; it does not prove arithmetic correctness or computed results. Verify formulas against source data before delivery.

## ZIP packaging
Package approved output files:

    python scripts/package_deliverables.py output/client-delivery.zip output/report.docx output/slides.pptx output/workbook.xlsx --label "Client Project Delivery"
    python scripts/qa_zip.py output/client-delivery.zip

The ZIP contains selected files, DELIVERY_README.md, and manifest.json with file sizes and SHA-256 checksums. Inputs must exist and have unique filenames. The packager rejects common secret filenames and Git metadata, but the operator must still review selected files and remove confidential/internal materials not intended for the client.

## Content, scope, and privacy
- Only package client-approved deliverables; do not include drafts, internal QA reports, credentials, or private client records unless expressly approved.
- Do not invent financial values, formulas, forecasts, or sample data. Verify every figure against source material.
- Preserve approved manuscript content and approved design instructions.
- Public repository sample data is fictional. Never commit client workbooks or client delivery ZIPs to this public repository.

## QA boundaries
Structural QA checks that files open and reports sheets, tables, charts, formulas, and archive integrity. It cannot validate all formula outputs, business logic, visual layout, accessibility, or whether a file is safe to share. Open the XLSX in Excel/LibreOffice, inspect formulas and displayed values, and review final ZIP contents before delivery.
