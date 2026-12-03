#!/usr/bin/env python3
"""Build a resume PDF from resume-data YAML and check it before you send it.

Usage:
    python3 scripts/build_resume.py resume-data.yaml [--template timeline-two-column]
                                    [--out cv.pdf] [--pages 2] [--preview]

What it does:
1. Renders the YAML into the template's HTML (Jinja2, autoescaped).
2. Prints it to PDF with headless Chrome/Chromium.
3. Fails loudly if any page's content overflows (text would be cut off),
   the page count isn't the target, or a font got embedded as Type 3
   (blurry and clipped glyphs).

Templates: templates/resume/<name>/template.html.j2 (+ style.css, fonts/) are
built from YAML. The plain *.html templates are filled by the agent, then
printed and checked with:  build_resume.py --html filled.html --pages 1
"""
from __future__ import annotations

import argparse
import logging
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml
from jinja2 import Environment, FileSystemLoader, select_autoescape
from markupsafe import Markup

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = ROOT / "templates" / "resume"
log = logging.getLogger("build_resume")

# Inline SVG icons (stroke style, 24x24). Static strings, never user data.
_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="#111" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{}</svg>'
ICONS = {
    "phone": _SVG.format('<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>'),
    "email": _SVG.format('<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/>'),
    "linkedin": _SVG.format('<path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-4 0v7h-4v-7a6 6 0 0 1 6-6z"/><rect x="2" y="9" width="4" height="12"/><circle cx="4" cy="4" r="2"/>'),
    "github": _SVG.format('<path d="M9 19c-5 1.5-5-2.5-7-3m14 6v-3.9a3.4 3.4 0 0 0-.9-2.6c3.1-.4 6.4-1.5 6.4-7A5.4 5.4 0 0 0 20 4.8 5 5 0 0 0 19.9 1S18.7.6 16 2.5a13.4 13.4 0 0 0-7 0C6.3.6 5.1 1 5.1 1A5 5 0 0 0 5 4.8a5.4 5.4 0 0 0-1.5 3.7c0 5.4 3.3 6.6 6.4 7a3.4 3.4 0 0 0-.9 2.6V22"/>'),
    "address": _SVG.format('<path d="M21 10c0 7-9 13-9 13S3 17 3 10a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/>'),
    "website": _SVG.format('<circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>'),
}

# Injected into the page to report overflow. Clipped content = cut-off text.
# Injected into a probe copy of the page. Fixed-size .page boxes clip overflow,
# so overflow there means text is cut off. Runs after web/local fonts load,
# because fallback-font metrics would give the wrong answer.
OVERFLOW_JS = """<script>
window.addEventListener('load', () => document.fonts.ready.then(() => {
  const bad = [];
  document.querySelectorAll('.page').forEach((p, i) => {
    if (p.scrollHeight > p.clientHeight + 1) bad.push(i + 1);
  });
  document.body.setAttribute('data-overflow', bad.length ? bad.join(',') : 'none');
}));
</script>"""


def bold(value: Markup) -> Markup:
    """Turn **x** into <b>x</b> on already-escaped text."""
    return Markup(re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", str(value)))


def find_chrome() -> str:
    for name in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome"):
        path = shutil.which(name)
        if path:
            return path
    sys.exit("No Chrome/Chromium found. Install one, or put it on PATH.")


def render(data: dict, data_dir: Path, tpl_dir: Path) -> str:
    env = Environment(
        loader=FileSystemLoader(str(tpl_dir)),
        autoescape=select_autoescape(["html", "j2"]),
    )
    env.filters["bold"] = bold
    photo = data.get("photo")
    photo_src = None
    if photo:
        p = (data_dir / photo).resolve()
        if not p.is_file():
            sys.exit(f"photo not found: {p}")
        photo_src = p.as_uri()
    if not data.get("layout"):
        # One page, sections in a sensible order (or sections_order, split in half).
        order = data.get("sections_order") or [
            "summary", "experience", "internships", "research", "projects",
            "skills", "education", "certifications", "awards", "publications",
            "languages", "leadership", "references", "contact"]
        main_keys = {"summary", "experience", "internships", "research", "projects", "publications"}
        data["layout"] = [{"left": [k for k in order if k in main_keys],
                           "right": [k for k in order if k not in main_keys]}]
    return env.get_template("template.html.j2").render(
        r=data, photo_src=photo_src, icons=ICONS,
        css_href=(tpl_dir / "style.css").as_uri(),
    )


def chrome(args: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(args, capture_output=True, text=True, timeout=120, check=False)


def print_and_check(exe: str, html: str, workdir: Path, out: Path, target: int, preview: bool) -> list[str]:
    """Print html (written inside workdir so relative assets resolve) and run all checks."""
    page = workdir / ".career-pilot-print.html"
    probe = workdir / ".career-pilot-probe.html"
    try:
        page.write_text(html, encoding="utf-8")
        probe.write_text(html.replace("</body>", OVERFLOW_JS + "</body>"), encoding="utf-8")
        dom = chrome([exe, "--headless=new", "--virtual-time-budget=8000", "--dump-dom", probe.as_uri()]).stdout
        chrome([exe, "--headless=new", "--no-pdf-header-footer", "--virtual-time-budget=8000",
                f"--print-to-pdf={out}", page.as_uri()])
    finally:
        page.unlink(missing_ok=True)
        probe.unlink(missing_ok=True)
    if not out.is_file():
        sys.exit("Chrome produced no PDF.")

    problems = []
    m = re.search(r'data-overflow="([^"]*)"', dom)
    has_pages = 'class="page' in html
    if has_pages and not m:
        problems.append("could not run the overflow check")
    elif m and m.group(1) != "none":
        problems.append(f"content overflows on page(s) {m.group(1)}: text is cut off, trim or move sections")
    if shutil.which("pdfinfo"):
        pages = int(re.search(r"Pages:\s+(\d+)", chrome(["pdfinfo", str(out)]).stdout).group(1))
        if pages != target:
            problems.append(f"{pages} pages, target {target}")
    else:
        problems.append("pdfinfo missing (install poppler-utils): page count not checked")
    if shutil.which("pdffonts") and "Type 3" in chrome(["pdffonts", str(out)]).stdout:
        problems.append("a font embedded as Type 3 (use local static TTFs, not web fonts)")
    if preview and shutil.which("pdftoppm"):
        chrome(["pdftoppm", "-r", "80", "-png", str(out), str(out.with_suffix(""))])
    return problems


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("data", type=Path, nargs="?", help="resume-data YAML (not needed with --html)")
    ap.add_argument("--template", default="timeline-two-column")
    ap.add_argument("--html", type=Path, help="print an already-filled HTML template (the 12 *.html templates) instead of building from YAML")
    ap.add_argument("--out", type=Path)
    ap.add_argument("--pages", type=int, help="target page count (default: YAML `pages`, else layout length, else 1)")
    ap.add_argument("--preview", action="store_true", help="also write PNG previews next to the PDF")
    ap.add_argument("--keep-html", action="store_true", help="also save the rendered HTML (has absolute local paths: keep it private)")
    a = ap.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    exe = find_chrome()

    if a.html:
        src = a.html.resolve()
        out = (a.out or src.with_suffix(".pdf")).resolve()
        problems = print_and_check(exe, src.read_text(encoding="utf-8"), src.parent, out, a.pages or 1, a.preview)
    else:
        if not a.data:
            ap.error("give a resume-data YAML, or --html filled.html")
        data_path = a.data.resolve()
        data = yaml.safe_load(data_path.read_text(encoding="utf-8")) or {}
        tpl_dir = (TEMPLATES / a.template).resolve()
        if TEMPLATES.resolve() not in tpl_dir.parents or not (tpl_dir / "template.html.j2").is_file():
            sys.exit(f"unknown scripted template: {a.template}. For the *.html templates, fill one and use --html.")
        out = (a.out or data_path.with_suffix(".pdf")).resolve()
        html = render(data, data_path.parent, tpl_dir)   # fills a default layout if missing
        target = a.pages or data.get("pages") or len(data["layout"]) or 1
        with tempfile.TemporaryDirectory() as tmp:
            problems = print_and_check(exe, html, Path(tmp), out, target, a.preview)
        if a.keep_html:
            out.with_suffix(".html").write_text(html, encoding="utf-8")

    log.info("PDF: %s", out)
    if problems:
        for p in problems:
            log.error("FAIL: %s", p)
        sys.exit(1)
    log.info("OK: no overflow, page count and fonts fine. Look at the preview before sending.")


if __name__ == "__main__":
    main()
