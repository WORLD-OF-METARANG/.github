import ast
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

    def test_org_admin_python_scripts_compile_and_export_expected_symbols(self):
        expected_funcs = {
            "bootstrap_org_teams.py": {"ensure_team", "main"},
            "configure_repo_standards.py": {"configure_one", "main"},
            "verify_releases_after_transfer.py": {"fetch_releases", "main"},
        }
        for script in SCRIPT_PATHS:
            self.assertTrue(script.is_file(), f"Missing script: {script}")
            py_compile.compile(str(script), doraise=True)
            tree = ast.parse(script.read_text(encoding="utf-8"), filename=str(script))
            defined_funcs = {
                node.name for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)
            }
            for fn in expected_funcs[script.name]:
                self.assertIn(fn, defined_funcs, f"Expected function {fn} in {script.name}")


if __name__ == "__main__":
    unittest.main()
