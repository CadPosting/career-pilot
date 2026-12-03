#!/usr/bin/env python3
"""Merge a second reviewer's batch back into a tracker (CSV or XLSX).

Usage:
    python3 scripts/merge_review.py tracker.(csv|xlsx) batch1.(csv|xlsx) [...] [--sheet NAME]

Both files need an `id` column (case-insensitive: Id/ID/id). The batch adds:
    review_status, review_corrected_value, review_source, review_notes
`review_corrected_value` looks like:  field=value; other field=value
For rows marked corrected or disputed, each named field is replaced and the
old value is saved in `original_values` (JSON), so nothing is lost.
Later batches win over earlier ones. Writes the tracker in place (xlsx keeps
its formatting; new columns are appended) and keeps a .bak copy next to it.
Header row = row 1. --sheet picks the xlsx sheet (default: the first).
"""
from __future__ import annotations

import csv
import json
import logging
import re
import shutil
import sys
from pathlib import Path

REVIEW_COLS = ("review_status", "review_corrected_value", "review_source", "review_notes")
log = logging.getLogger("merge_review")


def id_col(cols: list[str]) -> str:
    for c in cols:
        if c.strip().lower() == "id":
            return c
    sys.exit("no id column")


def load(path: Path, sheet: str | None = None) -> tuple[list[str], list[dict]]:
    if path.suffix.lower() == ".xlsx":
        from openpyxl import load_workbook
        wb = load_workbook(path, read_only=True, data_only=True)
        ws = wb[sheet] if sheet else wb.worksheets[0]
        it = ws.iter_rows(values_only=True)
        cols = [str(c or "").strip() for c in next(it)]
        rows = [{c: ("" if v is None else str(v)) for c, v in zip(cols, r)} for r in it if any(v is not None for v in r)]
        return cols, rows
    with path.open(encoding="utf-8", newline="") as f:
        r = csv.DictReader(f)
        return list(r.fieldnames or []), list(r)


def save(path: Path, cols: list[str], rows: list[dict], key: str, sheet: str | None) -> None:
    if path.suffix.lower() == ".xlsx":
        from openpyxl import load_workbook
        wb = load_workbook(path)
        ws = wb[sheet] if sheet else wb.worksheets[0]
        header = [str(c.value or "").strip() for c in ws[1]]
        for c in cols:
            if c not in header:
                header.append(c)
                ws.cell(row=1, column=len(header), value=c)
        idx = {c: i + 1 for i, c in enumerate(header)}
        by_id = {r[key]: r for r in rows}
        for rnum in range(2, ws.max_row + 1):
            rid = ws.cell(row=rnum, column=idx[key]).value
            row = by_id.get("" if rid is None else str(rid))
            if row:
                for c in cols:
                    if c != key and row.get(c, "") != "":
                        ws.cell(row=rnum, column=idx[c], value=row[c])
        wb.save(path)
        return
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)


def main(tracker: Path, batches: list[Path], sheet: str | None = None) -> None:
    cols, rows = load(tracker, sheet)
    key = id_col(cols)
    by_id = {r[key]: r for r in rows}
    for c in (*REVIEW_COLS, "original_values"):
        if c not in cols:
            cols.append(c)
    # Longest names first so "funding deadline" isn't split by "deadline".
    names = sorted((c for c in cols if c != key), key=len, reverse=True)
    splitter = re.compile(r";\s*(?=(?:%s)\s*=)" % "|".join(map(re.escape, names)))

    reviews: dict[str, dict] = {}
    for b in batches:
        bcols, brows = load(b)
        bkey = id_col(bcols)
        for r in brows:
            reviews[r[bkey]] = r

    applied, unknown_ids, unknown_fields = 0, [], set()
    for rid, rev in reviews.items():
        row = by_id.get(rid)
        if row is None:
            unknown_ids.append(rid)
            continue
        for c in REVIEW_COLS:
            row[c] = rev.get(c, "")
        value = rev.get("review_corrected_value", "").strip()
        if rev.get("review_status", "").strip() in ("corrected", "disputed") and value:
            original = json.loads(row.get("original_values") or "{}")
            for part in splitter.split(value):
                field, sep, new = part.partition("=")
                field = field.strip()
                if not sep or field not in cols or field in REVIEW_COLS:
                    unknown_fields.add(field)
                    continue
                original.setdefault(field, row.get(field, ""))
                row[field] = new.strip()
                applied += 1
            row["original_values"] = json.dumps(original, ensure_ascii=False)

    shutil.copy2(tracker, tracker.with_suffix(tracker.suffix + ".bak"))
    save(tracker, cols, rows, key, sheet)
    log.info("merged %d reviews, %d field corrections", len(reviews), applied)
    if unknown_ids:
        log.warning("ids not in tracker: %s", ", ".join(unknown_ids))
    if unknown_fields:
        log.warning("fields not in tracker (skipped): %s", ", ".join(sorted(unknown_fields)))


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    args, sheet = sys.argv[1:], None
    if "--sheet" in args:
        i = args.index("--sheet")
        sheet = args[i + 1]
        del args[i:i + 2]
    if len(args) < 2:
        sys.exit(__doc__)
    main(Path(args[0]), [Path(p) for p in args[1:]], sheet)
