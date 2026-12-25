<!-- METARANG-7LANG-HEADER-START -->
<!-- METARANG-DOC-REV: 2026-12-25T20:30:00Z | MR-FIX-GITHUB-SEC-GH-03 -->
<div itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / .github" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/.github" />
  <meta itemprop="programmingLanguage" content="Markdown (Org Profile & Governance), Python 3.12, JSON, GitHub Actions YAML" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="en-US" />
</div>

![Audit Version](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![41-Repo Readiness](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![8 Operational Flows](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**Official Languages (7/7):** [English](https://github.com/WORLD-OF-METARANG/.github/blob/main/profile/README.md) · [فارسی](https://github.com/WORLD-OF-METARANG/.github/blob/main/docs/i18n/README.fa.md) · [العربية](https://github.com/WORLD-OF-METARANG/.github/blob/main/docs/i18n/README.ar.md) · [Русский](https://github.com/WORLD-OF-METARANG/.github/blob/main/docs/i18n/README.ru.md) · [简体中文](https://github.com/WORLD-OF-METARANG/.github/blob/main/docs/i18n/README.zh.md) · [Türkçe](https://github.com/WORLD-OF-METARANG/.github/blob/main/docs/i18n/README.tr.md) · [日本語](https://github.com/WORLD-OF-METARANG/.github/blob/main/docs/i18n/README.ja.md)

> **Architectural Role (`devops-cybersecurity` · `REPO-002`):** Constitutional GitHub Organization Profile, Community Health Defaults, Nested Team RBAC Manifests, and Provisioning CLI Hub governing all active repositories (dynamically resolved via `WORLD-OF-METARANG/task-hub/schema/repo-registry.json`, currently 41) under `ci-actions@v2` Zero-Override Hard Gates.
<!-- METARANG-7LANG-HEADER-END -->

# 🏛️ WORLD-OF-METARANG/.github — Constitutional Organization Hub (`repo-registry.json` · `ci-actions@v2`)

`WORLD-OF-METARANG/.github` (`REPO-002`, `GNU AGPL-3.0-only`) is the Tier-0 Constitutional repository automatically inherited across all active repositories in [`WORLD-OF-METARANG`](https://github.com/WORLD-OF-METARANG) (dynamically resolved from `task-hub/schema/repo-registry.json`).

> **Canonical 7-Language Organization Profile:** See [`profile/README.md`](profile/README.md) (synchronized with `docs/i18n/README.{fa,ar,ru,zh,tr,ja}.md`).

## Governance Architecture & Active Components
- **[`profile/README.md`](profile/README.md)** — Canonical 7-language organization landing profile (`en`, `fa`, `ar`, `ru`, `zh`, `tr`, `ja`) with Schema.org `SoftwareSourceCode` microdata, dynamic domain taxonomy, and live 3D Neural Architecture Map.
- **Centralized CI/CD & Zero-Override Security Engine (`WORLD-OF-METARANG/ci-actions@v2`):** All reusable workflows (`reusable-pr-governance.yml`, `reusable-auto-ci.yml` with `ci-docs-7lang-parity`, `reusable-security-gate.yml`, `reusable-arbitration-gate.yml`, `reusable-ai-spec-gate.yml`, `reusable-domain-pr-gates.yml`, `reusable-post-merge-doc-sync.yml`, `reusable-semantic-release.yml`, `reusable-issue-guard.yml`) are governed in [`WORLD-OF-METARANG/ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) and pinned via `@v2`.
- **Single-Point Task Intake (`WORLD-OF-METARANG/task-hub`):** Enforced via `.github/ISSUE_TEMPLATE/config.yml` (`blank_issues_enabled: false`) routing all task/RFC intake to [`WORLD-OF-METARANG/task-hub`](https://github.com/WORLD-OF-METARANG/task-hub), while code repos accept structured bug reports (`bug_report.yml`).
- **Community Health & Control-Plane Metadata:** `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md`, `SECURITY.md`, `PULL_REQUEST_TEMPLATE.md`, `AGENTS.md`, `GEMINI.md`, `metarang.dna.json` (`v2.1.0`), and pinned `requirements.txt`.
- **Organization RBAC, Webhook IaC & Migration Manifests (`governance/`):** `org-teams.json` (6 parent divisions, 19 nested teams), `org-webhooks.json`, and `repo-migration-map.json`.
- **Provisioning CLI Scripts (`scripts/`):** `bootstrap_org_teams.py`, `configure_repo_standards.py` (`ALG-DAO-07`, safe `--dry-run` default), `ruleset_standards.py`, and `verify_releases_after_transfer.py`.

## Mandatory Local Verification
```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m py_compile scripts/bootstrap_org_teams.py scripts/configure_repo_standards.py scripts/ruleset_standards.py scripts/verify_releases_after_transfer.py
PYTHONDONTWRITEBYTECODE=1 pytest -v tests/
```

- **REPO-041:** [`WORLD-OF-METARANG/multiverse-foundation`](https://github.com/WORLD-OF-METARANG/multiverse-foundation) — `AGPL-3.0-only` (`<1,000 LOC` MFL Micro-Compiler & 4-Tier IoT Synthesizer)

---

<!-- METARANG-GOV-GRAPH:START -->
## Live Governance, Cross-Repo Topology & Master Sheet Graph

![GOV-STAGE-11](https://img.shields.io/badge/Governance-PR_%E2%86%92_main_(ci--actions%40v2)-10b981)

- **Canonical Role & Layer:** `.github` · `core` / `governance-org-profile` (`ci_profile: org-profile`) — Organization profile, community health files & GitHub org governance bootstrap | پروفایل سازمانی، اسناد حاکمیتی و اسکریپت‌های استانداردسازی گیت‌هاب متارنگ
- **GOV-STAGE-11 Delivery Route:** Direct governance-gated `PR -> main` (`dokploy_stage_enabled: false`)
- **Governance Control Plane:** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [Living Constitution `v2.9.0`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json)
- **Upstream Providers:** [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub)
- **Downstream Consumers (`LOCKSTEP` Peers):** None (independent leaf/control-plane node)
- **Cataloged Core Algorithms (`GOV-ALGO-10`):** [`ALG-DAO-07`](https://github.com/WORLD-OF-METARANG/.github/blob/main/scripts/configure_repo_standards.py#L199-L267) (configure_one) · [Central Registry](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json)
- **Live 10-Tab Master Google Sheet (Public Commenter Deep-Links):** [1. `Discussions_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [2. `Repo_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [3. `Issues_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [4. `Dashboard_Summary`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [5. `Repo_Readmes_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [6. `Org_Audit_Snapshots`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [7. `Contributors_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [8. `Forensic_Bugs_Tracker`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [9. `Historical_Tasks_Catalog`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [10. `Core_Algorithms_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->
