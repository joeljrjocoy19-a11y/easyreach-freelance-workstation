# EasyReach Freelance Workstation

A structured, approval-gated workflow for delivering professional freelance business documents under **EasyReach Digital Studio**.

## Included
- Client intake analyzer and Google Sheets-ready client/project tracker.
- Service scope separation to prevent overlapping or unapproved deliverables.
- Master prompts for Proposal, TOC, Manuscript, and Page-by-Page Design Guide.
- Shared **Visual Design & Reference Intelligence** stage for DOCX, PDF, PPTX, and XLSX.
- Mandatory visual-reference isolation and approved-content lock: references guide appearance, not project facts or manuscript wording.
- Three visual modes: Reference-Based Design, AI-Recommended Visuals, and Hybrid Design.
- Optional PowerPoint Visual Enhancement & Animation stage for approved PPTX projects, with a strict content lock.
- Approval gates, asset collection, actual-file QA, and a basic local DOCX generator.

## Workflow
1. Collect client questionnaire, supporting files, brand assets, and visual references.
2. Analyze requirements, missing information, risks, complexity, and service scope.
3. Create and approve the Project Proposal.
4. Create and approve the Table of Contents.
5. Create and approve the Manuscript Draft.
6. Create and approve the Page-by-Page Design Guide.
7. Create and approve the Visual Design & Reference Plan using references, AI recommendations, or both.
8. For approved PPTX projects only, create and approve the PowerPoint Visual Enhancement & Animation Guide.
9. Generate actual requested DOCX/PDF/PPTX/XLSX files after applicable approvals.
10. Render and inspect actual files, correct issues, and complete QA.

## Quick start
- Import the CSV templates in templates/ into Google Sheets.
- Read docs/WORKFLOW.md and docs/SERVICE_SCOPE_RULES.md.
- Use the prompt files in prompts/ in order.
- Install dependencies with pip install -r requirements.txt.
- Generate a Word file with python scripts/generate_docx.py input.md output.docx.

## Important limitations
This repository includes templates, prompts, and a local DOCX generator. It does not automatically connect to Google Forms/Sheets or execute an AI model. Google Sheets integration requires a separately configured Apps Script or connector. The DOCX generator creates editable Word files from simple Markdown-like text; it is not a page-layout/design engine.

## Privacy
This is a public repository. Never commit real client names, email addresses, phone numbers, confidential documents, passwords, API keys, or private project data. Use anonymized sample records only.

## Core services
Business Documentation; Customer Experience Materials; Business Operations Manual; Company Profile; Business Plan. Additional presentations, ebooks, guides, and visual assets must be explicitly scoped and approved.

## Interactive app
The browser-based workstation is available in index.html. It is a client-side prototype, not a secure client portal or live Google Sheets/AI integration.

## Universal Output Router (Stage 2)
The workstation now includes an Output Router view for selecting and recording requested deliverables per project: DOCX, PDF, PPTX, XLSX, ZIP, Figma, Genially, and Website. It can suggest formats from the existing project brief, lets the user confirm the selection, stores the output plan in that project's existing browser-local record, and provides routing self-tests.

- Implementation: `modules/output-router.js`
- Routing rules and limitations: `docs/OUTPUT_ROUTER.md`
- Claude execution prompt: `prompts/10-Universal-Output-Router.md`

**Scope of this stage:** this is a format-selection and workflow-planning feature. It does not yet generate these file formats or connect to external design/publishing platforms. Dedicated production engines and authorized integrations are later stages. Existing localStorage behavior remains unchanged; project data is not synced between devices.

## DOCX and PDF Production Engine (Stage 3)
- Generate editable Word documents from approved Markdown-like manuscript content using `scripts/generate_docx.py`.
- Generate formatted A4 or Letter PDFs using ReportLab Platypus with `scripts/generate_pdf.py`.
- Run structural checks with `scripts/qa_documents.py`.
- Install dependencies with `pip install -r requirements.txt`.
- Test using `samples/document-engine-sample.md`.
- GitHub Actions runs Python compilation, sample DOCX/PDF generation, and structural QA for this stage.

See `docs/DOCX_PDF_PRODUCTION.md` for commands, supported Markdown, limitations, and QA expectations. Structural QA does not replace rendered-page visual inspection or content review.

## Editable PowerPoint Production Engine (Stage 4)
- Generate actual editable `.pptx` files from a structured JSON slide manifest with `scripts/generate_pptx.py`.
- Supported slide types: title, section divider, content, two-column, quote, native editable table, native editable chart (column/bar/line/pie), and embedded image.
- Includes four visual themes: navy, red, green, and purple.
- Run structural QA with `scripts/qa_pptx.py`.
- Install `python-pptx` through `pip install -r requirements.txt`.
- Test using `samples/presentation-sample.json`; GitHub Actions compiles scripts, generates a sample deck, and runs structural QA.

See `docs/PPTX_PRODUCTION.md` and `prompts/11-Universal-PPTX-Production.md`. The generator does not create native PowerPoint animations or transitions. Apply motion separately in a presentation editor and inspect rendered slides before delivery. Website-style presentations remain separate Figma/Genially/web deliverables.


## Editable Spreadsheet and ZIP Production Engine (Stage 5)
- Generate editable Excel workbooks from a structured JSON manifest using scripts/generate_xlsx.py.
- Supports multiple worksheets, formatted headers, tables/filters, freeze panes, data validation, conditional formatting, and native bar/line/pie charts.
- Run structural checks with scripts/qa_xlsx.py.
- Package approved final files into a ZIP with a delivery README and SHA-256 manifest using scripts/package_deliverables.py; validate archive integrity with scripts/qa_zip.py.
- See docs/XLSX_ZIP_PRODUCTION.md and prompts/12-Universal-XLSX-and-ZIP-Production.md.

Formula caveat: the workbook generator stores whitelisted formulas but does not calculate them. Recalculate and verify formula results in Excel or LibreOffice. Structural QA does not replace visual review, business logic validation, or final archive inspection.

## Interactive Presentation Handoff (Stage 6)
- Adds an **Interactive Brief** sidebar view that selects an existing project and exports a Figma/Genially handoff brief as JSON or Markdown.
- Excludes client email addresses, phone numbers, and internal approval records from the exported brief.
- Use the brief with an authorized Figma workflow or in the Genially editor; verify the actual platform project and share URL before marking complete.
- Figma prototype, Genially presentation, and editable PPTX remain separate deliverables.
- See docs/INTERACTIVE_PRESENTATION_HANDOFF.md and prompts/13-Universal-Interactive-Presentation-Production.md.

Important: this stage provides local handoff export, not a direct Figma/Genially API connection or automated publishing. GitHub Pages remains a static client-side app; credentials must never be placed in browser JavaScript or this public repository.


## Creative Presentation & Advertising Design Engine
The existing Visual Design & Reference Intelligence stage now includes project-specific creative direction controls. Choose one primary style and optional supporting styles:
- Cinematic Storyboard Ads
- Creative Collage Ads
- Presentation & Client Pitch Deck
- Carousel Ads
- Complete Multi-Image Ad Campaign
- Optional: Minimalist Editorial, Luxury Premium, Corporate Professional, Infographic, and 3D Isometric

The visual stage records output dimensions, target audience, creative tone, campaign objective, requested assets, and secondary styles in the existing project record using browser-local storage. These settings guide the approved design plan and do not bypass approval gates.

Use `prompts/14-CREATIVE-PRESENTATION-AND-ADVERTISING-DESIGN-ENGINE.md` for the full creative brief, composition rules, output distinctions, and QA requirements.

Capability boundary: the selector and prompt module do not themselves generate images, connect an AI model, or publish campaigns. Actual asset creation requires configured design/image tools or a manual production workflow. Existing PPTX generation remains editable but does not automatically create native animations or advanced image-campaign layouts.
