#!/usr/bin/env python3
"""WORLD-OF-METARANG Dynamic Repository Standards & Branch Protection Rollout (ALG-DAO-07).

Reads active repositories dynamically from `task-hub/schema/repo-registry.json` and
control-plane governance repos from `executive-specs/constitution/governance-constitution.json`.
Zero hardcoded repository arrays or counts (AE-HC-02).
"""
from __future__ import annotations

import argparse
import json
import os
import pathlib
import subprocess
import sys
import urllib.error
import urllib.request
from typing import Any, Callable

DEFAULT_ORG = "WORLD-OF-METARANG"
REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
DEFAULT_REGISTRY_PATH = REPO_ROOT.parent / "task-hub" / "schema" / "repo-registry.json"
DEFAULT_CONSTITUTION_PATH = REPO_ROOT.parent / "executive-specs" / "constitution" / "governance-constitution.json"
RAW_REGISTRY_URL = "https://raw.githubusercontent.com/WORLD-OF-METARANG/task-hub/main/schema/repo-registry.json"
RAW_CONSTITUTION_URL = (
    "https://raw.githubusercontent.com/WORLD-OF-METARANG/executive-specs/main/constitution/governance-constitution.json"
)

TOKEN = os.getenv("GITHUB_TOKEN", "").strip()
HEADERS = {"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28"}

REQUIRED_CHECKS = [
    "governance / Validate Conventional Title, Citizen-ID, DCO & Hub Metadata",
    "auto-ci / ci-summary-gate",
    "security-gate / security-summary-gate",
    "arbitration-gate / governance-arbitration-quorum",
    "ai-spec-gate / gemini-spec-hard-gate",
]
STAGING_REQUIRED_CHECKS = [
    "governance / Validate Conventional Title, Citizen-ID, DCO & Hub Metadata",
    "auto-ci / ci-summary-gate",
    "arbitration-gate / governance-arbitration-quorum",
]
CI_ACTIONS_EXTRA_CHECK = "unit-tests"


def load_json_source(local_path: pathlib.Path, fallback_url: str) -> dict[str, Any]:
    if local_path.is_file():
        return json.loads(local_path.read_text(encoding="utf-8"))
    if not fallback_url.startswith("https://"):
        raise ValueError(f"Refusing non-HTTPS URL: {fallback_url}")
    req = urllib.request.Request(fallback_url, headers={"User-Agent": "metarang-standards-cli"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def build_main_protection_payload(
    repo_cfg: dict[str, Any],
    require_codeowners: bool = True,
    enforce_admins: bool = True,
) -> dict[str, Any]:
    contexts = list(REQUIRED_CHECKS)
    if str(repo_cfg.get("ci_profile", "")).strip().lower() == "github-actions":
        contexts.append(CI_ACTIONS_EXTRA_CHECK)
    return {
        "required_status_checks": {"strict": True, "contexts": contexts},
        "enforce_admins": bool(enforce_admins),
        "required_pull_request_reviews": {
            "dismiss_stale_reviews": True,
            "require_code_owner_reviews": bool(require_codeowners),
            "required_approving_review_count": 1,
        },
        "restrictions": None,
        "required_linear_history": True,
        "allow_force_pushes": False,
        "allow_deletions": False,
    }


def build_staging_protection_payload() -> dict[str, Any]:
    return {
        "required_status_checks": {"strict": True, "contexts": list(STAGING_REQUIRED_CHECKS)},
        "enforce_admins": False,
        "required_pull_request_reviews": {
            "dismiss_stale_reviews": True,
            "require_code_owner_reviews": False,
            "required_approving_review_count": 1,
        },
        "restrictions": None,
        "required_linear_history": True,
        "allow_force_pushes": False,
        "allow_deletions": False,
    }


def _compute_branch_drift(
    prot_status: int,
    existing_prot: Any,
    desired_payload: dict[str, Any],
    branch_label: str,
) -> list[str]:
    if prot_status != 200 or not isinstance(existing_prot, dict):
        return [f"{branch_label}:unprotected(http={prot_status})"]
    reasons: list[str] = []
    rsc = existing_prot.get("required_status_checks") or {}
    want_rsc = desired_payload["required_status_checks"]
    if bool(rsc.get("strict")) != bool(want_rsc["strict"]):
        reasons.append(f"{branch_label}:strict={bool(rsc.get('strict'))}!=expected({bool(want_rsc['strict'])})")
    live_ctx = set(rsc.get("contexts") or [])
    if not live_ctx and isinstance(rsc.get("checks"), list):
        live_ctx = {str(c.get("context")) for c in rsc["checks"] if isinstance(c, dict) and c.get("context")}
    want_ctx = set(want_rsc["contexts"])
    missing_ctx = sorted(want_ctx - live_ctx)
    extra_ctx = sorted(live_ctx - want_ctx)
    if missing_ctx:
        reasons.append(f"{branch_label}:missing_checks={missing_ctx}")
    if extra_ctx:
        reasons.append(f"{branch_label}:extra_checks={extra_ctx}")
    live_admins = bool((existing_prot.get("enforce_admins") or {}).get("enabled"))
    if live_admins != bool(desired_payload["enforce_admins"]):
        reasons.append(f"{branch_label}:enforce_admins={live_admins}!=expected({bool(desired_payload['enforce_admins'])})")
    pr_rev = existing_prot.get("required_pull_request_reviews") or {}
    want_rev = desired_payload["required_pull_request_reviews"]
    if bool(pr_rev.get("require_code_owner_reviews")) != bool(want_rev["require_code_owner_reviews"]):
        reasons.append(
            f"{branch_label}:require_code_owner_reviews={bool(pr_rev.get('require_code_owner_reviews'))}"
            f"!=expected({bool(want_rev['require_code_owner_reviews'])})"
        )
    if int(pr_rev.get("required_approving_review_count") or 0) != int(want_rev["required_approving_review_count"]):
        reasons.append(
            f"{branch_label}:approvals={int(pr_rev.get('required_approving_review_count') or 0)}"
            f"!=expected({int(want_rev['required_approving_review_count'])})"
        )
    if bool(pr_rev.get("dismiss_stale_reviews")) != bool(want_rev["dismiss_stale_reviews"]):
        reasons.append(f"{branch_label}:dismiss_stale_reviews={bool(pr_rev.get('dismiss_stale_reviews'))}")
    if bool((existing_prot.get("required_linear_history") or {}).get("enabled")) != bool(desired_payload["required_linear_history"]):
        reasons.append(f"{branch_label}:required_linear_history_drift")
    if bool((existing_prot.get("allow_force_pushes") or {}).get("enabled")) != bool(desired_payload["allow_force_pushes"]):
        reasons.append(f"{branch_label}:allow_force_pushes_drift")
    if bool((existing_prot.get("allow_deletions") or {}).get("enabled")) != bool(desired_payload["allow_deletions"]):
        reasons.append(f"{branch_label}:allow_deletions_drift")
    return reasons


def make_http_requester(token: str) -> Callable[[str, str, dict[str, Any] | None], tuple[int, Any]]:
    auth_headers = {**HEADERS, "Authorization": f"Bearer {token}", "User-Agent": "metarang-standards-cli"}

    def _req(method: str, api_path: str, payload: dict[str, Any] | None = None) -> tuple[int, Any]:
        url = f"https://api.github.com/{api_path.lstrip('/')}"
        if not url.startswith("https://api.github.com/"):
            raise ValueError(f"Unexpected GitHub API URL: {url}")
        data = json.dumps(payload).encode("utf-8") if payload is not None else None
        headers = {**auth_headers, **({"Content-Type": "application/json"} if data is not None else {})}
        req = urllib.request.Request(url, data=data, headers=headers, method=method.upper())
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                raw = resp.read().decode("utf-8")
                return resp.status, (json.loads(raw) if raw.strip() else {})
        except urllib.error.HTTPError as exc:
            raw = exc.read().decode("utf-8", errors="replace")
            try:
                return exc.code, (json.loads(raw) if raw.strip() else {})
            except json.JSONDecodeError:
                return exc.code, {"message": raw}

    return _req


def make_gh_cli_requester() -> Callable[[str, str, dict[str, Any] | None], tuple[int, Any]]:
    def _req(method: str, api_path: str, payload: dict[str, Any] | None = None) -> tuple[int, Any]:
        cmd = ["gh", "api", "-X", method.upper(), "-i", api_path.lstrip("/")]
        stdin_bytes = None
        if payload is not None:
            cmd.extend(["-H", "Content-Type: application/json", "--input", "-"])
            stdin_bytes = json.dumps(payload).encode("utf-8")
        proc = subprocess.run(cmd, input=stdin_bytes, capture_output=True, check=False)
        out = proc.stdout.decode("utf-8", errors="replace")
        head, _, body_text = out.partition("\r\n\r\n")
        if not body_text and "\n\n" in out:
            head, _, body_text = out.partition("\n\n")
        status = 200 if proc.returncode == 0 else 500
        for line in head.splitlines():
            parts = line.split()
            if line.startswith("HTTP/") and len(parts) >= 2 and parts[1].isdigit():
                status = int(parts[1])
        try:
            return status, (json.loads(body_text) if body_text.strip() else {})
        except json.JSONDecodeError:
            return status, {"message": body_text.strip() or proc.stderr.decode("utf-8", errors="replace").strip()}

    return _req


def _assert_ok(status: int, body: Any, context: str) -> None:
    if not (200 <= status < 300):
        raise RuntimeError(f"GitHub API failure during {context}: HTTP {status} -> {body}")


def _has_codeowners(requester: Callable, org: str, name: str) -> bool:
    return any(requester("GET", f"repos/{org}/{name}/contents/{rel}", None)[0] == 200 for rel in (".github/CODEOWNERS", "CODEOWNERS"))


def configure_one(
    repo_cfg: dict[str, Any],
    apply: bool = False,
    requester: Callable[[str, str, dict[str, Any] | None], tuple[int, Any]] | None = None,
    control_plane_repos: set[str] | None = None,
    org: str = DEFAULT_ORG,
    sync_teams: bool = False,
    enforce_admins: bool = True,
) -> dict[str, Any]:
    name = str(repo_cfg.get("name") or repo_cfg.get("new_name") or "").strip()
    target_org = str(repo_cfg.get("target_org") or org).strip()
    if not name:
        raise ValueError("Repository entry missing `name`")
    if requester is None:
        token = os.getenv("GITHUB_TOKEN", "").strip()
        if not token:
            raise RuntimeError("Set GITHUB_TOKEN or pass --use-gh-cli")
        requester = make_http_requester(token)

    st, meta = requester("GET", f"repos/{target_org}/{name}", None)
    _assert_ok(st, meta, f"GET repos/{target_org}/{name}")
    default_branch = str(meta.get("default_branch") or "main")

    is_gov_repo = name in (control_plane_repos or set())
    prot_st, existing_prot = requester("GET", f"repos/{target_org}/{name}/branches/{default_branch}/protection", None)
    has_co = _has_codeowners(requester, target_org, name)
    if is_gov_repo and not has_co:
        raise RuntimeError(f"Refusing to enable require_code_owner_reviews on {target_org}/{name}: CODEOWNERS missing")
    require_codeowners = bool(has_co)
    main_payload = build_main_protection_payload(
        repo_cfg, require_codeowners=require_codeowners, enforce_admins=enforce_admins
    )
    drift_reasons = _compute_branch_drift(prot_st, existing_prot, main_payload, default_branch)

    dokploy_stage = bool(repo_cfg.get("dokploy_stage_enabled"))
    stage_branch = str(repo_cfg.get("stage_branch") or "staging").strip()
    staging_payload = build_staging_protection_payload() if dokploy_stage else None
    if staging_payload is not None:
        stg_st, existing_stg_prot = requester("GET", f"repos/{target_org}/{name}/branches/{stage_branch}/protection", None)
        drift_reasons.extend(_compute_branch_drift(stg_st, existing_stg_prot, staging_payload, stage_branch))

    if apply:
        _assert_ok(*requester("PATCH", f"repos/{target_org}/{name}", {
            "allow_squash_merge": True,
            "allow_merge_commit": False,
            "allow_rebase_merge": False,
            "allow_auto_merge": True,
            "delete_branch_on_merge": True,
            "has_issues": True,
        }), f"PATCH repos/{target_org}/{name}")
        _assert_ok(*requester("PUT", f"repos/{target_org}/{name}/branches/{default_branch}/protection", main_payload), f"PUT main protection on {target_org}/{name}")
        if staging_payload is not None:
            _assert_ok(*requester("PUT", f"repos/{target_org}/{name}/branches/{stage_branch}/protection", staging_payload), f"PUT {stage_branch} protection on {target_org}/{name}")
        if sync_teams:
            for team_slug in repo_cfg.get("owning_teams", []):
                _assert_ok(*requester("PUT", f"orgs/{target_org}/teams/{team_slug}/repos/{target_org}/{name}", {"permission": "maintain"}), f"PUT team {team_slug} on {target_org}/{name}")

    return {
        "repo": name,
        "default_branch": default_branch,
        "main_checks": main_payload["required_status_checks"]["contexts"],
        "enforce_admins": main_payload["enforce_admins"],
        "require_code_owner_reviews": require_codeowners,
        "has_codeowners": has_co,
        "dokploy_stage_enabled": dokploy_stage,
        "stage_branch": stage_branch if dokploy_stage else None,
        "drifted": bool(drift_reasons),
        "drift_reasons": drift_reasons,
        "applied": bool(apply),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Standardize WORLD-OF-METARANG repository protections")
    parser.add_argument("--apply", action="store_true", help="Apply live branch protection changes (default is dry-run)")
    parser.add_argument("--dry-run", action="store_true", help="Preview without mutating GitHub (safe default)")
    parser.add_argument("--no-enforce-admins", action="store_true", help="Disable enforce_admins override on main")
    parser.add_argument("--use-gh-cli", action="store_true", help="Use authenticated `gh api` transport")
    parser.add_argument("--sync-teams", action="store_true", help="Also sync owning_teams maintain RBAC")
    parser.add_argument("--sync-rulesets", action="store_true", help="Idempotently inspect/upsert GitHub Repository Rulesets")
    parser.add_argument("--governance-app-id", type=int, default=0, help="Optional Governance App Integration ID for ruleset bypass_actors")
    parser.add_argument("--repo", default="", help="Optional single repository slug filter")
    parser.add_argument("--registry", default=str(DEFAULT_REGISTRY_PATH), help="Path to repo-registry.json")
    parser.add_argument("--constitution", default=str(DEFAULT_CONSTITUTION_PATH), help="Path to governance-constitution.json")
    args = parser.parse_args(argv)

    if args.apply and args.dry_run:
        print("[ERROR] Cannot combine --apply and --dry-run; omit --apply for safe dry-run.", file=sys.stderr)
        return 2

    apply_changes = bool(args.apply)
    enforce_admins = not bool(args.no_enforce_admins)
    registry = load_json_source(pathlib.Path(args.registry), RAW_REGISTRY_URL)
    constitution = load_json_source(pathlib.Path(args.constitution), RAW_CONSTITUTION_URL)
    control_plane = set(constitution.get("control_plane_repos", []))

    if args.use_gh_cli:
        requester = make_gh_cli_requester()
    else:
        token = os.getenv("GITHUB_TOKEN", "").strip()
        if not token:
            print("[ERROR] Set GITHUB_TOKEN or pass --use-gh-cli.", file=sys.stderr)
            return 1
        requester = make_http_requester(token)

    repos = list(registry.get("repositories", []))
    if args.repo:
        repos = [r for r in repos if str(r.get("name")) == args.repo]
        if not repos:
            print(f"[ERROR] Repository `{args.repo}` not found in registry.", file=sys.stderr)
            return 1

    results = [
        configure_one(
            r,
            apply=apply_changes,
            requester=requester,
            control_plane_repos=control_plane,
            sync_teams=bool(args.sync_teams),
            enforce_admins=enforce_admins,
        )
        for r in repos
    ]
    if args.sync_rulesets:
        sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
        from ruleset_standards import sync_repo_ruleset  # noqa: PLC0415

        app_id = args.governance_app_id or int(os.getenv("GOVERNANCE_APP_ID", "0") or "0") or None
        for res in results:
            res["ruleset"] = sync_repo_ruleset(
                requester=requester,
                org=DEFAULT_ORG,
                repo=res["repo"],
                default_branch=res["default_branch"],
                required_checks=res["main_checks"],
                require_codeowners=res["require_code_owner_reviews"],
                governance_app_id=app_id,
                apply=apply_changes,
            )
    drifted_count = sum(1 for res in results if res.get("drifted"))
    print(
        json.dumps(
            {
                "mode": "APPLY" if apply_changes else "DRY-RUN",
                "count": len(results),
                "drifted_count": drifted_count,
                "compliant_count": len(results) - drifted_count,
                "results": results,
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
