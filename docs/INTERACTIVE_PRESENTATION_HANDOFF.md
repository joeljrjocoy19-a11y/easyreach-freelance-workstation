# Interactive Presentation Handoff — Stage 6

## What this stage adds
The workstation includes an **Interactive Brief** view. It reads an existing project from the same browser-local project store and exports a structured JSON or Markdown handoff brief for:
- Figma: editable design file and clickable prototype.
- Genially: interactive presentation.
- Both: two separate platform deliverables with a shared approved content source.

The export intentionally excludes email addresses, phone numbers, and internal approval records. The exported file may still contain client project information; store and share it privately.

## App usage
1. Open the workstation and select **Interactive Brief** in the sidebar.
2. Select an existing project and target platform.
3. Enter the presentation goal and required interactions.
4. Export JSON for structured agent workflows or Markdown for a readable handoff.
5. Use the exported brief with an authorized Figma workflow or build in Genially.
6. Record the actual project URL in the project record only after it exists and has been tested.

## Figma workflow
Use the connected Figma tools or Figma app workflow when authorized. Start by inspecting an existing design system or file, then create the presentation as a separate Figma file. Use reusable components, auto-layout, consistent typography and colors, responsive frames, and native prototype interactions. Verify every navigation link, hotspot, CTA, keyboard path, and mobile frame. Record the actual Figma file and prototype URLs.

The workstation's static GitHub Pages frontend does not authenticate to Figma or call the Figma API. The ChatGPT Figma connection is a separate authorized workflow; a local brief export is not a live integration.

## Genially workflow
Use the exported brief as the content and interaction specification while authoring in Genially. Add navigation, hotspots, reveal-on-click elements, interactive cards, and CTA links only where they support the approved objective. Preview desktop and mobile layouts, test every interactive element, confirm publication/share permissions, and record the actual share URL.

No Genially API connection or automated publishing is included in this stage. Do not claim a Genially file exists until it has been created and its URL verified.

## PowerPoint separation
PPTX remains a separate editable deliverable. A Figma prototype or Genially presentation is not automatically converted into a fully editable PowerPoint deck. If both are requested, produce both and reconcile their content against the approved source.

## Scope, approvals, and QA
- Apply the Service Scope Separation and Overlap Prevention rules before adding a prototype or interactive presentation to a client project.
- Interactive design work is additional scope unless explicitly included in the approved proposal.
- Do not invent claims, prices, metrics, testimonials, client logos, or contact details.
- Preserve approved manuscript wording and page-by-page design instructions.
- Capture screenshots, test interactions, check accessibility and responsiveness, and report issues using the workstation's Critical/Major/Minor QA format.
- Never include real client secrets, access tokens, or confidential source documents in this public repository.

## Technical boundary
The module uses the existing easyreach-workstation-v1 localStorage project records and creates browser downloads only. It does not upload files, call external APIs, publish projects, or store platform credentials. A secure backend/OAuth integration would be a separate future stage.
