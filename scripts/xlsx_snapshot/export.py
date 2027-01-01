#!/usr/bin/env python3
"""Export Master Sheet .xlsx with SSRF guard, manifest fallback & anti-poisoning check."""
from __future__ import annotations

import argparse
import io
import json
import os
from pathlib import Path
import re
import zipfile

import openpyxl
import requests

SHEET_URL_RE = re.compile(r"^https://docs\.google\.com/spreadsheets/d/([A-Za-z0-9_-]{25,60})(?:/.*|\?.*)?$")
ALLOWED_HOSTS = ("docs.google.com", "googleusercontent.com")
POISON_ERRORS = frozenset({"#REF!", "#NAME?", "#VALUE!", "#ERROR!", "#N/A", "#DIV/0!", "#NUM!"})
DDE_PREFIXES = ("=cmd|", "+cmd|", "-cmd|", "@cmd|", "=powershell", "=importxml(", "=webservice(")
MAX_XLSX_BYTES = 50 * 1024 * 1024
MAX_UNZIPPED_BYTES = 120 * 1024 * 1024
PUBLIC_LINKS_RAW = "https://raw.githubusercontent.com/WORLD-OF-METARANG/task-hub/main/ledger/sheets/public-tab-links.json"
DEFAULT_REQUIRED_TABS = ("Dashboard_Summary", "Repo_Registry", "Issues_Queue")


def resolve_export_url(sheet_url: str | None = None) -> str:
    candidate = (sheet_url or os.environ.get("MASTER_SHEET_PUBLIC_URL") or "").strip()
    if not candidate:
        resp = requests.get(PUBLIC_LINKS_RAW, timeout=20)
        resp.raise_for_status()
        doc = resp.json()
        candidate = str(doc.get("spreadsheet_url") or next(iter((doc.get("tabs") or {}).values()), "")).strip()
    match = SHEET_URL_RE.match(candidate)
    if not match:
        raise ValueError("Invalid or untrusted Google Sheets URL format.")
    return f"https://docs.google.com/spreadsheets/d/{match.group(1)}/export?format=xlsx"


def verify_anti_poisoning(raw_bytes: bytes, required_tabs: tuple[str, ...] = DEFAULT_REQUIRED_TABS) -> dict[str, object]:
    if len(raw_bytes) < 512 or len(raw_bytes) > MAX_XLSX_BYTES or not raw_bytes.startswith(b"PK\x03\x04"):
        raise ValueError("Anti-poisoning veto: payload is not a bounded ZIP/OOXML workbook.")
    with zipfile.ZipFile(io.BytesIO(raw_bytes), "r") as zf:
        names = set(zf.namelist())
        if "[Content_Types].xml" not in names or "xl/workbook.xml" not in names:
            raise ValueError("Anti-poisoning veto: missing OOXML workbook manifest entries.")
        if sum(info.file_size for info in zf.infolist()) > MAX_UNZIPPED_BYTES:
            raise ValueError("Anti-poisoning veto: uncompressed OOXML exceeds zip-bomb ceiling.")

    wb = openpyxl.load_workbook(io.BytesIO(raw_bytes), data_only=False, read_only=True)
    try:
        sheet_names = tuple(wb.sheetnames)
        missing = [t for t in required_tabs if t not in sheet_names]
        if missing:
            raise ValueError(f"Anti-poisoning veto: missing required sheet tab(s): {missing}")
        checked_cells = 0
        for ws in wb.worksheets:
            for row in ws.iter_rows(values_only=True):
                for val in row:
                    if val is None:
                        continue
                    checked_cells += 1
                    sval = str(val).strip()
                    if sval in POISON_ERRORS or sval.lower().startswith(DDE_PREFIXES):
                        raise ValueError(f"Anti-poisoning veto: poisoned cell value in {ws.title}")
    finally:
        wb.close()
    return {"ok": True, "tab_count": len(sheet_names), "tabs": list(sheet_names), "checked_cells": checked_cells}


def build_xlsx_from_manifest_dir(manifest_dir: Path, output_path: Path) -> Path:
    manifest = json.loads((manifest_dir / "manifest.json").read_text(encoding="utf-8"))
    wb = openpyxl.Workbook()
    wb.remove(wb.active)
    for tab_meta in manifest.get("tabs") or []:
        tab_doc = json.loads((manifest_dir / str(tab_meta["file"])).read_text(encoding="utf-8"))
        ws = wb.create_sheet(title=str(tab_doc.get("tab_name") or tab_meta["tab_name"])[:31])
        if tab_doc.get("headers"):
            ws.append([str(h) for h in tab_doc["headers"]])
        for row in tab_doc.get("rows") or []:
            ws.append(["" if cell is None else cell for cell in row])
    output_path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(output_path)
    return output_path


def export_master_xlsx(
    output_path: Path,
    sheet_url: str | None = None,
    manifest_dir: Path | None = None,
    required_tabs: tuple[str, ...] = DEFAULT_REQUIRED_TABS,
) -> dict[str, object]:
    source_mode = "live_google_export"
    try:
        resp = requests.get(resolve_export_url(sheet_url), timeout=45, allow_redirects=True)
        host = requests.utils.urlparse(resp.url).hostname or ""
        if not any(host == h or host.endswith(f".{h}") for h in ALLOWED_HOSTS):
            raise ValueError(f"Untrusted redirect host during export: {host}")
        resp.raise_for_status()
        raw_bytes = resp.content
    except Exception:
        if manifest_dir is None or not (manifest_dir / "manifest.json").is_file():
            raise
        raw_bytes = build_xlsx_from_manifest_dir(manifest_dir, output_path).read_bytes()
        source_mode = "manifest_fallback"

    audit = verify_anti_poisoning(raw_bytes, required_tabs=required_tabs)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(raw_bytes)
    return {"output_path": str(output_path), "bytes": len(raw_bytes), "source_mode": source_mode, **audit}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Export & anti-poison-check Master Google Sheet .xlsx.")
    ap.add_argument("-o", "--output", required=True, type=Path)
    ap.add_argument("--sheet-url", default=None)
    ap.add_argument("--manifest-dir", default=None, type=Path)
    args = ap.parse_args(argv)
    print(json.dumps(export_master_xlsx(args.output, args.sheet_url, args.manifest_dir), ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
