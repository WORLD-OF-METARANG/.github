# Security Policy | سیاست امنیت و گزارش آسیب‌پذیری

**WORLD-OF-METARANG** treats security across smart contracts, Go microservices, web apps, 3D servers, and AI/MCP gateways as a Hard Gate.

## Reporting a Vulnerability (English)
- **DO NOT** open a public GitHub issue for unpatched security vulnerabilities.
- Send an encrypted or detailed report directly to: **[security@metarang.com](mailto:security@metarang.com)**
- Include: affected repository, reproduction steps / PoC, potential impact, and your `Citizen-ID` (if applicable).
- **Response SLA:** Initial acknowledgment within **24 hours**, triage within **72 hours**.

## Automated Pre-Merge Defense
All repositories in `WORLD-OF-METARANG` enforce centralized Zero-Override pre-merge security gates powered by `WORLD-OF-METARANG/ci-actions@v2` (`reusable-security-gate.yml@v2` — Gitleaks secret scanning, Semgrep SAST, Trivy vulnerability/dependency auditing, 40-char Action SHA pinning, and AI Red Team review).

---

## گزارش آسیب‌پذیری امنیتی (فارسی)
- لطفاً آسیب‌پذیری‌های امنیتی (به‌ویژه در قراردادهای هوشمند، سیستم احراز هویت SSO، میکروسرویس‌ها و کیف‌پول‌ها) را **هرگز در ایشوی عمومی** منتشر نکنید.
- گزارش فنی را مستقیماً به نشانی **[security@metarang.com](mailto:security@metarang.com)** ارسال نمایید.
- تأییدیه اولیه دریافت گزارش ظرف حداکثر **۲۴ ساعت** ارسال شده و پس از بررسی توسط تیم `sec-redteam` اقدام اصلاحی انجام می‌گیرد.
