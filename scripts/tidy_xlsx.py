"""Compact layout for tracker workbooks: column width and row height follow the text.

Usage: python3 scripts/tidy_xlsx.py file.xlsx [more.xlsx ...]
Or import and call tidy(path) at the end of a builder.
Keeps fills, fonts and values; only changes widths, heights, wrapping, freeze and filter.
"""
import math
import sys
from pathlib import Path

from openpyxl import load_workbook
from openpyxl.styles import Alignment, Font

MIN_W, MAX_W = 6, 55   # column width limits (Excel char units)
MAX_LINES = 3          # tallest row; longer text stays in the cell (click to read)
LINE_PT = 15


def _width(texts: list[str], header: str) -> float:
    """Fit the column to its typical text, not its single longest cell (90th percentile)."""
    lens = sorted(len(t) for t in texts if t) or [0]
    p90 = lens[min(len(lens) - 1, int(len(lens) * 0.9))]
    return max(MIN_W, min(MAX_W, max(p90, min(len(header), 18)) + 2))


def _lines(text: str, width: float) -> int:
    return sum(max(1, math.ceil(len(part) / max(width - 1, 1))) for part in text.split("\n"))


def tidy(path: Path) -> None:
    wb = load_workbook(path)
    for ws in wb:
        if ws.max_row < 1:
            continue
        rows = list(ws.iter_rows())
        headers = [str(c.value or "") for c in rows[0]]
        widths = []
        for j, h in enumerate(headers):
            w = _width([str(r[j].value) for r in rows[1:] if j < len(r) and r[j].value is not None], h)
            widths.append(w)
            ws.column_dimensions[rows[0][j].column_letter].width = w
        for i, row in enumerate(rows):
            n = 1
            for j, c in enumerate(row):
                c.alignment = Alignment(wrap_text=True, vertical="top")
                if c.value is not None and j < len(widths):
                    n = max(n, _lines(str(c.value), widths[j]))
            ws.row_dimensions[i + 1].height = min(n, 2 if i == 0 else MAX_LINES) * LINE_PT
        for c in rows[0]:
            c.font = Font(bold=True)
        if ws.freeze_panes is None:
            ws.freeze_panes = "B2"
        ws.auto_filter.ref = ws.dimensions
    wb.save(path)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for p in map(Path, sys.argv[1:]):
        tidy(p)
        print("tidied", p)
