<!-- METARANG-7LANG-HEADER-START -->
<!-- METARANG-DOC-REV: 2026-12-21T07:50:00Z | MR-IDEA-RFC-001-BIRTH-REPO041-MFL -->
<div itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / .github" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/.github" />
  <meta itemprop="programmingLanguage" content="Markdown (Org Profile & Governance), Python 3.12, JSON, GitHub Actions YAML" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="en-US" />
</div>

![Audit Version](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![41-Repo Readiness](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![8 Operational Flows](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**Official Languages (7/7):** [English](https://github.com/WORLD-OF-METARANG/.github/blob/main/profile/README.md) · [فارسی](https://github.com/WORLD-OF-METARANG/.github/blob/main/docs/i18n/README.fa.md) · [العربية](https://github.com/WORLD-OF-METARANG/.github/blob/main/docs/i18n/README.ar.md) · [Русский](https://github.com/WORLD-OF-METARANG/.github/blob/main/docs/i18n/README.ru.md) · [简体中文](https://github.com/WORLD-OF-METARANG/.github/blob/main/docs/i18n/README.zh.md) · [Türkçe](https://github.com/WORLD-OF-METARANG/.github/blob/main/docs/i18n/README.tr.md) · [日本語](https://github.com/WORLD-OF-METARANG/.github/blob/main/docs/i18n/README.ja.md)

> **Architectural Role (`devops-cybersecurity` · `REPO-002`):** Constitutional GitHub Organization Profile, Community Health Defaults, Nested Team RBAC Manifests, and Provisioning CLI Hub governing all **41 active repositories** of `WORLD-OF-METARANG` under `ci-actions@v2` Zero-Override Hard Gates.
<!-- METARANG-7LANG-HEADER-END -->

# 🏛️ WORLD-OF-METARANG/.github — Constitutional Organization Hub (41 Repositories · `ci-actions@v2`)

`WORLD-OF-METARANG/.github` (`REPO-002`, `GNU AGPL-3.0-only`) is the Tier-0 Constitutional repository automatically inherited across all **41 active repositories** in [`WORLD-OF-METARANG`](https://github.com/WORLD-OF-METARANG).

> **Canonical 7-Language Organization Profile:** See [`profile/README.md`](profile/README.md) (synchronized with `docs/i18n/README.{fa,ar,ru,zh,tr,ja}.md`).

## Governance Architecture & Active Components
- **[`profile/README.md`](profile/README.md)** — Canonical 7-language organization landing profile (`en`, `fa`, `ar`, `ru`, `zh`, `tr`, `ja`) with Schema.org `SoftwareSourceCode` microdata, 41-repository domain taxonomy, and live 3D Neural Architecture Map.
- **Centralized CI/CD & Zero-Override Security Engine (`WORLD-OF-METARANG/ci-actions@v2`):** All reusable workflows (`reusable-pr-governance.yml`, `reusable-auto-ci.yml` with `ci-docs-7lang-parity`, `reusable-security-gate.yml`, `reusable-ai-spec-gate.yml`, `reusable-domain-pr-gates.yml`, `reusable-post-merge-doc-sync.yml`, `reusable-semantic-release.yml`, `reusable-issue-guard.yml`) are governed in [`WORLD-OF-METARANG/ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) and pinned via `@v2`.
- **Single-Point Task Intake (`WORLD-OF-METARANG/task-hub`):** Enforced via `.github/ISSUE_TEMPLATE/config.yml` (`blank_issues_enabled: false`) routing all task/RFC intake to [`WORLD-OF-METARANG/task-hub`](https://github.com/WORLD-OF-METARANG/task-hub), while code repos accept structured bug reports (`bug_report.yml`).
- **Community Health Defaults:** `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md`, `SECURITY.md`, and `PULL_REQUEST_TEMPLATE.md` (requiring `Task-UID`, `Citizen-ID`, DCO Sign-Off, and AGPL-3.0 License Agreement).
- **Organization RBAC & Migration Manifests (`governance/`):** `org-teams.json` (6 parent divisions, 19 nested teams) and `repo-migration-map.json`.
- **Provisioning CLI Scripts (`scripts/`):** `bootstrap_org_teams.py`, `configure_repo_standards.py`, and `verify_releases_after_transfer.py`.

## Mandatory Local Verification
```bash
python3 -m py_compile scripts/bootstrap_org_teams.py scripts/configure_repo_standards.py scripts/verify_releases_after_transfer.py
```

- **REPO-041:** [`WORLD-OF-METARANG/multiverse-foundation`](https://github.com/WORLD-OF-METARANG/multiverse-foundation) — `AGPL-3.0-only` (`<1,000 LOC` MFL Micro-Compiler & 4-Tier IoT Synthesizer)
