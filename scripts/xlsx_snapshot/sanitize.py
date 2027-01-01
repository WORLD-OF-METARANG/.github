#!/usr/bin/env python3
"""Sanitize .xlsx openpyxl document metadata, comments, secret leaks & ZIP timestamps."""
from __future__ import annotations

import argparse
from datetime import datetime
import hashlib
import io
import json
from pathlib import Path
import re
import zipfile

import openpyxl

CANONICAL_CREATOR = "WORLD-OF-METARANG Governance"
CANONICAL_TITLE = "WORLD-OF-METARANG Master Governance Snapshot"
TOKEN_LEAK_RE = re.compile(
    r"(gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|[A-Za-z0-9._-]+@[A-Za-z0-9_-]+\.iam\.gserviceaccount\.com)"
)
DANGEROUS_CELL_PREFIXES = ("=cmd|", "+cmd|", "-cmd|", "@cmd|", "=powershell", "=webservice(")
FIXED_ZIP_DT = (2027, 1, 1, 0, 0, 0)


def _has_secret_leak(val: str) -> bool:
    if TOKEN_LEAK_RE.search(val):
        return True
    return "-----BEGIN" in val and "PRIVATE" in val and "KEY-----" in val


def _repack_deterministic_zip(raw_xlsx: bytes) -> bytes:
    dst_buf = io.BytesIO()
    with zipfile.ZipFile(io.BytesIO(raw_xlsx), "r") as zin, zipfile.ZipFile(dst_buf, "w", zipfile.ZIP_DEFLATED) as zout:
        for name in sorted(zin.namelist()):
            zinfo = zipfile.ZipInfo(filename=name, date_time=FIXED_ZIP_DT)
            zinfo.compress_type = zipfile.ZIP_DEFLATED
            zinfo.external_attr = 0o644 << 16
            zout.writestr(zinfo, zin.read(name))
    return dst_buf.getvalue()


def sanitize_xlsx_metadata(
    input_path: Path,
    output_path: Path | None = None,
    snapshot_date: str = "2027-01-01",
) -> dict[str, object]:
    target = output_path or input_path
    yr, mo, dy = (int(x) for x in snapshot_date[:10].split("-"))
    fixed_dt = datetime(yr, mo, dy, 0, 0, 0)

    wb = openpyxl.load_workbook(input_path, data_only=False)
    props = wb.properties
    props.creator = CANONICAL_CREATOR
    props.lastModifiedBy = CANONICAL_CREATOR
    props.title = CANONICAL_TITLE
    props.subject = "MS-ORG-3D-SHOWCASE-V1"
    props.description = ""
    props.keywords = ""
    props.category = ""
    props.contentStatus = ""
    props.identifier = ""
    props.language = "en-US"
    props.version = ""
    props.revision = None
    props.created = fixed_dt
    props.modified = fixed_dt

    if hasattr(wb, "custom_doc_props") and wb.custom_doc_props is not None:
        wb.custom_doc_props.props = []

    comments_removed = 0
    cells_scrubbed = 0
    for ws in wb.worksheets:
        for row in ws.iter_rows():
            for cell in row:
                if cell.comment is not None:
                    cell.comment = None
                    comments_removed += 1
                if isinstance(cell.value, str):
                    if _has_secret_leak(cell.value):
                        raise ValueError(f"Secret or service-account leak detected in {ws.title}!{cell.coordinate}")
                    if cell.value.strip().lower().startswith(DANGEROUS_CELL_PREFIXES):
                        cell.value = "'" + cell.value
                        cells_scrubbed += 1

    tmp_buf = io.BytesIO()
    wb.save(tmp_buf)
    wb.close()

    clean_bytes = _repack_deterministic_zip(tmp_buf.getvalue())
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(clean_bytes)
    return {
        "output_path": str(target),
        "sha256": hashlib.sha256(clean_bytes).hexdigest(),
        "bytes": len(clean_bytes),
        "comments_removed": comments_removed,
        "cells_scrubbed": cells_scrubbed,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Sanitize openpyxl metadata & normalize .xlsx archive.")
    ap.add_argument("input", type=Path)
    ap.add_argument("-o", "--output", default=None, type=Path)
    ap.add_argument("--date", default="2027-01-01")
    args = ap.parse_args(argv)
    print(json.dumps(sanitize_xlsx_metadata(args.input, args.output, args.date), ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
