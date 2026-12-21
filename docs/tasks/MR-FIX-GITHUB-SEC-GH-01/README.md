# Task Handoff — `MR-FIX-GITHUB-SEC-GH-01` & `MR-FIX-GITHUB-SEC-GH-02`

## English Summary
- **SEC-GH-01:** Replaced deprecated `@main` reusable callers in `templates/metarang-core.yml` with immutable `WORLD-OF-METARANG/ci-actions/.github/workflows/reusable-*@v2` (including `reusable-arbitration-gate.yml@v2` and `reusable-domain-pr-gates.yml@v2`), fixed the single-brace `${ secrets.GEMINI_API_KEY }` syntax bug to `${{ secrets.GEMINI_API_KEY }}`, and enforced `ai-spec-gate.needs: [governance, security-gate]`.
- **SEC-GH-02:** Installed `.github/workflows/metarang-core.yml` for `WORLD-OF-METARANG/.github` itself and added deterministic workflow & Python script regression tests in `tests/test_workflows_and_scripts.py`.
- **Verification:**
  ```bash
  python3 -m py_compile scripts/bootstrap_org_teams.py scripts/configure_repo_standards.py scripts/verify_releases_after_transfer.py
  python3 -m unittest discover -s tests -v
  ```

## خلاصه فارسی
- **SEC-GH-01:** جایگزینی ورک‌فلوهای منقضی `@main` در `templates/metarang-core.yml` با `ci-actions@v2`، اصلاح خطای نحوی `${ secrets.GEMINI_API_KEY }` به `${{ secrets.GEMINI_API_KEY }}` و افزودن `needs: [governance, security-gate]` و `reusable-arbitration-gate.yml@v2`.
- **SEC-GH-02:** نصب `.github/workflows/metarang-core.yml` روی خود مخزن `.github` و افزودن تست‌های رگرسیون در `tests/test_workflows_and_scripts.py`.
