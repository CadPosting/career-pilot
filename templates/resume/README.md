# Resume templates

There are two kinds of template here. Your agent can use either.

## 1. `timeline-two-column/` (built by script)

This is a two-column A4 CV with a photo and timeline rails. It's an HTML/CSS version of the Canva design in `canva-timeline/`, built so you can produce it from your data in one command. All your content lives in YAML, so the agent can tailor a new CV for each job without touching the design.

```bash
python3 scripts/build_resume.py my-cv.yaml --pages 2 --preview
```

The build checks that no text overflows (and gets silently cut off), that the page count matches `--pages`, and that no font was embedded as Type 3, which shows up as blurry, clipped glyphs. If any of those fail, it exits with an error and doesn't hand over a broken PDF.

### Editing it locally
| You want to change | Edit |
|---|---|
| Content, section order, which column a section sits in, page breaks | your YAML (`layout:`, see `schema/resume-data.md`) |
| Section heading text | `titles:` in your YAML |
| Font size, spacing, colours | `style.css` (`--fs`, `--ink`, `--rail`, `.job`, `.sec`) |
| Photo | `photo:` in your YAML (path relative to the YAML) |
| Structure / new section types | `template.html.j2` (Jinja2) |

Tips:
- Make it fit by moving a section to the other column or page in `layout:`, by trimming bullets, or by lowering `--fs` a little (8.4–8.8pt reads fine).
- Fonts are bundled static Montserrat files (`fonts/`, SIL OFL). Don't swap in a Google Fonts `<link>`: headless Chrome embeds variable web fonts as Type 3 and clips the bottoms of letters.
- The timeline rails are drawn with `border-left` from the first section dot down. Positioned background bars render at uneven widths in PDF viewers.
- Run with `--keep-html` to get the rendered HTML and tweak it in a browser (Ctrl+P → Save as PDF). The HTML has absolute local paths, so don't commit it.

### Prefer working in Canva or PowerPoint?
`canva-timeline/timeline-two-column.pptx` is the original Canva design, with placeholders instead of personal details. Import it into Canva (**Create a design → Import file**), or open it in PowerPoint, Google Slides or LibreOffice. `canva-timeline/README.md` explains how an agent fills it with python-pptx, using `shape-map.json`.

## 2. The 12 `*.html` templates (filled by the agent)

These are from offer-toolkit (MIT): `atelier`, `classic-ats`, `editorial-banner`, `elegant-serif`, `executive`, `ledger`, `modern-sidebar`, `photo-corporate`, `photo-minimal`, `pillar`, `swiss` and `timeline`. Each is a self-contained page that uses system fonts. The agent copies one into your application folder, fills it from your resume YAML (see `references/resume-beautify.md`), then prints and checks it:

```bash
python3 scripts/build_resume.py --html applications/<dir>/cv.html --pages 1 --preview
```

Pick `classic-ats` when a company runs résumés through an applicant-tracking system and you want plain, parseable text.
