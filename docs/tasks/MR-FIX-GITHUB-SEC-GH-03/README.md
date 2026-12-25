# Task Handoff — `MR-FIX-GITHUB-SEC-GH-03` & `MR-FIX-GITHUB-SEC-GH-04`

## 1. Technical Architecture & Remediated Findings (English)
- **`SEC-GH-03` (`#6` — `scripts/configure_repo_standards.py`, `ALG-DAO-07`):**
  - Enforces all 5 ratified required status checks (`governance`, `auto-ci`, `security-gate / security-summary-gate`, `arbitration-gate`, `ai-spec-gate`) plus `unit-tests` for `ci-actions`.
  - Sets `enforce_admins: True` and `require_code_owner_reviews: bool(has_codeowners)` by default on `main` branch protection payloads.
  - Preserves safe read-only `--dry-run` default (`apply=False`), adds deterministic live branch-protection drift detection (`drifted`, `drift_reasons`), and fails closed (`exit 2`) if `--apply` and `--dry-run` are combined.
  - Resolves all active repositories dynamically from `WORLD-OF-METARANG/task-hub/schema/repo-registry.json` (`AE-HC-02`).
- **`SEC-GH-04` (`#8` — `profile/README.md`, `SECURITY.md`, `requirements.txt`, `governance/repo-migration-map.json`):**
  - Updated `SECURITY.md` and `CONTRIBUTING.md` from deprecated `WORLD-OF-METARANG/security-gate` to `WORLD-OF-METARANG/ci-actions@v2`.
  - Added pinned `requirements.txt` (`requests==2.34.2`, `pytest==9.2.0`), activating `ci-python` automated test execution in `reusable-auto-ci.yml@v2`.
  - Synchronized `profile/README.md`, `README.md`, and `docs/i18n/README.{fa,ar,ru,zh,tr,ja}.md` with monotonic `METARANG-DOC-REV` (`DOC-01`/`DOC-03`), `Schema.org` microdata, and Living Constitution `v2.9.0`.
- **Control-Plane M0.5 Metadata & Hygiene:**
  - Added root `.gitignore`, `metarang.dna.json` (`dna_schema_version: "2.1.0"`), `AGENTS.md` (Section `## 0. Autonomous Preflight Bootloader`), and explicit top-level `permissions: {}` in `.github/workflows/metarang-core.yml` & `templates/metarang-core.yml`.

## 2. معماری فنی و خلاصه اصلاحات (فارسی)
- **`SEC-GH-03` (`#6` — استانداردسازی محافظت شاخه‌ها `ALG-DAO-07`):** فعال‌سازی ۵ گیت الزامی شامل `security-gate / security-summary-gate`، تنظیم پیش‌فرض `enforce_admins: True` و `require_code_owner_reviews: bool(has_codeowners)`، حفظ حالت ایمن پیش‌فرض `--dry-run` بدون تغییر روی مخازن زنده، و تشخیص قطعی انحراف تنظیمات (`drift_reasons`) از روی `repo-registry.json`.
- **`SEC-GH-04` (`#8` — پروفایل سازمانی و سیاست امنیت):** به‌روزرسانی `SECURITY.md` به `WORLD-OF-METARANG/ci-actions@v2`، افزودن `requirements.txt` پین‌شده، همگام‌سازی ۷زبانه پروفایل با ارتقای یکنواخت `METARANG-DOC-REV` و افزودن شناسنامه `metarang.dna.json` (`v2.1.0`)، `AGENTS.md` و `.gitignore`.

## 3. Local Verification Commands
```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m py_compile scripts/bootstrap_org_teams.py scripts/configure_repo_standards.py scripts/ruleset_standards.py scripts/verify_releases_after_transfer.py
PYTHONDONTWRITEBYTECODE=1 pytest -v tests/
```
