import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import build_canonical_records  # noqa: E402
import export_citations  # noqa: E402
import validate_wave1  # noqa: E402


class Wave1HardeningTests(unittest.TestCase):
    def test_journal_cfp_topics_are_titles(self):
        row = {"journal_en": "Example Journal", "topic_en": "Biodiversity recovery", "topic_zh": "生物多样性恢复", "deadline": "2027-01-01", "official_url": "https://example.org/cfp"}
        canonical = build_canonical_records.canonical_record(row, resource_type="journal_cfp", source_path="data/journal-cfps.csv", dataset_license="CC-BY-4.0", dataset_checked_at="2027-01-01")
        self.assertEqual(canonical["title_en"], "Biodiversity recovery")
        self.assertEqual(canonical["title_zh"], "生物多样性恢复")

    def test_rights_unknown_is_not_truthy_known(self):
        rights, status = build_canonical_records.rights_state({}, None, "data/example.json")
        self.assertEqual(status, "unknown")
        self.assertEqual(rights["status"], "unknown")
        self.assertFalse(rights["status"] == "known")

    def test_wave1_gate_and_export_metadata(self):
        receipt = validate_wave1.validate(ROOT)
        self.assertEqual(receipt["status"], "passed")
        metadata = json.loads((ROOT / "data/exports/citation-export.json").read_text(encoding="utf-8"))
        self.assertEqual(metadata["included_count"] + metadata["omitted_count"], 443)
        self.assertTrue((ROOT / "data/exports/citations.bib").is_file())
        self.assertTrue((ROOT / "data/exports/citations.ris").is_file())
        self.assertEqual(export_citations.build(ROOT)["included_count"], metadata["included_count"])


if __name__ == "__main__":
    unittest.main()
