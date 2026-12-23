import json
import pathlib
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
MANIFEST_PATH = REPO_ROOT / "governance" / "org-webhooks.json"

FORBIDDEN_HIGH_CHURN_EVENTS = {
    "check_run",
    "check_suite",
    "workflow_job",
    "status",
    "deployment",
    "deployment_status",
    "page_build",
}

EXPECTED_TASK_HUB_EVENTS = [
    "repository",
    "issues",
    "issue_comment",
    "pull_request",
    "workflow_run",
]


class TestOrgWebhooksManifest(unittest.TestCase):
    def setUp(self):
        self.assertTrue(MANIFEST_PATH.is_file(), f"Missing manifest: {MANIFEST_PATH}")
        raw = MANIFEST_PATH.read_bytes()
        self.assertNotIn(b"\r\n", raw, "CRLF line ending detected in governance/org-webhooks.json")
        self.manifest = json.loads(raw.decode("utf-8"))

    def test_manifest_metadata_and_global_exclusions(self):
        self.assertEqual(self.manifest.get("organization"), "WORLD-OF-METARANG")
        self.assertEqual(self.manifest.get("max_payload_bytes"), 524288)
        excluded = set(self.manifest.get("globally_excluded_events", []))
        self.assertTrue(FORBIDDEN_HIGH_CHURN_EVENTS.issubset(excluded))

    def test_task_hub_and_bale_router_allowlists_exclude_high_churn_events(self):
        webhooks = self.manifest.get("webhooks", {})
        self.assertIn("task-hub", webhooks)
        self.assertIn("github-bale-router", webhooks)

        th = webhooks["task-hub"]
        self.assertEqual(th["events"], EXPECTED_TASK_HUB_EVENTS)
        self.assertEqual(th["pruned_http_status"], 202)
        self.assertEqual(th["max_payload_bytes"], 524288)
        self.assertTrue(FORBIDDEN_HIGH_CHURN_EVENTS.isdisjoint(set(th["events"])))
        self.assertTrue(FORBIDDEN_HIGH_CHURN_EVENTS.issubset(set(th["excluded_events"])))

        br = webhooks["github-bale-router"]
        self.assertGreaterEqual(len(br["events"]), 5)
        self.assertEqual(br["pruned_http_status"], 202)
        self.assertEqual(br["max_payload_bytes"], 524288)
        self.assertTrue(FORBIDDEN_HIGH_CHURN_EVENTS.isdisjoint(set(br["events"])))
        self.assertTrue(FORBIDDEN_HIGH_CHURN_EVENTS.issubset(set(br["excluded_events"])))

    def test_cloudflare_free_tier_waf_expressions_filter_header_and_body_size(self):
        waf = self.manifest.get("cloudflare_waf_free_tier", {})
        self.assertEqual(waf.get("max_payload_bytes"), 524288)
        for key in ("task_hub_expression", "github_bale_router_expression", "recommended_combined_expression"):
            expr = waf.get(key, "")
            self.assertIn('http.request.headers["x-github-event"]', expr, f"{key} must filter x-github-event header")
            self.assertIn("http.request.body.size gt 524288", expr, f"{key} must filter >512 KiB bodies")
            for bad_evt in FORBIDDEN_HIGH_CHURN_EVENTS:
                self.assertNotIn(f'"{bad_evt}"', expr, f"{key} must not allowlist pruned event {bad_evt}")


if __name__ == "__main__":
    unittest.main()
