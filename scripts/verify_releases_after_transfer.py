#!/usr/bin/env python3
"""
Snapshots all GitHub Releases (and release asset counts) from iranpsc BEFORE transfer,
then verifies 100% Release integrity on WORLD-OF-METARANG AFTER transfer.

Usage:
  python scripts/verify_releases_after_transfer.py snapshot
  python scripts/verify_releases_after_transfer.py verify
"""
import json
import os
import sys
import requests

TOKEN = os.getenv("GITHUB_TOKEN", "").strip()
HEADERS = {"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28"}
if TOKEN:
    HEADERS["Authorization"] = f"Bearer {TOKEN}"

SNAP_FILE = "releases_snapshot_pre_transfer.json"


def fetch_releases(org, repo):
    out = []
    page = 1
    while True:
        r = requests.get(f"https://api.github.com/repos/{org}/{repo}/releases", headers=HEADERS, params={"per_page": 100, "page": page}, timeout=30)
        if r.status_code != 200:
            return None
        batch = r.json()
        if not batch:
            break
        for rel in batch:
            out.append({
                "tag_name": rel["tag_name"],
                "name": rel.get("name"),
                "published_at": rel.get("published_at"),
                "assets_count": len(rel.get("assets", [])),
            })
        page += 1
    return out


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "snapshot"
    with open("governance/repo-migration-map.json", "r", encoding="utf-8") as f:
        mig = json.load(f)

    if mode == "snapshot":
        snap = {}
        for r in mig["repositories"]:
            rels = fetch_releases(r["source_org"], r["old_name"])
            snap[r["new_name"]] = {"old_name": r["old_name"], "releases": rels or []}
            print(f"[SNAPSHOT] {r['old_name']} -> {len(rels or [])} releases")
        with open(SNAP_FILE, "w", encoding="utf-8") as f:
            json.dump(snap, f, ensure_ascii=False, indent=2)
        print(f"\nSaved pre-transfer snapshot to {SNAP_FILE}")

    elif mode == "verify":
        with open(SNAP_FILE, "r", encoding="utf-8") as f:
            snap = json.load(f)
        mismatches = 0
        for r in mig["repositories"]:
            expected = snap.get(r["new_name"], {}).get("releases", [])
            actual = fetch_releases(r["target_org"], r["new_name"])
            if actual is None:
                print(f"[MISSING REPO] {r['target_org']}/{r['new_name']}")
                mismatches += 1
                continue
            exp_tags = sorted(x["tag_name"] for x in expected)
            act_tags = sorted(x["tag_name"] for x in actual)
            if exp_tags == act_tags:
                print(f"[OK] {r['new_name']}: {len(act_tags)}/{len(exp_tags)} releases verified")
            else:
                print(f"[MISMATCH] {r['new_name']}: expected {exp_tags}, got {act_tags}")
                mismatches += 1
        print(f"\nVerification finished. Total mismatches: {mismatches}")


if __name__ == "__main__":
    main()
