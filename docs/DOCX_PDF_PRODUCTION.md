# DOCX and PDF Production Engine — Stage 3

## Generate an editable Word document
```bash
python -m pip install -r requirements.txt
python scripts/generate_docx.py input.md output.docx --title "Project Title" --author "EasyReach Digital Studio"
``

The DOCX generator supports headings, paragraphs, bullet and numbered lists, simple pipe tables, horizontal rules, blockquotes, inline bold/italic/code, document metadata, header text, and page-number fields. It produces an editable Word file.

## Generate a PDF
```bash
python scripts/generate_pdf.py input.md output.pdf --title "Project Title" --author "EasyReach Digital Studio" --page-size A4
``

The PDF generator uses ReportLab Platypus and supports headings, paragraphs, bullet and numbered lists, simple pipe tables, horizontal rules, blockquotes, inline bold/italic/code, metadata, and page footers with page numbers. Page size can be A4 or LETTER.

## Structural quality checks
```bash
python scripts/qa_documents.py output.docx output.pdf
``

The QA utility checks that files can be opened, extracts readable text, reports paragraph/table/page counts, flags empty or textless pages, and returns a non-zero exit code when a structural issue is detected.

## Test with the repository sample
```bash
python scripts/generate_docx.py samples/document-engine-sample.md /tmp/sample.docx
python scripts/generate_pdf.py samples/document-engine-sample.md /tmp/sample.pdf
python scripts/qa_documents.py /tmp/sample.docx /tmp/sample.pdf
``

A GitHub Actions workflow runs the same compile, generation, and structural QA checks on the Stage 3 branch and pull request.

## Important limitations
- This engine is a clean text-first document generator, not a full desktop publishing system.
- It does not automatically place images, recreate complex page-by-page designs, produce charts from data, or interpret arbitrary Markdown extensions.
- Visual inspection of rendered DOCX and PDF pages is still required for clipping, spacing, pagination, readability, and design fidelity.
- The QA script is a structural first pass. A PASS does not certify visual quality, factual accuracy, accessibility, or client approval.
- Always use approved manuscript content and the approved design guide as source of truth. Do not rewrite approved content during formatting.
