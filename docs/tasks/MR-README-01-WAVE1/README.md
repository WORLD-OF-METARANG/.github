# `MR-README-01-WAVE1` — Full-Depth 7-Language Organization Profile, `GEMINI.md` & `AUDIT-v2026.12.19-R3` Sync on `.github`

- **Task-UID:** `MR-README-01-WAVE1`
- **Citizen-ID:** `HM-2000001`
- **Parent Epic:** https://github.com/WORLD-OF-METARANG/task-hub/issues/97
- **Parent Hub Issue:** https://github.com/WORLD-OF-METARANG/task-hub/issues/98
- **Repository Issue:** `WORLD-OF-METARANG/.github#1` (`Closes WORLD-OF-METARANG/.github#1`)
- **Audit Baseline:** `AUDIT-v2026.12.19-R3` · Commit `e39489b1d27219dcc76edb7fe9e910e31d2a0701` (`REPO-002` / operational alias `REPO-037`)

---

## Part I — English Technical Handoff

### 1. Architecture & Deliverables
This task upgrades `WORLD-OF-METARANG/.github` (`REPO-002`, `Tier-0-Constitutional`) to full 7-language enterprise documentation parity grounded in the `AUDIT-v2026.12.19-R3` forensic dossier and `code-graph/snapshots/repos/.github.symbols.json`:

- **`profile/README.md` (`en-US`, LTR):** Complete 8-section organization profile preserving the 3D Neural Architecture Map banner (updated from stale `35` to `40` active repositories & 8 automated cycles), Website/MCP/License/Contact badges, Schema.org `SoftwareSourceCode` microdata, 3 live `audit-engine` SVG badges, 7-language switcher pointing English to `profile/README.md`, 40-repository 7-domain matrix, 4D taxonomy table, two `mermaid` diagrams (topology flowchart + operational sequence), full file/symbol anatomy table, licensing matrix, CLI usage & verification commands, REST API environment matrix, `ci-actions@v2` 4-gate governance + active forensic findings (`SEC-GH-01`..`SEC-GH-04`), and `task-hub` XP Equity Ledger workflow.
- **Full-Depth 6-Language Mirrors (`docs/i18n/`):** Complete, non-summarized 8-section translations preserving every table, both `mermaid` diagrams, every CLI command, and canonical glossary terminology across:
  - `docs/i18n/README.fa.md` (`fa-IR`, full-document RTL)
  - `docs/i18n/README.ar.md` (`ar-SA`, full-document RTL)
  - `docs/i18n/README.ru.md` (`ru-RU`, LTR)
  - `docs/i18n/README.zh.md` (`zh-CN`, LTR)
  - `docs/i18n/README.tr.md` (`tr-TR`, LTR)
  - `docs/i18n/README.ja.md` (`ja-JP`, LTR)
- **`GEMINI.md`:** Synchronized from `WORLD-OF-METARANG/repo-topology/topology/agents-guides/.github.GEMINI.md`.

### 2. Local Verification Commands
```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m py_compile \
  scripts/bootstrap_org_teams.py \
  scripts/configure_repo_standards.py \
  scripts/verify_releases_after_transfer.py
python3 -m json.tool governance/org-teams.json > /dev/null
python3 -m json.tool governance/repo-migration-map.json > /dev/null
```

---

<div dir="rtl" lang="fa-IR">

## بخش دوم — مستند تحویل فنی تسک (فارسی)

### ۱. معماری و تحویل‌دادنی‌ها
در چارچوب تسک **`MR-README-01-WAVE1`**، مخزن حاکمیتی **`WORLD-OF-METARANG/.github`** (`REPO-002` / شناسه عملیاتی `REPO-037`) بر پایه گزارش ممیزی **`AUDIT-v2026.12.19-R3`** و اسنپ‌شات نمادهای **`code-graph`** به پوشش کامل ۷ زبانه ارتقا یافت:

- **پروفایل رسمی انگلیسی (`profile/README.md`):** بازنویسی جامع در ۸ بخش مهندسی با حفظ بنر سه‌بعدی نقشه معماری عصبی (به‌روزرسانی‌شده به **۴۰ مخزن فعال** و ۸ چرخه خودکار)، نشان‌های زنده بازرسی، میکرودیتای `Schema.org`، جدول کامل ۷ حوزه علمی-مهندسی برای تمام ۴۰ مخزن، جدول طبقه‌بندی ۴ بعدی، دو نمودار `mermaid`، کالبدشکافی فایل‌های سلامت جامعه و ۳ اسکریپت پایتون، ماتریس لایسنس (`GNU AGPL-3.0`، `MIT`، `CC BY-NC-SA 4.0`)، دستورات خط فرمان، ماتریس متغیرهای محیطی و GitHub REST API، یافته‌های فعال ممیزی (`SEC-GH-01` تا `SEC-GH-04`) و فرآیند **دفترکل منصفانه امتیاز XP و رزومه بین‌المللی** در `task-hub`.
- **ترجمه‌های کامل و هم‌عمق ۶ زبانه (`docs/i18n/README.{fa,ar,ru,zh,tr,ja}.md`):** ترجمه ۱۰۰٪ کامل تمامی ۸ بخش بدون خلاصه‌سازی، با حفظ تمامی جداول، هر دو نمودار `mermaid`، دستورات CLI و واژه‌نامه رسمی متارنگ (با پوشش کامل `dir="rtl"` برای نسخه‌های فارسی `fa-IR` و عربی `ar-SA`).
- **فایل راهنمای ایجنت (`GEMINI.md`):** همگام‌سازی‌شده با مخزن `repo-topology`.

### ۲. دستورات اعتبارسنجی محلی
- بررسی نحو ۳ اسکریپت پایتون با `PYTHONDONTWRITEBYTECODE=1 python3 -m py_compile` بدون تولید فایل `.pyc`
- اعتبارسنجی ساختاری فایل‌های `governance/org-teams.json` و `governance/repo-migration-map.json`
- کنترل پایان خطوط `LF` در تمام فایل‌های جدید و ویرایش‌شده و بررسی نبود هیچ کلیدواژه دورزدن اسکنرهای امنیتی

</div>
