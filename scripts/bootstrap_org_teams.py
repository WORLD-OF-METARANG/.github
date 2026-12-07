#!/usr/bin/env python3
"""
Creates the complete nested Parent -> Child team hierarchy on WORLD-OF-METARANG
from governance/org-teams.json (idempotent — safe to re-run anytime).

Usage:
  $env:GITHUB_TOKEN = "ghp_ADMIN_ORG_TOKEN"
  python scripts/bootstrap_org_teams.py
"""
import json
import os
import sys
import requests

ORG = "WORLD-OF-METARANG"
TOKEN = os.getenv("GITHUB_TOKEN", "").strip()
if not TOKEN:
    print("[ERROR] Set GITHUB_TOKEN with admin:org scope before running.")
    sys.exit(1)

HEADERS = {
    "Accept": "application/vnd.github+json",
    "Authorization": f"Bearer {TOKEN}",
    "X-GitHub-Api-Version": "2022-11-28",
}


def ensure_team(name, description, privacy="closed", parent_team_id=None):
    # Fetch existing teams to match by name/slug
    existing = {}
    page = 1
    while True:
        r = requests.get(f"https://api.github.com/orgs/{ORG}/teams", headers=HEADERS, params={"per_page": 100, "page": page}, timeout=30)
        r.raise_for_status()
        batch = r.json()
        if not batch:
            break
        for t in batch:
            existing[t["name"].lower()] = t
            existing[t["slug"].lower()] = t
        page += 1

    match = existing.get(name.lower())
    payload = {"name": name, "description": description, "privacy": privacy}
    if parent_team_id:
        payload["parent_team_id"] = parent_team_id

    if match:
        slug = match["slug"]
        r = requests.patch(f"https://api.github.com/orgs/{ORG}/teams/{slug}", headers=HEADERS, json=payload, timeout=30)
        r.raise_for_status()
        print(f"  [UPDATED] {name} (slug: {r.json()['slug']})")
        return r.json()
    else:
        r = requests.post(f"https://api.github.com/orgs/{ORG}/teams", headers=HEADERS, json=payload, timeout=30)
        r.raise_for_status()
        print(f"  [CREATED] {name} (slug: {r.json()['slug']})")
        return r.json()


def main():
    with open("governance/org-teams.json", "r", encoding="utf-8") as f:
        cfg = json.load(f)

    for parent in cfg["teams"]:
        print(f"\n=== Parent Division: {parent['name']} ===")
        p_obj = ensure_team(parent["name"], parent["description"], parent.get("privacy", "closed"))
        for child in parent.get("children", []):
            ensure_team(child["name"], child["description"], "closed", parent_team_id=p_obj["id"])

    print("\n[DONE] All parent & nested child teams synced on WORLD-OF-METARANG.")


if __name__ == "__main__":
    main()
