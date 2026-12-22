# GEMINI.md — Canonical AI Agent & Gemini CLI Context (`WORLD-OF-METARANG/.github` · `REPO-002`)

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Baseline Commit:** `e39489b1d27219dcc76edb7fe9e910e31d2a0701`  
> **Forensic Vault Reference:** `WORLD-OF-METARANG/audit-engine/catalog/devops-cybersecurity/.github/FORENSIC_DOSSIER.md`

## 1. Repository Identity, 4D Taxonomy & Blast Radius
- **Repository:** `WORLD-OF-METARANG/.github` (`REPO-002` / operational alias `REPO-037`) · License `AGPL-3.0-only`
- **Science Branch:** `devops-cybersecurity`
- **Execution Plane:** `AI-Governance-Specs` (`declarative-schema-or-ci`)
- **Criticality Tier:** `Tier-0-Constitutional` (`85%` Audit Readiness Score)
- **Source Footprint:** `16` tracked files, `350` source/workflow LOC (`350` total code LOC), `0` test file(s) (`0` test cases), **`16` indexed symbols**.
- **Atomic-Lock Peers:** `ci-actions`, `task-hub`, `repo-topology`, `audit-engine`.

## 2. Ground-Truth Module Boundaries & Active Security Alerts
- **`scripts/bootstrap_org_teams.py` (`75` LOC, `python`):** `ORG`, `TOKEN`, `HEADERS`, `ensure_team`, `main`
- **`scripts/configure_repo_standards.py` (`146` LOC, `python`):** `TOKEN`, `HEADERS`, `REQUIRED_CHECKS`, `configure_one`, `main`
- **`scripts/verify_releases_after_transfer.py` (`81` LOC, `python`):** `TOKEN`, `HEADERS`, `SNAP_FILE`, `fetch_releases`, `main`
- **`templates/metarang-core.yml` (`48` LOC, `workflow`):** `MetaRang Unified Governance & CI`

### Active Forensic Alerts (`AUDIT-v2026.12.19-R3`)
- **`SEC-GH-01` (CRITICAL)** — `templates/metarang-core.yml:20-45`: 4 reusable jobs point to mutable deprecated `@main` paths under `WORLD-OF-METARANG/.github/.github/workflows/reusable-*.yml@main` instead of `ci-actions@v2`, `ai-spec-gate` omits `security-gate` from `needs`, and line 45 has broken single-brace `${ secrets.GEMINI_API_KEY }`.
- **`SEC-GH-02` (HIGH)** — `.github/workflows/`: Repository lacks its own `.github/workflows/metarang-core.yml` CI caller on `origin/main` and has `0` unit tests for its `302` LOC of privileged org-admin Python scripts.
- **`SEC-GH-03` (HIGH)** — `scripts/configure_repo_standards.py:32-36,59-127`: `REQUIRED_CHECKS` omits `security-gate / security-summary-gate`, branch protection disables `enforce_admins` and `require_code_owner_reviews`, and mutating GitHub API calls (`post`/`patch`/`put`) do not check `raise_for_status()`.
- **`SEC-GH-04` (MEDIUM)** — `profile/README.md & SECURITY.md & governance/repo-migration-map.json`: `profile/README.md` static repository count resolved (aligned dynamically to `task-hub/schema/repo-registry.json`, 41 active repos), `SECURITY.md` cites deprecated `WORLD-OF-METARANG/security-gate` instead of `ci-actions@v2`, and `scripts/*.py` lack pinned `requirements.txt`.

## 3. Mandatory Verification & Governance Workflow
- **No Direct Main Commits:** Every change requires an approved `WORLD-OF-METARANG/task-hub` `Task-UID`, DCO sign-off (`git commit -s`), valid `Citizen-ID`, and `Closes WORLD-OF-METARANG/.github#<issue>`.
- **Mandatory Local Verification Command:**
  ```bash
  python3 -m py_compile scripts/bootstrap_org_teams.py scripts/configure_repo_standards.py scripts/verify_releases_after_transfer.py
  ```
- **Zero-Override Invariants:** Enforce LF line endings, 40-char Commit SHA pinning for all third-party GitHub Actions, SHA-256 digests (`hashlib.sha256`), and zero inline SAST or secret-scanner bypass annotations.

## 4. Autonomous Gemini CLI & MCP Tooling
- Inspect `code-graph/snapshots/repos/.github.symbols.json` and call `get_repo_evidence_pack(".github")` on `audit-engine/mcp/polyrepo-stdio-server.mjs` or `dev_get_repo_topology_impact` on `ai-mcp-server` (`/mcp/dev`) before changing any contract, workflow, or policy boundary.

---

<!-- METARANG-GOV-GRAPH:START -->
## Live Governance Graph & Agent Preflight (`v2.3.0`)
- **Preflight CLI:** `python3 ../task-hub/scripts/metarang_preflight.py --repos .github --format markdown --live-leases`
- **Edge MCP Tool:** `metarang_get_live_governance_context({ "repos": [".github"] })`
- **Living Constitution:** [`governance-constitution.json`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json) (`v2.3.0` · `AE-MOD-01`, `AE-HC-02`, `GOV-STAGE-11`, `GOV-RCA-12`)
- **GOV-STAGE-11 Branch Rule:** Non-Dokploy repository (`dokploy_stage_enabled: false`): open DCO-signed PRs directly against `main` with `ci-actions@v2` gates.
- **Upstream Providers:** `ci-actions`, `task-hub` · **Downstream `LOCKSTEP` Consumers:** None
- **Cataloged `ALG-*` Guards (`CG-ALGO-01`):** `ALG-DAO-07` ([registry](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json))
- **Local Verification Commands:** `pytest -v tests/`
- **Master Google Sheet (10 Live Commenter Tabs):** [Discussions_Queue](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [Repo_Registry](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [Issues_Queue](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [Dashboard_Summary](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [Repo_Readmes_Master](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [Org_Audit_Snapshots](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [Contributors_Master](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [Forensic_Bugs_Tracker](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [Historical_Tasks_Catalog](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [Core_Algorithms_Registry](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->
