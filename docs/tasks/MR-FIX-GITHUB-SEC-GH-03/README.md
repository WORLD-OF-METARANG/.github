# Task Handoff — `MR-FIX-GITHUB-SEC-GH-03` & `MR-FIX-GITHUB-SEC-GH-04`

## 1. Two-Stage Technical Architecture & Remediated Findings (English)
- **Stage 1 (`WORLD-OF-METARANG/.github#18` — Merge Commit `b83a9fd7`, `SEC-GH-03` `#6` & `SEC-GH-04` `#8`):**
  - Added `security-gate / security-summary-gate` to `REQUIRED_CHECKS` (`5` canonical checks, plus `unit-tests` on `ci-actions`), safe `--dry-run` default (`apply=False`, `exit 2` when `--apply` + `--dry-run` combined), and live `_compute_branch_drift` inspection across active repositories resolved dynamically from `WORLD-OF-METARANG/task-hub/schema/repo-registry.json` (`AE-HC-02`).
  - Remediated `SEC-GH-04` (`#8`) across `SECURITY.md`, `CONTRIBUTING.md`, pinned `requirements.txt`, monotonic `METARANG-DOC-REV` headers, `metarang.dna.json` (`v2.1.0`), `AGENTS.md`, and `.gitignore`.
- **Stage 2 (`SEC-GH-03` `#6` — `scripts/branch_protection_policy.py` + `scripts/configure_repo_standards.py`, `ALG-DAO-07`):**
  - **5-Gate `staging` Parity:** Upgraded `STAGING_REQUIRED_CHECKS` on Dokploy `staging` branches (`dokploy_stage_enabled: true`) from 3 checks to all 5 canonical required checks (`governance`, `auto-ci / ci-summary-gate`, `security-gate / security-summary-gate`, `arbitration-gate / governance-arbitration-quorum`, `ai-spec-gate / gemini-spec-hard-gate`) with `strict: True`, `required_approving_review_count: 1`, `require_code_owner_reviews: False`, `dismiss_stale_reviews: True`, `enforce_admins: False`, `required_linear_history: True`, `allow_force_pushes: False`, `allow_deletions: False`, and explicit `staging` drift reporting (`staging_drift_reasons`).
  - **Option-A `main` Policy:** Enforces all 5 canonical required checks (`6` checks including `unit-tests` on `ci-actions`), `require_code_owner_reviews: True`, `required_approving_review_count: 1`, `dismiss_stale_reviews: True`, `required_linear_history: True`, and Option-A `enforce_admins` (`False` strictly on `DIRECT_MAIN_BOT_WRITE_EXEMPT_REPOS` = `{"task-hub", "metarang-media", "assets-3d-models", "ui-ux", "core-algorithms", "executive-specs"}` or `bot_direct_main_writes: true`, and `True` on all remaining active repositories).
  - **Safety Lock (`ALG-DAO-07`):** Verified strictly via authenticated read-only `--dry-run` (`0` mutating GitHub API calls; live `--apply` deferred pending explicit Architect authorization).

## 2. معماری فنی دومرحله‌ای و خلاصه اصلاحات (فارسی)
- **مرحله اول (`WORLD-OF-METARANG/.github#18` — کامیت `b83a9fd7`):** رفع اولیه `SEC-GH-03` و بستن کامل `SEC-GH-04` (`#8`) شامل افزودن `security-summary-gate` به شاخه `main`، قفل ایمن `--dry-run`، فایل `requirements.txt` پین‌شده و شناسنامه `metarang.dna.json`.
- **مرحله دوم (`SEC-GH-03` `#6` — ماژول `scripts/branch_protection_policy.py` و `ALG-DAO-07`):**
  - **هم‌ترازی ۵ گیت در شاخه‌های `staging`:** ارتقای `STAGING_REQUIRED_CHECKS` در مخازن دارای `dokploy_stage_enabled: true` از ۳ گیت به هر ۵ گیت استاندارد به همراه گزارش دقیق انحرافات شاخه `staging` (`staging_drift_reasons`) با `enforce_admins: False` و `require_code_owner_reviews: False`.
  - **سیاست Option-A در شاخه `main`:** الزام `require_code_owner_reviews: True` در تمامی مخازن فعال، حفظ چک ششم `unit-tests` در `ci-actions`، و تنظیم هوشمند `enforce_admins: False` منحصراً برای ۶ مخزن دارای نوشتن مستقیم ربات‌های حاکمیتی (`task-hub`, `metarang-media`, `assets-3d-models`, `ui-ux`, `core-algorithms`, `executive-specs`) و `enforce_admins: True` برای سایر مخازن فعال، بدون اجرای `--apply` زنده.

## 3. Local Verification Commands
```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m py_compile scripts/bootstrap_org_teams.py scripts/branch_protection_policy.py scripts/configure_repo_standards.py scripts/ruleset_standards.py scripts/verify_releases_after_transfer.py
PYTHONDONTWRITEBYTECODE=1 pytest -v tests/
```
