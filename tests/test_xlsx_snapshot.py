"""Unit tests for daily .xlsx export, anti-poisoning, openpyxl metadata sanitizer & JSON extractor."""
from __future__ import annotations

import io
import json
from pathlib import Path
import re
import tempfile
import unittest

import openpyxl
from openpyxl.comments import Comment

from scripts.xlsx_snapshot import export as exp_mod
from scripts.xlsx_snapshot import extract as ext_mod
from scripts.xlsx_snapshot import sanitize as san_mod

REPO_ROOT = Path(__file__).resolve().parent.parent


def _sample_workbook_bytes(poison_token: str | None = None, author: str = "leak@local") -> bytes:
    wb = openpyxl.Workbook()
    wb.remove(wb.active)
    wb.properties.creator = author
    wb.properties.lastModifiedBy = author
    for name in ("Dashboard_Summary", "Repo_Registry", "Issues_Queue"):
        ws = wb.create_sheet(title=name)
        ws.append(["ID", "Status", "Score"])
        ws.append(["📊 MONITOR", "VERIFIED_FRESH", 42])
        ws.append([f"{name}-1", poison_token or "ACTIVE", 100])
        ws["B3"].comment = Comment("internal reviewer note", author)
    buf = io.BytesIO()
    wb.save(buf)
    return buf.getvalue()


class TestXlsxSnapshotPipeline(unittest.TestCase):
    def test_url_validation_and_anti_poisoning_guards(self) -> None:
        valid = "https://docs.google.com/spreadsheets/d/" + ("A1b2C3d4E5" * 4) + "/edit#gid=0"
        self.assertTrue(exp_mod.resolve_export_url(valid).endswith("/export?format=xlsx"))
        with self.assertRaises(ValueError):
            exp_mod.resolve_export_url("http://evil.example.com/spreadsheets/d/" + ("A" * 40))
        with self.assertRaises(ValueError):
            exp_mod.verify_anti_poisoning(b"<html>Sign in - Google Accounts</html>")
        with self.assertRaises(ValueError):
            exp_mod.verify_anti_poisoning(_sample_workbook_bytes(poison_token="#REF!"))
        with self.assertRaises(ValueError):
            exp_mod.verify_anti_poisoning(_sample_workbook_bytes(poison_token="=WEBSERVICE(\"http://evil\")"))

        ok = exp_mod.verify_anti_poisoning(_sample_workbook_bytes())
        self.assertTrue(ok["ok"])
        self.assertEqual(ok["tab_count"], 3)

    def test_sanitizer_strips_metadata_comments_leaks_and_keeps_deterministic_hash(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            raw_p = Path(tmp) / "raw.xlsx"
            out1 = Path(tmp) / "clean1.xlsx"
            out2 = Path(tmp) / "clean2.xlsx"
            raw_p.write_bytes(_sample_workbook_bytes(author="private.user@workstation"))

            r1 = san_mod.sanitize_xlsx_metadata(raw_p, out1, snapshot_date="2027-01-01")
            r2 = san_mod.sanitize_xlsx_metadata(raw_p, out2, snapshot_date="2027-01-01")
            self.assertEqual(r1["sha256"], r2["sha256"])
            self.assertEqual(r1["comments_removed"], 3)

            wb = openpyxl.load_workbook(out1)
            self.assertEqual(wb.properties.creator, san_mod.CANONICAL_CREATOR)
            self.assertEqual(wb.properties.lastModifiedBy, san_mod.CANONICAL_CREATOR)
            self.assertIsNone(wb["Dashboard_Summary"]["B3"].comment)
            wb.close()

            leak_p = Path(tmp) / "leak.xlsx"
            leak_p.write_bytes(_sample_workbook_bytes(poison_token="bot@proj-1.iam.gserviceaccount.com"))
            with self.assertRaises(ValueError):
                san_mod.sanitize_xlsx_metadata(leak_p, out1)

    def test_manifest_fallback_cli_extractor_and_workflow_contract(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_p = Path(tmp)
            mdir = tmp_p / "sheets"
            mdir.mkdir()
            tabs_meta = []
            for idx, tname in enumerate(("Dashboard_Summary", "Repo_Registry", "Issues_Queue"), 1):
                fn = f"tab_{idx}.json"
                tabs_meta.append({"tab_name": tname, "file": fn})
                (mdir / fn).write_text(
                    json.dumps({"tab_name": tname, "headers": ["Slug", "Count"], "rows": [["📊 RIBBON", 42], ["threejs", idx]]}),
                    encoding="utf-8",
                )
            (mdir / "manifest.json").write_text(json.dumps({"tabs": tabs_meta}), encoding="utf-8")

            xlsx_p = tmp_p / "snap.xlsx"
            json_p = tmp_p / "snap.json"
            self.assertEqual(exp_mod.main(["-o", str(xlsx_p), "--sheet-url", "https://invalid.local", "--manifest-dir", str(mdir)]), 0)
            self.assertEqual(san_mod.main([str(xlsx_p), "--date", "2027-01-01"]), 0)
            self.assertEqual(ext_mod.main([str(xlsx_p), "-o", str(json_p)]), 0)

            extracted = json.loads(json_p.read_text(encoding="utf-8"))
            self.assertEqual(extracted["tab_count"], 3)
            self.assertEqual(extracted["total_records"], 3)
            self.assertEqual(extracted["tabs"][0]["records"][0]["Slug"], "threejs")

        wf = (REPO_ROOT / ".github" / "workflows" / "daily-xlsx-snapshot.yml").read_text(encoding="utf-8")
        self.assertIn("permissions: {}", wf)
        self.assertNotIn("@main", wf)
        self.assertNotIn("secrets: inherit", wf)
        for use_ref in re.findall(r"uses:\s*([^\s#]+)", wf):
            self.assertRegex(use_ref, r"@[0-9a-f]{40}$")


if __name__ == "__main__":
    unittest.main()
