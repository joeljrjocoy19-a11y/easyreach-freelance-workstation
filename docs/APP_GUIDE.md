# Using the Workstation App

Open the GitHub Pages site after enabling Pages in repository Settings → Pages → Deploy from a branch → main → / (root). The app entry point is `index.html`.

## Features
- Client intake form and scope-review fields.
- Project list and project selection.
- Stage editor for analysis, proposal, TOC, manuscript, design guide, final production notes, and QA.
- Approval lock: stage N+1 is unavailable until stage N is submitted and explicitly approved. Final production also remains locked until the design guide is approved and assets are marked as received; QA remains locked until production notes are approved.
- Word (.docx) export per stage using the docx browser library (requires internet access to load the library).
- CSV exports for projects and approvals; JSON backup/restore.
- Prompts and resource library.

## Important limitations
- Browser local storage only: data does not sync between devices or collaborators.
- No authentication, server-side database, Google Sheets API, Google Forms integration, or AI API connection.
- Do not enter sensitive client information into a public deployment. Use anonymized test records. The app is not a secure client portal.
- Word export is a basic editable text document, not a professionally typeset final layout.
- The app does not automatically generate the content. Copy the prompt to your AI assistant, generate the stage, paste the result into the editor, then submit for approval.

## Publish with GitHub Pages
1. Open repository Settings → Pages.
2. Under Build and deployment choose Deploy from a branch.
3. Select branch `main` and folder `/ (root)`.
4. Save and wait for the Pages deployment to complete.
5. Open the Pages URL shown in Settings → Pages.
