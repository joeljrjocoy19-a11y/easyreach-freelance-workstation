# End-to-End Workstation Workflow

## Stage 0 — Intake
Collect the client questionnaire, brief, supporting documents, brand assets, visual references (images, screenshots, sample files, or videos), and deadline. Assign a project ID. Store private client data outside this public repository.

## Stage 1 — Client Information Analysis
Analyze business context, primary service, objective, audience, deliverables, format, length, tone, source evidence, missing/conflicting information, assumptions, risks, complexity, deadline feasibility, and scope overlap. Separate confirmed facts from assumptions. Ask clarification questions for essential gaps.

## Stage 2 — Project Proposal
Define objectives, deliverables, exclusions, scope boundaries, timeline, client responsibilities, revisions, acceptance criteria, and approved price/payment terms. Stop for explicit approval.

## Stage 3 — Table of Contents
Create an audience-centered structure and page/word allocation where appropriate. Stop for explicit approval.

## Stage 4 — Manuscript Draft
Draft from approved source materials. Never invent business facts, metrics, testimonials, legal claims, or financial figures. Mark missing information clearly. Stop for explicit approval.

## Stage 5 — Page-by-Page Design Guide
Specify each page/slide purpose, approved content, hierarchy, layout, typography, colors, image needs, charts/tables/diagrams, spacing, accessibility, and asset status. Stop for approval and asset collection.

## Stage 6 — Visual Design & Reference Intelligence
For DOCX, PDF, PPTX, and XLSX projects, support three modes: Reference-Based (analyze and reproduce/adapt user references), AI-Recommended (recommend suitable visuals based on approved content), and Hybrid (combine both). Clarify exact reproduction vs adaptation vs inspiration when unclear. Map every reference/recommendation to a page, slide, or worksheet. Specify layout, visual, source, style, color, typography, placement, dimensions, rationale, asset status, and implementation notes. Use charts only when supported by data. Preserve approved content. Present the visual plan and wait for explicit approval.

## Stage 7 — PowerPoint Visual Enhancement (PPTX only)
For approved PPTX projects, plan transitions, object animations, triggers, timing, and effects. Preserve approved text, slide order, names, figures, tables, and terminology. Wait for explicit approval.

## Stage 8 — Final Production
Use the output router to confirm requested formats. For DOCX, use `scripts/generate_docx.py`; for PDF, use `scripts/generate_pdf.py`. Run `scripts/qa_documents.py` on generated files. Use only approved manuscript content and design instructions. The current generators support a defined Markdown subset; complex page layouts, images, and charts still require separate design implementation and visual inspection.
Generate actual requested editable DOCX, readable/navigable PDF, PPTX, and/or functional XLSX files. Follow the approved manuscript, visual plan, references, assets, and format-specific requirements. Do not substitute missing assets without permission. Record deviations.

## Stage 9 — Quality Assurance
Render and inspect actual files. Compare with approved content and visual references. Check completeness, accuracy/recalculation, consistency, language, layout, accessibility, placeholders, links, formulas, animations, and format integrity. Report No. | Page/slide/cell | Issue | Severity (Critical/Major/Minor) | Suggested fix, limitations, and verdict PASS / PASS WITH NOTES / FAIL. Report findings before editing.

## Approval rule
Only clear approval unlocks the next stage. Requests for changes return the current stage to revision; approval of one stage does not approve later stages.
