# Universal Output Router — Stage 2

## Purpose
The router records the exact output formats requested for an existing project and maps them to the appropriate production workflow. It is deliberately separate from the file-generation engines.

## Supported formats
- DOCX — editable Word document
- PDF — final formatted document
- PPTX — editable PowerPoint presentation
- XLSX — Excel workbook
- ZIP — package of approved final deliverables
- FIGMA — editable Figma design and prototype
- GENIALLY — interactive Genially presentation
- WEBSITE — published website, when an authorized platform and deployment path exist

## Routing rules
1. DOCX only: create and inspect an editable Word document.
2. PDF only: create and inspect a formatted PDF.
3. DOCX + PDF: create and inspect DOCX first, then export corresponding PDF and inspect rendered pages.
4. PPTX: create a separate editable slide deck and inspect each slide.
5. XLSX: create a workbook and verify formulas, references, validation, and formatting.
6. FIGMA: create a separate editable Figma project and verify file/prototype links.
7. GENIALLY: create a separate interactive presentation and verify its share link.
8. WEBSITE: build and publish a separate website using an authorized platform.
9. ZIP: package only approved, QA-passed deliverables after their generation.
10. Mixed formats: run every requested workflow and maintain consistent approved content. Do not imply that one format preserves the native functionality of another.

## Existing project compatibility
- Existing project records remain stored under `easyreach-workstation-v1` in browser localStorage.
- The router adds optional `outputLabel`, `outputFormats`, and `outputPlan` properties to a selected project record.
- Existing project fields and approval-stage records are not overwritten.
- Existing project format and deliverables text can be used to suggest formats, but the user must confirm the selection.
- This is local browser storage only; it is not shared between devices or users.

## Approval and privacy
- The router does not approve scope, proposals, content, publication, or client delivery.
- It does not bypass existing approval gates.
- Do not store confidential client information, access tokens, or private files in this public repository.
- Do not store secrets in browser-side JavaScript.

## Current implementation boundary
This stage implements format selection, inference suggestions, route planning, local project-record persistence, and routing self-tests. It does not generate DOCX/PDF/PPTX/XLSX files and does not connect to Figma, Genially, or a website platform. These require subsequent production-engine and integration stages.

## Manual test procedure
1. Open the workstation and create a test project in Client Analyzer.
2. Open Output Router.
3. Select the test project.
4. Use Suggest from project brief, then verify and adjust the formats.
5. Save the output plan.
6. Reload the page and confirm the plan remains in the same browser.
7. Run routing tests and confirm all five cases pass.
8. Confirm existing client, project, workflow, tracker, resources, and settings views still work.
