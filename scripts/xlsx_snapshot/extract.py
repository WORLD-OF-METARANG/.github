#!/usr/bin/env python3
"""Local deterministic .xlsx -> JSON extractor for WORLD-OF-METARANG Master Sheet snapshots."""
from __future__ import annotations

import argparse
from datetime import date, datetime
import hashlib
import json
from pathlib import Path
from typing import Any

import openpyxl


def _json_cell(val: Any) -> Any:
    if val is None:
        return ""
    if isinstance(val, (datetime, date)):
        return val.isoformat()
    if isinstance(val, (bool, int, float, str)):
        return val
    return str(val)


def _trim_trailing_empty(seq: list[Any]) -> list[Any]:
    end = len(seq)
    while end > 0 and (seq[end - 1] is None or str(seq[end - 1]).strip() == ""):
        end -= 1
    return seq[:end]


def extract_xlsx_to_json(xlsx_path: Path, output_path: Path | None = None) -> dict[str, Any]:
    raw_bytes = xlsx_path.read_bytes()
    digest = hashlib.sha256(raw_bytes).hexdigest()
    wb = openpyxl.load_workbook(xlsx_path, data_only=True, read_only=True)
    tabs_out: list[dict[str, Any]] = []
    total_data_rows = 0

    try:
        for ws in wb.worksheets:
            raw_rows = [list(r) for r in ws.iter_rows(values_only=True)]
            if not raw_rows:
                tabs_out.append({"tab_name": ws.title, "headers": [], "monitor_ribbon": [], "row_count": 0, "records": []})
                continue

            headers_raw = _trim_trailing_empty([_json_cell(c) for c in raw_rows[0]])
            col_n = len(headers_raw)
            headers = [str(h).strip() or f"col_{i + 1}" for i, h in enumerate(headers_raw)]

            start_idx = 1
            monitor_ribbon: list[Any] = []
            if len(raw_rows) > 1 and str(raw_rows[1][0] or "").startswith("📊"):
                monitor_ribbon = [_json_cell(c) for c in raw_rows[1][:col_n]]
                start_idx = 2

            records: list[dict[str, Any]] = []
            for r in raw_rows[start_idx:]:
                sliced = [_json_cell(r[i]) if i < len(r) else "" for i in range(col_n)]
                if any(str(v).strip() for v in sliced):
                    records.append({headers[i]: sliced[i] for i in range(col_n)})

            total_data_rows += len(records)
            tabs_out.append({
                "tab_name": ws.title,
                "headers": headers,
                "monitor_ribbon": monitor_ribbon,
                "row_count": len(records),
                "records": records,
            })
    finally:
        wb.close()

    doc: dict[str, Any] = {
        "schema_version": "1.0.0",
        "source_file": xlsx_path.name,
        "source_sha256": digest,
        "tab_count": len(tabs_out),
        "total_records": total_data_rows,
        "tabs": tabs_out,
    }
    if output_path is not None:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    return doc


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Extract sanitized Master Sheet .xlsx snapshot into structured JSON.")
    ap.add_argument("input", type=Path)
    ap.add_argument("-o", "--output", default=None, type=Path)
    args = ap.parse_args(argv)
    doc = extract_xlsx_to_json(args.input, args.output)
    if args.output is None:
        print(json.dumps(doc, ensure_ascii=False, indent=2))
    else:
        print(json.dumps({"output_path": str(args.output), "tab_count": doc["tab_count"], "total_records": doc["total_records"]}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
