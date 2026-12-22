#!/usr/bin/env python3
"""WORLD-OF-METARANG Idempotent Repository Ruleset & Break-Glass Audit Standards (GAP-GOV-021).

Configures GitHub Repository Rulesets safely on GitHub Free public repositories without
blocking `world-of-metarang-governance-app[bot]` automated merges or standard PR flows.
Zero hardcoded repository arrays or counts (AE-HC-02).
"""
from __future__ import annotations

from typing import Any, Callable

RULESET_NAME = "MetaRang Main Governance Ruleset"
# GitHub built-in RepositoryRole actor_id 5 = Repository Admin (break-glass audit bypass)
REPO_ADMIN_ACTOR_ID = 5


def build_main_ruleset_payload(
    default_branch: str,
    required_checks: list[str],
    require_codeowners: bool = False,
    governance_app_id: int | None = None,
) -> dict[str, Any]:
    """Build an idempotent GitHub Repository Ruleset payload compatible with GitHub Free public repos."""
    bypass_actors: list[dict[str, Any]] = [
        {"actor_id": REPO_ADMIN_ACTOR_ID, "actor_type": "RepositoryRole", "bypass_mode": "always"},
    ]
    if governance_app_id and int(governance_app_id) > 0:
        bypass_actors.append(
            {"actor_id": int(governance_app_id), "actor_type": "Integration", "bypass_mode": "always"}
        )

    rules: list[dict[str, Any]] = [
        {"type": "deletion"},
        {"type": "non_fast_forward"},
        {"type": "required_linear_history"},
        {
            "type": "pull_request",
            "parameters": {
                "dismiss_stale_reviews_on_push": True,
                "require_code_owner_review": bool(require_codeowners),
                "require_last_push_approval": False,
                "required_approving_review_count": 1,
                "required_review_thread_resolution": False,
            },
        },
        {
            "type": "required_status_checks",
            "parameters": {
                "strict_required_status_checks_policy": True,
                "do_not_enforce_on_create": False,
                "required_status_checks": [{"context": ctx} for ctx in required_checks],
            },
        },
    ]

    return {
        "name": RULESET_NAME,
        "target": "branch",
        "enforcement": "active",
        "bypass_actors": bypass_actors,
        "conditions": {
            "ref_name": {
                "include": [f"refs/heads/{default_branch}"],
                "exclude": [],
            }
        },
        "rules": rules,
    }


def sync_repo_ruleset(
    requester: Callable[[str, str, dict[str, Any] | None], tuple[int, Any]],
    org: str,
    repo: str,
    default_branch: str,
    required_checks: list[str],
    require_codeowners: bool = False,
    governance_app_id: int | None = None,
    apply: bool = False,
) -> dict[str, Any]:
    """Idempotently inspect or upsert the canonical Main Governance Ruleset on a repository."""
    payload = build_main_ruleset_payload(
        default_branch=default_branch,
        required_checks=required_checks,
        require_codeowners=require_codeowners,
        governance_app_id=governance_app_id,
    )
    st, existing_list = requester("GET", f"repos/{org}/{repo}/rulesets", None)
    if st in (403, 404):
        return {
            "repo": repo,
            "ruleset_name": RULESET_NAME,
            "status": "PLAN_OR_ACCESS_RESTRICTED",
            "http_status": st,
            "applied": False,
            "audit_note": "Repository Rulesets endpoint unavailable; branch protection + Governance-App break-glass audit remains active.",
        }
    if not (200 <= st < 300):
        raise RuntimeError(f"GitHub API failure listing rulesets on {org}/{repo}: HTTP {st} -> {existing_list}")

    items = existing_list if isinstance(existing_list, list) else []
    existing = next((r for r in items if isinstance(r, dict) and r.get("name") == RULESET_NAME), None)

    if not apply:
        return {
            "repo": repo,
            "ruleset_name": RULESET_NAME,
            "existing_id": existing.get("id") if existing else None,
            "action": "update" if existing else "create",
            "applied": False,
        }

    if existing and existing.get("id"):
        rs_id = existing["id"]
        ust, body = requester("PUT", f"repos/{org}/{repo}/rulesets/{rs_id}", payload)
        if not (200 <= ust < 300):
            raise RuntimeError(f"GitHub API failure updating ruleset {rs_id} on {org}/{repo}: HTTP {ust} -> {body}")
        return {"repo": repo, "ruleset_name": RULESET_NAME, "ruleset_id": rs_id, "action": "updated", "applied": True}

    cst, body = requester("POST", f"repos/{org}/{repo}/rulesets", payload)
    if not (200 <= cst < 300):
        raise RuntimeError(f"GitHub API failure creating ruleset on {org}/{repo}: HTTP {cst} -> {body}")
    return {
        "repo": repo,
        "ruleset_name": RULESET_NAME,
        "ruleset_id": body.get("id") if isinstance(body, dict) else None,
        "action": "created",
        "applied": True,
    }
