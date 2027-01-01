import json
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import validate_canonical  # noqa: E402


class CanonicalRecordsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = json.loads((ROOT / "data/canonical_records.json").read_text(encoding="utf-8"))

    def test_expected_counts_and_unique_ids(self):
        records = self.doc["records"]
        self.assertEqual(self.doc["record_count"], 443)
        self.assertEqual(len({row["id"] for row in records}), len(records))
        self.assertEqual(self.doc["counts"]["grant"], 66)
        self.assertEqual(self.doc["counts"]["journal_cfp"], 15)
        self.assertEqual(self.doc["counts"]["glossary_sense"], 185)

    def test_source_record_and_unknown_policy_are_lossless(self):
        row = self.doc["records"][0]
        self.assertIn("raw_record", row["extensions"])
        self.assertEqual(row["extensions"]["raw_id"], row["provenance"]["source_record"])
        self.assertEqual(row["accessed_at"], "unknown")
        self.assertIn(row["rights"]["status"], {"known", "unknown", "restricted", "unavailable"})

    def test_validator_receipt_passes(self):
        receipt = validate_canonical.audit(ROOT)
        self.assertEqual(receipt["status"], "passed")
        self.assertEqual(receipt["record_count"], 443)
        self.assertTrue(all(item["ok"] for item in receipt["source_id_parity"].values()))


if __name__ == "__main__":
    unittest.main()
