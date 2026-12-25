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

### Forensic Alerts Ledger (`AUDIT-v2026.12.19-R3` -> Remediated in Control-Plane M0.5)
- **`SEC-GH-01` (CRITICAL — RESOLVED `#5`/`#9`/`#13`)** — `templates/metarang-core.yml` & `.github/workflows/metarang-core.yml`: Synchronized to canonical `WORLD-OF-METARANG/ci-actions/.github/workflows/reusable-*.yml@v2` with explicit `permissions: {}` and `ai-spec-gate.needs: [governance, security-gate]`.
- **`SEC-GH-02` (HIGH — RESOLVED `#7`/`#9`)** — `.github/workflows/metarang-core.yml` & `tests/`: Active self-CI caller and deterministic Python unit-test suites deployed.
- **`SEC-GH-03` (HIGH — CODE REMEDIATED `#6`, ORG `--apply` GATED)** — `scripts/configure_repo_standards.py`: Enforces 5 required checks (`security-gate / security-summary-gate`, `arbitration-gate / governance-arbitration-quorum`), `enforce_admins: True`, `require_code_owner_reviews: bool(has_codeowners)`, fail-closed `_assert_ok()`, and safe `--dry-run` drift inspection default.
- **`SEC-GH-04` (MEDIUM — RESOLVED `#8`)** — `profile/README.md`, `SECURITY.md`, `requirements.txt`, `governance/repo-migration-map.json`: Aligned dynamically to `task-hub/schema/repo-registry.json`, updated `SECURITY.md` to `WORLD-OF-METARANG/ci-actions@v2`, and added pinned `requirements.txt`.

## 3. Mandatory Verification & Governance Workflow
- **No Direct Main Commits:** Every change requires an approved `WORLD-OF-METARANG/task-hub` `Task-UID`, DCO sign-off (`git commit -s`), valid `Citizen-ID`, and `Closes`/`Refs WORLD-OF-METARANG/.github#<issue>`.
- **Mandatory Local Verification Command:**
  ```bash
  PYTHONDONTWRITEBYTECODE=1 python3 -m py_compile scripts/bootstrap_org_teams.py scripts/configure_repo_standards.py scripts/ruleset_standards.py scripts/verify_releases_after_transfer.py && PYTHONDONTWRITEBYTECODE=1 pytest -v tests/
  ```
- **Zero-Override Invariants:** Enforce LF line endings, 40-char Commit SHA pinning for all third-party GitHub Actions, SHA-256 digests (`hashlib.sha256`), and zero inline SAST or secret-scanner bypass annotations.

## 4. Autonomous Gemini CLI & MCP Tooling
- Inspect `metarang.dna.json`, `AGENTS.md`, and `code-graph/snapshots/repos/.github.symbols.json`, and call `get_repo_evidence_pack(".github")` on `audit-engine/mcp/polyrepo-stdio-server.mjs` or `dev_get_repo_topology_impact` on `ai-mcp-server` (`/mcp/dev`) before changing any contract, workflow, or policy boundary.

---

<!-- METARANG-GOV-GRAPH:START -->
## Live Governance Graph & Agent Preflight (`v2.9.0`)
- **Preflight CLI:** `PYTHONDONTWRITEBYTECODE=1 python3 ../task-hub/scripts/metarang_preflight.py --repos .github --format markdown --live-leases`
- **Edge MCP Tool:** `metarang_get_live_governance_context({ "repos": [".github"] })`
- **Living Constitution:** [`governance-constitution.json`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json) (`v2.9.0` · `AE-MOD-01`, `AE-HC-02`, `GOV-STAGE-11`, `GOV-RCA-12`, `GOV-PRIV-13`, `GOV-DATA-14`, `GOV-AUTONOMY-15`)
- **GOV-STAGE-11 Branch Rule:** Non-Dokploy repository (`dokploy_stage_enabled: false`): open DCO-signed PRs directly against `main` with `ci-actions@v2` gates.
- **Upstream Providers:** `ci-actions`, `task-hub` · **Downstream `LOCKSTEP` Consumers:** None
- **Cataloged `ALG-*` Guards (`CG-ALGO-01`):** `ALG-DAO-07` ([registry](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json))
- **Local Verification Commands:** `PYTHONDONTWRITEBYTECODE=1 pytest -v tests/`
- **Master Google Sheet (10 Live Commenter Tabs):** [Discussions_Queue](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [Repo_Registry](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [Issues_Queue](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [Dashboard_Summary](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [Repo_Readmes_Master](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [Org_Audit_Snapshots](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [Contributors_Master](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [Forensic_Bugs_Tracker](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [Historical_Tasks_Catalog](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [Core_Algorithms_Registry](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->
