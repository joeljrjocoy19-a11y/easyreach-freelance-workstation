# EasyReach Freelance Workstation

A structured, approval-gated workflow for delivering professional freelance business documents under **EasyReach Digital Studio**.

## Included
- Client intake analyzer and Google Sheets-ready client/project tracker.
- Service scope separation to prevent overlapping or unapproved deliverables.
- Master prompts for Project Proposal, Table of Contents, Manuscript Draft, and Page-by-Page Design Guide.
- Optional PowerPoint Visual Enhancement & Animation stage for approved PPTX projects, with a strict content lock and separate approval gate.
- Separate Word (.docx) outputs for each approved stage.
- Explicit approval gates: no next stage starts until the current stage is approved.
- Image/reference collection pause after the Design Guide.
- QA checklist and a basic local DOCX generator.

## Workflow
1. Collect the client questionnaire and supporting files.
2. Analyze requirements, missing information, risks, complexity, and service scope.
3. Create the Project Proposal as a separate Word document. **Pause for approval.**
4. Create the Table of Contents as a separate Word document. **Pause for approval.**
5. Create the Manuscript Draft as a separate Word document. **Pause for approval.**
6. Create the Page-by-Page Design Guide as a separate Word document. **Pause for approval.**
7. Collect required images, logos, brand assets, and visual references.
8. For approved PPTX projects only, create the PowerPoint Visual Enhancement & Animation Guide. Preserve the approved manuscript and slide order. **Pause for approval.**
9. Generate the actual requested deliverables after all applicable approvals.
10. Render and inspect the actual files, correct issues, and complete QA.

## Quick start
- Import `templates/CLIENT_INFORMATION_ANALYZER.csv` and `templates/PROJECT_APPROVAL_TRACKER.csv` into Google Sheets as separate tabs.
- Read `docs/WORKFLOW.md` and `docs/SERVICE_SCOPE_RULES.md`.
- Use the prompt files in `prompts/` in order.
- Use `templates/WORD_STAGE_TEMPLATE.md` as the content structure for each Word output.
- Install dependencies with `pip install -r requirements.txt`.
- Generate a Word file with `python scripts/generate_docx.py input.md output.docx`.

## Important limitations
This repository includes templates, prompts, and a local DOCX generator. It does **not** automatically connect to Google Forms/Sheets or execute an AI model. Google Sheets integration requires a separately configured Google Apps Script or connector. The DOCX generator creates editable Word files from simple Markdown-like text; it is not a page-layout/design engine.

## Privacy
This is a public repository. Never commit real client names, email addresses, phone numbers, confidential documents, passwords, API keys, or private project data. Use anonymized sample records only. Keep actual client records in a private, access-controlled Google Sheet or storage location.

## Core services
1. Business Documentation
2. Customer Experience Materials
3. Business Operations Manual
4. Company Profile
5. Business Plan

Presentations, ebooks, guides, and visual assets must be explicitly scoped and approved when they extend beyond the primary service.


## Interactive app
The browser-based workstation is available in [`index.html`](./index.html). See [`docs/APP_GUIDE.md`](./docs/APP_GUIDE.md) for setup and limitations. To publish it, enable GitHub Pages in Settings → Pages → Deploy from a branch → `main` → `/ (root)`. The app is a local browser prototype, not a secure client portal or live Google Sheets/AI integration.
