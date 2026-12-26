import importlib.util
import pathlib
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent


def _load_module(rel_path: str, mod_name: str):
    spec = importlib.util.spec_from_file_location(mod_name, REPO_ROOT / rel_path)
    mod = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(mod)
    return mod


class TestStagingAndEnforceAdminsPolicy(unittest.TestCase):
    def test_ae_mod_01_loc_and_lf_hygiene(self):
        for rel, cap in (
            ("scripts/branch_protection_policy.py", 125),
            ("docs/tasks/MR-FIX-GITHUB-SEC-GH-03/README.md", 75),
            ("tests/test_repo_standards_and_profile.py", 135),
            ("tests/test_staging_and_enforce_admins_policy.py", 125),
        ):
            raw = (REPO_ROOT / rel).read_bytes()
            self.assertNotIn(b"\r\n", raw, f"CRLF detected in {rel}")
            self.assertLessEqual(len(raw.decode("utf-8").splitlines()), cap, f"{rel} exceeds {cap} LOC")

    def test_five_gate_staging_payload_and_drift_detection(self):
        pol = _load_module("scripts/branch_protection_policy.py", "branch_protection_policy")
        self.assertEqual(len(pol.STAGING_REQUIRED_CHECKS), 5)
        self.assertEqual(pol.STAGING_REQUIRED_CHECKS, pol.REQUIRED_CHECKS)
        stg = pol.build_staging_protection_payload()
        self.assertTrue(stg["required_status_checks"]["strict"])
        self.assertFalse(stg["enforce_admins"])
        self.assertFalse(stg["required_pull_request_reviews"]["require_code_owner_reviews"])
        self.assertEqual(stg["required_pull_request_reviews"]["required_approving_review_count"], 1)
        self.assertTrue(stg["required_pull_request_reviews"]["dismiss_stale_reviews"])
        self.assertTrue(stg["required_linear_history"])
        self.assertFalse(stg["allow_force_pushes"])
        self.assertFalse(stg["allow_deletions"])

        legacy_live_stg = {
            "required_status_checks": {"strict": True, "contexts": [pol.REQUIRED_CHECKS[0], pol.REQUIRED_CHECKS[1], pol.REQUIRED_CHECKS[3]]},
            "enforce_admins": {"enabled": True},
            "required_pull_request_reviews": {"dismiss_stale_reviews": True, "require_code_owner_reviews": False, "required_approving_review_count": 0},
            "required_linear_history": {"enabled": False},
            "allow_force_pushes": {"enabled": False},
            "allow_deletions": {"enabled": False},
        }
        drift = pol.compute_branch_drift(200, legacy_live_stg, stg, "staging")
        self.assertTrue(any("staging:missing_checks=" in d and "security-summary-gate" in d and "gemini-spec-hard-gate" in d for d in drift))
        self.assertTrue(any("staging:enforce_admins=True!=expected(False)" in d for d in drift))
        self.assertTrue(any("staging:approvals=0!=expected(1)" in d for d in drift))
        self.assertIn("staging:required_linear_history_drift", drift)

    def test_option_a_six_exempt_repos_ci_actions_six_checks_and_dry_run_get_only(self):
        std = _load_module("scripts/configure_repo_standards.py", "configure_repo_standards")
        expected_exempt = {"task-hub", "metarang-media", "assets-3d-models", "ui-ux", "core-algorithms", "executive-specs"}
        self.assertEqual(set(std.DIRECT_MAIN_BOT_WRITE_EXEMPT_REPOS), expected_exempt)
        for slug in expected_exempt:
            p = std.build_main_protection_payload({"name": slug})
            self.assertFalse(p["enforce_admins"], slug)
            self.assertTrue(p["required_pull_request_reviews"]["require_code_owner_reviews"], slug)
        self.assertFalse(std.build_main_protection_payload({"name": "custom-repo", "bot_direct_main_writes": True})["enforce_admins"])

        for slug in ("web-nextjs", "sso-core", "security-http3-api", "multiverse-foundation", ".github"):
            p = std.build_main_protection_payload({"name": slug})
            self.assertTrue(p["enforce_admins"], slug)
            self.assertTrue(p["required_pull_request_reviews"]["require_code_owner_reviews"], slug)
            self.assertEqual(len(p["required_status_checks"]["contexts"]), 5)

        ci_p = std.build_main_protection_payload({"name": "ci-actions", "ci_profile": "github-actions"})
        self.assertEqual(len(ci_p["required_status_checks"]["contexts"]), 6)
        self.assertIn("unit-tests", ci_p["required_status_checks"]["contexts"])

        calls = []

        def mock_req(method, path, payload):
            calls.append((method, path, payload))
            if path.endswith("/web-nextjs") or path.endswith("/task-hub"):
                return 200, {"default_branch": "main"}
            if path.endswith("/branches/main/protection"):
                return 200, {
                    "required_status_checks": {"strict": True, "contexts": list(std.REQUIRED_CHECKS)},
                    "enforce_admins": {"enabled": False},
                    "required_pull_request_reviews": {"dismiss_stale_reviews": True, "require_code_owner_reviews": True, "required_approving_review_count": 1},
                    "required_linear_history": {"enabled": True},
                    "allow_force_pushes": {"enabled": False},
                    "allow_deletions": {"enabled": False},
                }
            if path.endswith("/branches/staging/protection"):
                return 200, {
                    "required_status_checks": {"strict": True, "contexts": [std.REQUIRED_CHECKS[0], std.REQUIRED_CHECKS[1], std.REQUIRED_CHECKS[3]]},
                    "enforce_admins": {"enabled": False},
                    "required_pull_request_reviews": {"dismiss_stale_reviews": True, "require_code_owner_reviews": False, "required_approving_review_count": 1},
                    "required_linear_history": {"enabled": True},
                    "allow_force_pushes": {"enabled": False},
                    "allow_deletions": {"enabled": False},
                }
            return (200, {"name": "CODEOWNERS"}) if path.endswith("CODEOWNERS") else (404, {})

        hub_res = std.configure_one({"name": "task-hub"}, apply=False, requester=mock_req)
        self.assertFalse(hub_res["drifted"])
        self.assertFalse(hub_res["enforce_admins"])
        web_res = std.configure_one({"name": "web-nextjs", "dokploy_stage_enabled": True}, apply=False, requester=mock_req)
        self.assertTrue(web_res["drifted"])
        self.assertTrue(any("main:enforce_admins=False!=expected(True)" in r for r in web_res["drift_reasons"]))
        self.assertTrue(any("staging:missing_checks=" in r for r in web_res["drift_reasons"]))
        self.assertTrue(all(m == "GET" for m, _, _ in calls))
