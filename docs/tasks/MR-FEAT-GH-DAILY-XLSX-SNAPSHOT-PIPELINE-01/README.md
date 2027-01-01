# Task Handoff — `MR-FEAT-GH-DAILY-XLSX-SNAPSHOT-PIPELINE-01`

- **Epic / Milestone:** `EP-ORG-SHOWCASE-3D-01` · `MS-ORG-3D-SHOWCASE-V1` (`M14-S2`, `task-hub#309`)
- **Target Repository:** `WORLD-OF-METARANG/.github` (`Citizen-ID: HM-2000001`)

## Summary (EN)
Implements the modular daily `.xlsx` Master Governance Sheet snapshot pipeline (`AE-MOD-01 <= 125 LOC` per file):
1. `scripts/xlsx_snapshot/export.py`: Validates HTTPS Google Sheets export URLs, blocks HTML/login-wall/zip-bomb/formula-error/DDE poisoning, and supports `task-hub` 17-tab manifest fallback.
2. `scripts/xlsx_snapshot/sanitize.py`: Scrubs `openpyxl` author/revision/custom properties, removes cell comments, rejects secret leaks, and normalizes ZIP timestamps deterministically.
3. `scripts/xlsx_snapshot/extract.py`: Converts sanitized `.xlsx` snapshots into deterministic UTF-8 LF JSON while preserving Row-2 `📊` monitor ribbons.
4. `.github/workflows/daily-xlsx-snapshot.yml`: 40-char SHA-pinned daily workflow (`permissions: {{}}` at root) publishing `daily-xlsx-latest` and dated `xlsx-snapshot-YYYY-MM-DD` GitHub Release archives.

## خلاصه تحویل فنی (FA)
پیاده‌سازی پایپلاین ماژولار خروجی روزانه `.xlsx` شیت مرکزی حاکمیت با رعایت سقف `AE-MOD-01` (حداکثر ۱۲۵ خط در هر ماژول): بررسی ضدمسموم‌سازی ساختار OOXML و سلول‌ها، پاک‌سازی کامل فراداده و کامنت‌ها با `openpyxl`، بازبسته‌بندی قطعی ZIP، استخراج‌گر محلی `.xlsx` به `JSON` و انتشار خودکار در GitHub Releases با اکشن‌های پین‌شده ۴۰ کاراکتری.
