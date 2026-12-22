import ast
import importlib.util
import pathlib
import py_compile
import re
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
WORKFLOW_PATHS = [
    REPO_ROOT / "templates" / "metarang-core.yml",
    REPO_ROOT / ".github" / "workflows" / "metarang-core.yml",
]
SCRIPT_PATHS = [
    REPO_ROOT / "scripts" / "bootstrap_org_teams.py",
    REPO_ROOT / "scripts" / "configure_repo_standards.py",
    REPO_ROOT / "scripts" / "verify_releases_after_transfer.py",
]


def _load_configure_module():
    spec = importlib.util.spec_from_file_location(
        "configure_repo_standards", REPO_ROOT / "scripts" / "configure_repo_standards.py"
    )
    mod = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(mod)
    return mod


class TestOrgGithubWorkflowsAndScripts(unittest.TestCase):
    def test_workflows_exist_and_align_with_ci_actions_v2(self):
        for path in WORKFLOW_PATHS:
            self.assertTrue(path.is_file(), f"Missing workflow file: {path}")
            raw = path.read_bytes()
            self.assertNotIn(b"\r\n", raw, f"CRLF line ending detected in {path}")
            text = raw.decode("utf-8")

            # SEC-GH-01: zero deprecated @main paths or single-brace secret syntax
            self.assertNotIn("WORLD-OF-METARANG/.github/.github/workflows/", text)
            self.assertNotIn("@main", text)
            self.assertIsNone(
                re.search(r"(?<!\{)\$\{\s*secrets\.", text),
                f"Malformed single-brace secret expression in {path}",
            )
            self.assertNotIn("secrets: inherit", text)
            self.assertIn("concurrency:", text)
            self.assertIn("v2.5.0", text)

            # Mandatory ci-actions@v2 callers + sequential AI queueing
            for reusable in (
                "reusable-pr-governance.yml@v2",
                "reusable-auto-ci.yml@v2",
                "reusable-domain-pr-gates.yml@v2",
                "reusable-security-gate.yml@v2",
                "reusable-arbitration-gate.yml@v2",
                "reusable-ai-spec-gate.yml@v2",
                "reusable-semantic-release.yml@v2",
                "reusable-issue-guard.yml@v2",
            ):
                self.assertIn(
                    f"WORLD-OF-METARANG/ci-actions/.github/workflows/{reusable}",
                    text,
                    f"Missing {reusable} in {path}",
                )

            self.assertIn("needs: [governance, security-gate]", text)
            self.assertEqual(text.count("${{ secrets.GEMINI_API_KEY }}"), 2)

        # Template and active caller must stay byte-for-byte synchronized
        self.assertEqual(
            WORKFLOW_PATHS[0].read_bytes(),
            WORKFLOW_PATHS[1].read_bytes(),
            "templates/metarang-core.yml must match .github/workflows/metarang-core.yml v2.5.0",
        )

    def test_org_admin_python_scripts_compile_and_export_expected_symbols(self):
        expected_funcs = {
            "bootstrap_org_teams.py": {"ensure_team", "main"},
            "configure_repo_standards.py": {"configure_one", "main"},
            "verify_releases_after_transfer.py": {"fetch_releases", "main"},
        }
        for script in SCRIPT_PATHS:
            self.assertTrue(script.is_file(), f"Missing script: {script}")
            raw = script.read_bytes()
            self.assertNotIn(b"\r\n", raw, f"CRLF line ending detected in {script}")
            text = raw.decode("utf-8")
            self.assertNotIn("nosec", text)
            self.assertNotIn("nosemgrep", text)
            py_compile.compile(str(script), doraise=True)
            tree = ast.parse(text, filename=str(script))
            defined_funcs = {
                node.name for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)
            }
            for fn in expected_funcs[script.name]:
                self.assertIn(fn, defined_funcs, f"Expected function {fn} in {script.name}")

    def test_configure_repo_standards_enforces_five_gates_staging_and_codeowners_guard(self):
        mod = _load_configure_module()
        self.assertEqual(len(mod.REQUIRED_CHECKS), 5)
        self.assertIn("security-gate / security-summary-gate", mod.REQUIRED_CHECKS)
        self.assertIn("arbitration-gate / governance-arbitration-quorum", mod.REQUIRED_CHECKS)
        self.assertEqual(
            mod.STAGING_REQUIRED_CHECKS,
            [
                "governance / Validate Conventional Title, Citizen-ID, DCO & Hub Metadata",
                "auto-ci / ci-summary-gate",
                "arbitration-gate / governance-arbitration-quorum",
            ],
        )

        # Verify ci-actions profile adds unit-tests
        ci_payload = mod.build_main_protection_payload(
            {"name": "ci-actions", "ci_profile": "github-actions"}, require_codeowners=True
        )
        self.assertIn("unit-tests", ci_payload["required_status_checks"]["contexts"])
        self.assertTrue(ci_payload["required_pull_request_reviews"]["require_code_owner_reviews"])
        self.assertFalse(ci_payload["allow_force_pushes"])
        self.assertFalse(ci_payload["allow_deletions"])

        # Verify Dokploy repo gets both main and staging protection applied
        calls = []

        def fake_req(method, api_path, payload):
            calls.append((method, api_path, payload))
            if method == "GET" and api_path == "repos/WORLD-OF-METARANG/sso-core":
                return 200, {"default_branch": "main"}
            if method == "GET" and api_path.endswith("/protection"):
                return 404, {"message": "Branch not protected"}
            if method == "GET" and api_path.endswith("CODEOWNERS"):
                return 200, {"name": "CODEOWNERS"}
            return 200, {"ok": True}

        res = mod.configure_one(
            {"name": "sso-core", "dokploy_stage_enabled": True, "stage_branch": "staging"},
            apply=True,
            requester=fake_req,
            control_plane_repos={"task-hub"},
        )
        self.assertTrue(res["applied"])
        self.assertTrue(res["dokploy_stage_enabled"])
        put_paths = [p for m, p, _ in calls if m == "PUT"]
        self.assertIn("repos/WORLD-OF-METARANG/sso-core/branches/main/protection", put_paths)
        self.assertIn("repos/WORLD-OF-METARANG/sso-core/branches/staging/protection", put_paths)

        # Governance repo missing CODEOWNERS MUST raise instead of deadlocking
        def fake_missing_co(method, api_path, payload):
            if method == "GET" and api_path == "repos/WORLD-OF-METARANG/audit-engine":
                return 200, {"default_branch": "main"}
            return 404, {"message": "Not Found"}

        with self.assertRaises(RuntimeError):
            mod.configure_one(
                {"name": "audit-engine"},
                apply=True,
                requester=fake_missing_co,
                control_plane_repos={"audit-engine"},
            )

        # Mutating API failure MUST raise (no silent swallow)
        def fake_put_500(method, api_path, payload):
            if method == "GET" and api_path == "repos/WORLD-OF-METARANG/task-hub":
                return 200, {"default_branch": "main"}
            if method == "GET" and api_path.endswith("CODEOWNERS"):
                return 200, {"name": "CODEOWNERS"}
            if method == "GET":
                return 404, {}
            if method == "PUT":
                return 422, {"message": "Validation Failed"}
            return 200, {}

        with self.assertRaises(RuntimeError):
            mod.configure_one(
                {"name": "task-hub"},
                apply=True,
                requester=fake_put_500,
                control_plane_repos={"task-hub"},
            )

    def test_ruleset_standards_idempotent_create_update_and_fail_closed(self):
        spec = importlib.util.spec_from_file_location(
            "ruleset_standards", REPO_ROOT / "scripts" / "ruleset_standards.py"
        )
        rmod = importlib.util.module_from_spec(spec)
        assert spec and spec.loader
        spec.loader.exec_module(rmod)

        payload = rmod.build_main_ruleset_payload(
            default_branch="main",
            required_checks=["governance", "auto-ci / ci-summary-gate"],
            require_codeowners=True,
            governance_app_id=123456,
        )
        self.assertEqual(payload["enforcement"], "active")
        self.assertEqual(payload["conditions"]["ref_name"]["include"], ["refs/heads/main"])
        actor_types = {a["actor_type"] for a in payload["bypass_actors"]}
        self.assertIn("RepositoryRole", actor_types)
        self.assertIn("Integration", actor_types)

        # Idempotent create when absent
        calls = []

        def fake_create(method, api_path, body):
            calls.append((method, api_path))
            if method == "GET":
                return 200, []
            if method == "POST":
                return 201, {"id": 99}
            return 500, {}

        created = rmod.sync_repo_ruleset(
            fake_create, "WORLD-OF-METARANG", ".github", "main", ["auto-ci / ci-summary-gate"], True, 123456, apply=True
        )
        self.assertEqual(created["action"], "created")
        self.assertEqual(created["ruleset_id"], 99)

        # Idempotent update when present
        def fake_update(method, api_path, body):
            if method == "GET":
                return 200, [{"id": 77, "name": rmod.RULESET_NAME}]
            if method == "PUT" and api_path.endswith("/rulesets/77"):
                return 200, {"id": 77}
            return 500, {}

        updated = rmod.sync_repo_ruleset(
            fake_update, "WORLD-OF-METARANG", ".github", "main", ["auto-ci / ci-summary-gate"], True, 123456, apply=True
        )
        self.assertEqual(updated["action"], "updated")
        self.assertEqual(updated["ruleset_id"], 77)

        # 500 failure raises (zero silent swallow)
        with self.assertRaises(RuntimeError):
            rmod.sync_repo_ruleset(
                lambda m, p, b: (500, {"message": "boom"}),
                "WORLD-OF-METARANG",
                ".github",
                "main",
                ["auto-ci / ci-summary-gate"],
                apply=True,
            )


if __name__ == "__main__":
    unittest.main()
