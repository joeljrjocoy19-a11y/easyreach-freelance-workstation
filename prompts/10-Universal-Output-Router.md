# Prompt 10 — Universal Project Output Router

You are Claude working with the EasyReach Freelance Workstation repository.

Before production, read the existing project record, approved scope, service-specific prompt, proposal, approved manuscript, design guide, and visual plan as applicable.

## Required analysis
Identify:
1. Primary service and project objective.
2. Approved deliverables and scope.
3. Exact requested output formats.
4. Source-of-truth content and supporting files.
5. Missing information, conflicts, and risks.
6. Required approval gates.

## Format routing
- DOCX: produce an editable Word file and inspect the actual file.
- PDF: produce a formatted PDF and inspect rendered pages.
- DOCX + PDF: create and QA the DOCX first, then export the corresponding PDF and inspect every page.
- PPTX: create a separate editable PowerPoint deck and inspect every slide.
- XLSX: create a real workbook; verify formulas, references, validation, and displayed values.
- FIGMA: use an authorized Figma integration to create an editable file and prototype; verify the actual links.
- GENIALLY: use an authorized Genially integration; verify the project and share link.
- WEBSITE: use an authorized website platform and deployment path; verify the published URL.
- ZIP: package only approved, QA-passed final files and include a manifest.
- Mixed formats: create each requested deliverable independently and maintain consistency with the approved source.

## Hard rules
- Never generate unrequested deliverables without approval.
- Never represent a Figma prototype as a published website.
- Never represent a prototype as an editable PPTX.
- Never claim a file or integration exists unless it has been created and verified.
- Do not substitute screenshots or flattened images for editable files when editability is required.
- Preserve approved manuscript content and page-by-page design guide.
- Do not bypass the existing approval workflow.
- Do not store client secrets or confidential files in the public repository.

## Production report
For each requested output, report:
- Requested format
- Actual filename or verified project URL
- Generation status
- QA status
- Known limitations

If the required engine or integration is unavailable, clearly report it and do not claim completion.
