import contextlib
import importlib.util
import io
import json
import pathlib
import re
import subprocess
import tempfile
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent


def _load_standards():
    spec = importlib.util.spec_from_file_location(
        "configure_repo_standards", REPO_ROOT / "scripts" / "configure_repo_standards.py"
    )
    mod = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(mod)
    return mod


class TestRepoStandardsAndProfile(unittest.TestCase):
    def test_required_checks_enforce_admins_and_zero_hardcode(self):
        mod = _load_standards()
        self.assertIn("security-gate / security-summary-gate", mod.REQUIRED_CHECKS)
        self.assertIn("arbitration-gate / governance-arbitration-quorum", mod.REQUIRED_CHECKS)
        payload = mod.build_main_protection_payload({"name": ".github"})
        self.assertTrue(payload["enforce_admins"])
        self.assertTrue(payload["required_pull_request_reviews"]["require_code_owner_reviews"])
        src = (REPO_ROOT / "scripts" / "configure_repo_standards.py").read_text(encoding="utf-8")
        self.assertIsNone(re.search(r"\b(?:39|40|41)\s+repositor(?:y|ies)\b", src, re.IGNORECASE))

    def test_alg_dao_07_safe_dry_run_default_and_drift_detection(self):
        mod = _load_standards()
        calls = []

        def fake_get_only(method, api_path, payload):
            calls.append((method, api_path, payload))
            if api_path == "repos/WORLD-OF-METARANG/security-http3-api":
                return 200, {"default_branch": "main"}
            if api_path.endswith("/branches/main/protection"):
                return 200, {
                    "required_status_checks": {"strict": True, "contexts": list(mod.REQUIRED_CHECKS)},
                    "enforce_admins": {"enabled": False},
                    "required_pull_request_reviews": {
                        "dismiss_stale_reviews": True,
                        "require_code_owner_reviews": False,
                        "required_approving_review_count": 1,
                    },
                    "required_linear_history": {"enabled": True},
                    "allow_force_pushes": {"enabled": False},
                    "allow_deletions": {"enabled": False},
                }
            if api_path.endswith("CODEOWNERS"):
                return 200, {"name": "CODEOWNERS"}
            return 404, {}

        res = mod.configure_one({"name": "security-http3-api"}, requester=fake_get_only)
        self.assertFalse(res["applied"])
        self.assertTrue(res["enforce_admins"])
        self.assertTrue(res["require_code_owner_reviews"])
        self.assertTrue(res["drifted"])
        self.assertTrue(any("enforce_admins=False" in r for r in res["drift_reasons"]))
        self.assertTrue(any("require_code_owner_reviews=False" in r for r in res["drift_reasons"]))
        self.assertTrue(all(m == "GET" for m, _, _ in calls))

        with tempfile.TemporaryDirectory() as tmp:
            reg_p = pathlib.Path(tmp) / "reg.json"
            con_p = pathlib.Path(tmp) / "con.json"
            reg_p.write_text(json.dumps({"repositories": [{"name": "security-http3-api"}]}), encoding="utf-8")
            con_p.write_text(json.dumps({"control_plane_repos": [".github"]}), encoding="utf-8")
            self.assertEqual(mod.main(["--apply", "--dry-run", "--registry", str(reg_p), "--constitution", str(con_p)]), 2)
            orig_make = mod.make_gh_cli_requester
            mod.make_gh_cli_requester = lambda: fake_get_only
            try:
                buf = io.StringIO()
                with contextlib.redirect_stdout(buf):
                    rc = mod.main(["--use-gh-cli", "--registry", str(reg_p), "--constitution", str(con_p)])
                self.assertEqual(rc, 0)
                report = json.loads(buf.getvalue())
                self.assertEqual(report["mode"], "DRY-RUN")
                self.assertEqual(report["drifted_count"], 1)
            finally:
                mod.make_gh_cli_requester = orig_make

    def test_sec_gh_04_profile_security_md_and_pinned_requirements(self):
        profile = (REPO_ROOT / "profile" / "README.md").read_text(encoding="utf-8")
        self.assertIn("<!-- METARANG-DOC-REV:", profile)
        self.assertIn('itemtype="https://schema.org/SoftwareSourceCode"', profile)
        self.assertNotIn("35 Repositories", profile)
        self.assertNotIn("40 Org Repositories", profile)
        sec_md = (REPO_ROOT / "SECURITY.md").read_text(encoding="utf-8")
        self.assertNotIn("WORLD-OF-METARANG/security-gate", sec_md)
        self.assertIn("WORLD-OF-METARANG/ci-actions@v2", sec_md)
        reqs = [ln.strip() for ln in (REPO_ROOT / "requirements.txt").read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")]
        self.assertTrue(any(ln.startswith("requests==") for ln in reqs))
        self.assertTrue(any(ln.startswith("pytest==") for ln in reqs))

    def test_control_plane_dna_agents_gitignore_and_zero_tracked_pyc(self):
        tracked_pyc = subprocess.check_output(["git", "ls-files", "*.pyc"], cwd=REPO_ROOT, text=True).strip()
        self.assertEqual(tracked_pyc, "")
        dna = json.loads((REPO_ROOT / "metarang.dna.json").read_text(encoding="utf-8"))
        self.assertEqual(dna["dna_schema_version"], "2.1.0")
        self.assertEqual(dna["repo_slug"], ".github")
        self.assertEqual(dna["science_branch"], "governance-org-profile")
        self.assertEqual(dna["criticality_tier"], "Tier-0-Constitutional")
        self.assertTrue(dna["atomic_lock_peers"])
        self.assertTrue(dna["mandatory_verification_commands"])
        agents = (REPO_ROOT / "AGENTS.md").read_text(encoding="utf-8")
        for token in ("## 0. Autonomous Preflight Bootloader", "metarang_preflight.py --repos .github", "metarang_get_live_governance_context", "governance-constitution.json", "v2.9.0"):
            self.assertIn(token, agents)
        gi = (REPO_ROOT / ".gitignore").read_text(encoding="utf-8")
        for pat in ("__pycache__/", "*.py[cod]", ".pytest_cache/", ".venv/", "node_modules/", ".env*", ".DS_Store"):
            self.assertIn(pat, gi)


if __name__ == "__main__":
    unittest.main()
