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
- **`SEC-GH-04` (MEDIUM)** — `profile/README.md & SECURITY.md & governance/repo-migration-map.json`: `profile/README.md` cites stale '35 Repositories' (actual: 40), `SECURITY.md` cites deprecated `WORLD-OF-METARANG/security-gate` instead of `ci-actions@v2`, and `scripts/*.py` lack pinned `requirements.txt`.

## 3. Mandatory Verification & Governance Workflow
- **No Direct Main Commits:** Every change requires an approved `WORLD-OF-METARANG/task-hub` `Task-UID`, DCO sign-off (`git commit -s`), valid `Citizen-ID`, and `Closes WORLD-OF-METARANG/.github#<issue>`.
- **Mandatory Local Verification Command:**
  ```bash
  python3 -m py_compile scripts/bootstrap_org_teams.py scripts/configure_repo_standards.py scripts/verify_releases_after_transfer.py
  ```
- **Zero-Override Invariants:** Enforce LF line endings, 40-char Commit SHA pinning for all third-party GitHub Actions, SHA-256 digests (`hashlib.sha256`), and zero inline SAST or secret-scanner bypass annotations.

## 4. Autonomous Gemini CLI & MCP Tooling
- Inspect `code-graph/snapshots/repos/.github.symbols.json` and call `get_repo_evidence_pack(".github")` on `audit-engine/mcp/polyrepo-stdio-server.mjs` or `dev_get_repo_topology_impact` on `ai-mcp-server` (`/mcp/dev`) before changing any contract, workflow, or policy boundary.
