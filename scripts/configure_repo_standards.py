#!/usr/bin/env python3
"""
Standardizes every transferred repository in WORLD-OF-METARANG (GitHub Free Public Org):
  1. Creates immutable archival tag `archive/pre-migration-v0` (without touching existing Releases)
  2. Renames `dev` branch to `staging` on Dokploy-connected repositories
  3. Enforces Squash & Merge, Allow Auto-Merge, Delete Branch on Merge
  4. Configures Branch Protection on `main` (1 required approving review + unified Hard Gate checks)
  5. Assigns owning nested teams with appropriate RBAC permissions

Usage:
  $env:GITHUB_TOKEN = "ghp_ADMIN_TOKEN"
  python scripts/configure_repo_standards.py --dry-run
  python scripts/configure_repo_standards.py --apply
"""
import argparse
import json
import os
import sys
import requests

TOKEN = os.getenv("GITHUB_TOKEN", "").strip()
if not TOKEN:
    print("[ERROR] Set GITHUB_TOKEN with repo + admin:org permissions.")
    sys.exit(1)

HEADERS = {
    "Accept": "application/vnd.github+json",
    "Authorization": f"Bearer {TOKEN}",
    "X-GitHub-Api-Version": "2022-11-28",
}

REQUIRED_CHECKS = [
    "governance / Validate Conventional Title, Citizen-ID, DCO & Hub Metadata",
    "auto-ci / ci-summary-gate",
    "ai-spec-gate / gemini-spec-hard-gate",
]


def configure_one(repo_cfg, apply=False):
    org = repo_cfg["target_org"]
    name = repo_cfg["new_name"]
    base = f"https://api.github.com/repos/{org}/{name}"

    r = requests.get(base, headers=HEADERS, timeout=30)
    if r.status_code != 200:
        print(f"[SKIP] {org}/{name} not found yet (HTTP {r.status_code})")
        return

    meta = r.json()
    default_branch = meta.get("default_branch", "main")
    print(f"\n=== {org}/{name} (default: {default_branch}) ===")

    # 1. Archival tag on current HEAD of default branch (never alters Releases)
    ref_r = requests.get(f"{base}/git/ref/heads/{default_branch}", headers=HEADERS, timeout=30)
    if ref_r.status_code == 200:
        sha = ref_r.json()["object"]["sha"]
        print(f"  1) Archive tag {repo_cfg['archive_tag']} -> {sha[:10]}")
        if apply:
            requests.post(
                f"{base}/git/refs",
                headers=HEADERS,
                json={"ref": f"refs/tags/{repo_cfg['archive_tag']}", "sha": sha},
                timeout=30,
            )

    # 2. Rename `dev` -> `staging` if applicable
    if repo_cfg.get("rename_dev_to_staging"):
        dev_r = requests.get(f"{base}/branches/dev", headers=HEADERS, timeout=30)
        stg_r = requests.get(f"{base}/branches/staging", headers=HEADERS, timeout=30)
        if dev_r.status_code == 200 and stg_r.status_code == 404:
            print("  2) Renaming branch `dev` -> `staging`")
            if apply:
                requests.post(f"{base}/branches/dev/rename", headers=HEADERS, json={"new_name": "staging"}, timeout=30)
        elif stg_r.status_code == 200:
            print("  2) Branch `staging` already exists")
        else:
            print("  2) No `dev` branch present; skipping rename")

    # 3. Repository merge settings (Squash + Auto-Merge + Delete branch on merge)
    print("  3) Enabling Squash Merge, Auto-Merge & Auto-Delete Head Branches")
    if apply:
        requests.patch(
            base,
            headers=HEADERS,
            json={
                "allow_squash_merge": True,
                "allow_merge_commit": False,
                "allow_rebase_merge": False,
                "allow_auto_merge": True,
                "delete_branch_on_merge": True,
                "has_issues": True,
            },
            timeout=30,
        )

    # 4. Branch Protection on `main` (1 Required Approving Review + Hard Gates)
    print("  4) Locking branch protection on `main` (1 approval + required Hard Gate checks)")
    if apply:
        requests.put(
            f"{base}/branches/{default_branch}/protection",
            headers=HEADERS,
            json={
                "required_status_checks": {"strict": True, "contexts": REQUIRED_CHECKS},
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
            },
            timeout=30,
        )

    # 5. Assign owning teams
    for team_slug in repo_cfg.get("owning_teams", []):
        print(f"  5) Assigning team `{team_slug}` (maintain)")
        if apply:
            requests.put(
                f"https://api.github.com/orgs/{org}/teams/{team_slug}/repos/{org}/{name}",
                headers=HEADERS,
                json={"permission": "maintain"},
                timeout=30,
            )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--apply", action="store_true", help="Apply changes (omit for dry-run)")
    parser.add_argument("--dry-run", action="store_true", help="Preview actions without mutating GitHub")
    args = parser.parse_args()

    with open("governance/repo-migration-map.json", "r", encoding="utf-8") as f:
        mig = json.load(f)

    mode = "APPLY" if args.apply else "DRY-RUN"
    print(f"Running WORLD-OF-METARANG Repository Standardizer in {mode} mode...")
    for repo_cfg in mig["repositories"]:
        configure_one(repo_cfg, apply=args.apply)


if __name__ == "__main__":
    main()
