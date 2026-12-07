# 🏛️ WORLD-OF-METARANG/.github — Organization Governance & Zero-Touch CI/CD Core

This special repository automatically applies community health files (`CONTRIBUTING.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `PULL_REQUEST_TEMPLATE.md`) and hosts all centralized **Reusable Workflows** for every repository under [`WORLD-OF-METARANG`](https://github.com/WORLD-OF-METARANG).

## Contents
- `profile/README.md` — Bilingual (EN + FA) official organization profile
- `.github/workflows/reusable-pr-governance.yml` — Conventional Commits, `Citizen-ID: HM-xxxxxxx` & DCO Hard Gate
- `.github/workflows/reusable-auto-ci.yml` — Zero-Touch Auto-Detect Stack CI (Next.js/React, Go, Laravel, Foundry, Python, JSON/GeoJSON)
- `.github/workflows/reusable-ai-spec-gate.yml` — Gemini AI Spec Hard Gate & KPI report generator
- `.github/workflows/reusable-semantic-release.yml` — Automated SemVer & GitHub Releases
- `templates/metarang-core.yml` — Thin caller workflow deployed into every repository
- `governance/org-teams.json` — Nested Parent → Child team hierarchy & RBAC
- `governance/repo-migration-map.json` — Complete 29-repo migration & short international naming blueprint
- `scripts/` — Automated scripts to create nested teams, verify Releases, and standardize repos on GitHub Free
