# AI Agent Engineering Guide — `WORLD-OF-METARANG/.github` (`REPO-002`)

## 0. Autonomous Preflight Bootloader
Before designing, editing, or opening Pull Requests in `WORLD-OF-METARANG/.github` (`REPO-002`, operational alias `REPO-037`), AI agents MUST run live preflight discovery:
- **Local CLI Preflight:** `PYTHONDONTWRITEBYTECODE=1 python3 ../task-hub/scripts/metarang_preflight.py --repos .github`
- **Edge MCP Tool (`/mcp/dev`):** `metarang_get_live_governance_context({ "repos": [".github"] })`
- **Living Constitution (`v2.9.0`):** [`WORLD-OF-METARANG/executive-specs/constitution/governance-constitution.json`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json)

This repository is the constitutional GitHub Organization Profile (`profile/README.md`), Community Health Defaults hub, Nested Team RBAC & Webhook IaC store (`governance/`), and Repository Standards Reconciler (`ALG-DAO-07`) for the **WORLD-OF-METARANG** hyperscale open-source mesh (`100M+` concurrent user architecture; active repositories resolved dynamically from `WORLD-OF-METARANG/task-hub/schema/repo-registry.json` with zero hardcoded repository counts per `AE-HC-02`). Machine-readable metadata resides in `metarang.dna.json`.

## 1. Architectural Identity & Criticality
- **Layer / Science Branch:** `core` / `governance-org-profile`
- **Criticality Tier:** `Tier-0-Constitutional` (`GNU AGPL-3.0-only`)
- **Deployment Plane:** `AI-Governance-Specs` (`declarative-schema-or-ci`)

## 2. Pre-Merge Atomic Refactor & Safety Guards
- **Atomic Lock Peers:** `ci-actions`, `task-hub`, `repo-topology`, `audit-engine`, `executive-specs`, `code-graph`
- **Branch-Protection Reconciler Safety Lock (`ALG-DAO-07`):** `scripts/configure_repo_standards.py` MUST default to safe read-only `--dry-run` mode (`apply=False`). Never invoke `--apply` against live organization repositories without explicit Architect review and authorization.
- **Zero-Override & Monotonic Docs (`DOC-01`/`DOC-03`):** Enforce strict `LF` (`\n`) line endings, zero tracked `.pyc` binaries, 40-char Commit SHA pinning for third-party GitHub Actions, explicit least-privilege `permissions:`, DCO sign-off (`git commit -s`), valid `Task-UID` & `Citizen-ID`, and monotonically advancing `METARANG-DOC-REV` headers across `profile/README.md`, `README.md`, and `docs/i18n/README.{fa,ar,ru,zh,tr,ja}.md`.

## 3. Mandatory Verification Commands
- `PYTHONDONTWRITEBYTECODE=1 python3 -m py_compile scripts/bootstrap_org_teams.py scripts/configure_repo_standards.py scripts/ruleset_standards.py scripts/verify_releases_after_transfer.py`
- `PYTHONDONTWRITEBYTECODE=1 pytest -v tests/`
