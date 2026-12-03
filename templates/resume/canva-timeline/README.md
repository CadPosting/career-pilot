# Canva timeline CV (PPTX)

This is the original Canva design behind `timeline-two-column`, exported from Canva as PowerPoint with every personal detail swapped for placeholders. The design is the author's own and is shared under the repo's MIT license.

Use it when you want to edit the CV visually (PowerPoint, Google Slides, Keynote, LibreOffice), or import it back into Canva (**Create a design → Import file**) and keep working there.

## For an AI agent
- `shape-map.json` lists every text box: slide, shape name, placeholder text and position in mm, sorted by column and then top to bottom.
- Fill it with python-pptx. Find each shape by its `name` and replace the text **run by run**: put the new text in the longest run of a paragraph and empty the others, so the box keeps its font, size and bold/italic.
- Photo: replace the bytes of `ppt/media/image1.png` with a 360×394 portrait.
- Text boxes don't grow. After filling, export to PDF (`soffice --headless --convert-to pdf file.pptx`) and look at every page. If a box overflows, cut words; don't shrink the font.
- The same rules as everywhere in career-pilot apply: only facts from the master profile, and claim-check before sending.

`preview-1.png` and `preview-2.png` are LibreOffice renders, so the fonts may differ slightly from Canva.
