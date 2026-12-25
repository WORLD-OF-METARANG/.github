# Contributing to WORLD-OF-METARANG | راهنمای مشارکت در متارنگ

Welcome to the **WORLD-OF-METARANG** open-source ecosystem! Every repository in this organization follows a unified, automated workflow so contributors can build a verifiable **International Open-Source Resume**.

---

## 1. Unified Contribution Flow (English)

1. **Claim a Task:** Browse active tasks in [`WORLD-OF-METARANG/task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) or the target repository and comment:
   ```text
   /apply @your-github-username HM-xxxxxxx
   ```
   Wait for a domain lead to confirm with `/assign @your-github-username`.
2. **Fork & Branch:** Fork the target repository and create a clean branch from `staging` (for Dokploy-deployed services) or `main`:
   - `feat/<task-uid>-short-description`
   - `fix/<task-uid>-short-description`
   - `docs/<task-uid>-short-description`
3. **Conventional Commits (Required):**
   - `feat(scope): add citizen challenge escrow wizard`
   - `fix(scope): resolve RTL modal overflow on mobile`
   - `chore(deps): align three.js to 0.185`
4. **Pull Request Requirements (Hard Gates):**
   Every PR is automatically evaluated by centralized workflows in `WORLD-OF-METARANG/ci-actions@v2`:
   - **Mandatory Identity & License:** Must include `Citizen-ID: HM-xxxxxxx` and checked DCO / License Agreement boxes.
   - **100% Automated Tests:** Stack-specific build, lint, unit/E2E, or Foundry tests must pass completely.
   - **Security Gate:** Must pass `security-gate / security-summary-gate` (`ci-actions@v2` SAST/secrets/dependency audit).
   - **Arbitration & Gemini AI Spec Hard Gates:** Must pass 5/5 Control-Plane Arbitration Quorum (`arbitration-gate`) and `gemini-spec-hard-gate` (`ai-spec-gate`).
   - **Human Review:** Requires at least **1 approving review** from the owning team before Squash & Merge.
5. **KPI Verification & Resume Issuance:**
   After merge, your final score (`S_final = S_task × Q_exec`), AI evaluation report, SLA adherence, and review efficiency are automatically recorded in `WORLD-OF-METARANG/task-hub`.

---

## ۲. مسیر استاندارد مشارکت (فارسی)

1. **انتخاب و ثبت درخواست تسک:** زیر تسک موردنظر کامنت `/apply @username HM-xxxxxxx` را ثبت کنید و منتظر تأیید لید (`/assign`) بمانید.
2. **فورک و ساخت برنچ:** از مخزن هدف Fork بگیرید و برنچ خود را بر اساس استاندارد `feat/*` یا `fix/*` (از روی `staging` در پروژه‌های کدی دارای استیج، یا از روی `main`) ایجاد کنید.
3. **گیت‌های الزامی مرج (Hard Gates):**
   - درج دقیق `Citizen-ID: HM-xxxxxxx` و تیک زدن تعهدنامه لایسنس (DCO) در فرم Pull Request
   - رعایت استاندارد Conventional Commits در عنوان PR
   - پاس شدن ۱۰۰٪ تست‌های خودکار، گیت امنیتی (`security-gate`) و **گیت هوشمند انطباق تسک (Gemini AI Spec Hard Gate)**
   - دریافت حداقل **۱ تأیید انسانی** از تیم مالک مخزن جهت ادغام به‌صورت **Squash & Merge**
4. **ثبت خودکار در رزومه بین‌المللی متن‌باز:** پس از مرج، امتیاز نهایی بر اساس ۵ شاخص KPI (امنیت، تست، کیفیت بازبینی، زمان تحویل SLA و مستندسازی) و کارنامه تخصصی شما در مخزن `task-hub` ثبت می‌شود.
