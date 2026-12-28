# PowerPoint Production Engine — Stage 4

## Generate an editable PPTX
Install dependencies with `pip install -r requirements.txt`, then run:

```bash
python scripts/generate_pptx.py samples/presentation-sample.json output/easyreach-sample.pptx --theme navy
```

Themes: `navy`, `red`, `green`, and `purple`.

## Slide manifest
The input is JSON with a non-empty `slides` array. Supported slide types:
- `title`: title and subtitle.
- `section`: section divider.
- `content`: body paragraph and/or bullet list.
- `two_column`: two editable text columns.
- `quote`: quotation and attribution.
- `table`: editable native PowerPoint table.
- `chart`: editable native PowerPoint column, bar, line, or pie chart.
- `image`: embeds an image from a local path relative to the manifest file.

All text, tables, and charts are editable in PowerPoint. Image files are embedded, but their source images remain separate files.

## Structural QA
```bash
python scripts/qa_pptx.py output/easyreach-sample.pptx
```

Checks that the deck opens, has slides, reports content object counts, flags empty slides, and flags shapes extending outside slide boundaries. It does not detect every overlap, clipped text, unreadable font, factual issue, or design inconsistency.

## Animation and interactive presentations
The python-pptx library does not provide supported authoring of native PowerPoint animations or transitions. The generator intentionally does not claim to create them. Use the approved PowerPoint visual enhancement and animation guide, then apply/test motion in PowerPoint or another authorized presentation editor.

A website-style presentation is a separate deliverable and must be built as a web presentation/prototype (for example, a separately approved Figma or Genially project). A standard PPTX is not a fully interactive website.

## Content and design controls
- Use the approved manuscript and slide-by-slide design guide as the source of truth.
- Do not rewrite approved content or invent company facts, metrics, or chart data.
- Verify all chart values and table entries against source material.
- Use only approved image assets and confirm their usage rights.
- Render every slide and inspect layout, clipping, contrast, image crops, and readability before client delivery.
