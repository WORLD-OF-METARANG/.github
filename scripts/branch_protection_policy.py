#!/usr/bin/env python3
"""Canonical Main & Staging Branch Protection Policy for WORLD-OF-METARANG (SEC-GH-03 Stage 2).

Enforces 5-gate required status-check parity across `main` and Dokploy `staging` branches,
preserves `unit-tests` on `ci-actions`, requires CODEOWNERS review on `main` (`False` on `staging`),
and implements Option-A `enforce_admins` (`False` strictly on documented direct-main bot-write
repositories, `True` on all remaining active repositories). Zero hardcoded repository counts (AE-HC-02).
"""
from __future__ import annotations

from typing import Any

CANONICAL_REQUIRED_CHECKS: tuple[str, ...] = (
    "governance / Validate Conventional Title, Citizen-ID, DCO & Hub Metadata",
    "auto-ci / ci-summary-gate",
    "security-gate / security-summary-gate",
    "arbitration-gate / governance-arbitration-quorum",
    "ai-spec-gate / gemini-spec-hard-gate",
)
REQUIRED_CHECKS: list[str] = list(CANONICAL_REQUIRED_CHECKS)
STAGING_REQUIRED_CHECKS: list[str] = list(CANONICAL_REQUIRED_CHECKS)
CI_ACTIONS_EXTRA_CHECK = "unit-tests"
DIRECT_MAIN_BOT_WRITE_EXEMPT_REPOS: frozenset[str] = frozenset(
    {"task-hub", "metarang-media", "assets-3d-models", "ui-ux", "core-algorithms", "executive-specs"}
)


def is_direct_main_bot_write_exempt(repo_cfg: dict[str, Any]) -> bool:
    name = str(repo_cfg.get("name") or repo_cfg.get("new_name") or "").strip()
    return bool(repo_cfg.get("bot_direct_main_writes")) or name in DIRECT_MAIN_BOT_WRITE_EXEMPT_REPOS


def should_enforce_admins_on_main(repo_cfg: dict[str, Any], enforce_admins_enabled: bool = True) -> bool:
    return False if not enforce_admins_enabled else not is_direct_main_bot_write_exempt(repo_cfg)


def resolve_main_required_checks(repo_cfg: dict[str, Any]) -> list[str]:
    contexts = list(REQUIRED_CHECKS)
    name = str(repo_cfg.get("name") or repo_cfg.get("new_name") or "").strip().lower()
    profile = str(repo_cfg.get("ci_profile", "")).strip().lower()
    if profile == "github-actions" or name == "ci-actions":
        contexts.append(CI_ACTIONS_EXTRA_CHECK)
    return contexts


def build_main_protection_payload(
    repo_cfg: dict[str, Any], require_codeowners: bool = True, enforce_admins: bool | None = None
) -> dict[str, Any]:
    effective_admins = should_enforce_admins_on_main(repo_cfg, True) if enforce_admins is None else bool(enforce_admins)
    return {
        "required_status_checks": {"strict": True, "contexts": resolve_main_required_checks(repo_cfg)},
        "enforce_admins": effective_admins,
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


def compute_branch_drift(prot_status: int, existing_prot: Any, desired_payload: dict[str, Any], branch_label: str) -> list[str]:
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
    missing_ctx, extra_ctx = sorted(want_ctx - live_ctx), sorted(live_ctx - want_ctx)
    if missing_ctx:
        reasons.append(f"{branch_label}:missing_checks={missing_ctx}")
    if extra_ctx:
        reasons.append(f"{branch_label}:extra_checks={extra_ctx}")
    live_admins = bool((existing_prot.get("enforce_admins") or {}).get("enabled"))
    if live_admins != bool(desired_payload["enforce_admins"]):
        reasons.append(f"{branch_label}:enforce_admins={live_admins}!=expected({bool(desired_payload['enforce_admins'])})")
    pr_rev, want_rev = existing_prot.get("required_pull_request_reviews") or {}, desired_payload["required_pull_request_reviews"]
    if bool(pr_rev.get("require_code_owner_reviews")) != bool(want_rev["require_code_owner_reviews"]):
        reasons.append(f"{branch_label}:require_code_owner_reviews={bool(pr_rev.get('require_code_owner_reviews'))}!=expected({bool(want_rev['require_code_owner_reviews'])})")
    if int(pr_rev.get("required_approving_review_count") or 0) != int(want_rev["required_approving_review_count"]):
        reasons.append(f"{branch_label}:approvals={int(pr_rev.get('required_approving_review_count') or 0)}!=expected({int(want_rev['required_approving_review_count'])})")
    if bool(pr_rev.get("dismiss_stale_reviews")) != bool(want_rev["dismiss_stale_reviews"]):
        reasons.append(f"{branch_label}:dismiss_stale_reviews={bool(pr_rev.get('dismiss_stale_reviews'))}")
    for flag in ("required_linear_history", "allow_force_pushes", "allow_deletions"):
        if bool((existing_prot.get(flag) or {}).get("enabled")) != bool(desired_payload[flag]):
            reasons.append(f"{branch_label}:{flag}_drift")
    return reasons
