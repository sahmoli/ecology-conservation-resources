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
        self.assertEqual(self.doc["record_count"], 415)
        self.assertEqual(len({row["id"] for row in records}), len(records))
        self.assertEqual(self.doc["counts"]["grant"], 66)
        self.assertEqual(self.doc["counts"]["journal"], 70)
        self.assertEqual(self.doc["counts"]["journal_cfp"], 15)
        self.assertEqual(self.doc["counts"]["standard"], 55)
        self.assertEqual(self.doc["counts"]["conference"], 33)
        self.assertEqual(self.doc["counts"]["seminar_series"], 20)
        self.assertEqual(self.doc["counts"]["seminar_talk"], 4)
        self.assertEqual(self.doc["counts"]["glossary_sense"], 152)

    def test_source_record_and_unknown_policy_are_lossless(self):
        row = self.doc["records"][0]
        self.assertIn("raw_record", row["extensions"])
        self.assertEqual(row["extensions"]["raw_id"], row["provenance"]["source_record"])
        self.assertEqual(row["accessed_at"], "unknown")
        self.assertIn(row["rights"]["status"], {"known", "unknown", "restricted", "unavailable"})

    def test_cfp_journal_grant_and_provenance_semantics(self):
        records = self.doc["records"]
        expired_cfps = [
            r for r in records
            if r["resource_type"] == "journal_cfp" and r["deadline"]["value"] == "2026-12-31"
        ]
        self.assertEqual(len(expired_cfps), 3)
        for row in expired_cfps:
            self.assertEqual(row["deadline"]["kind"], "closed")
            self.assertEqual(row["status"], "closed")

        journals = [r for r in records if r["resource_type"] == "journal"]
        self.assertTrue(all(r["status"] == "active" for r in journals))
        unverified_journals = [
            r for r in journals
            if r["extensions"]["raw_record"].get("rules_verified") is None
            and r["extensions"]["raw_record"].get("fees_status") == "unverified"
        ]
        self.assertGreater(len(unverified_journals), 0)
        self.assertTrue(all(r["verified_at"] == "unknown" for r in unverified_journals))

        rolling_grants = [
            r for r in records
            if r["resource_type"] == "grant"
            and r["extensions"]["raw_record"].get("intake_status") == "rolling"
        ]
        self.assertEqual(len(rolling_grants), 3)
        for row in rolling_grants:
            self.assertEqual(row["status"], "rolling")
            self.assertEqual(row["deadline"]["kind"], "rolling")

        non_standards = [r for r in records if r["resource_type"] != "standard"]
        self.assertTrue(all(r["provenance"]["source"] == "ai-assisted" for r in non_standards))
        standards = [r for r in records if r["resource_type"] == "standard"]
        self.assertTrue(all(r["provenance"]["source"] == r["extensions"]["raw_record"]["provenance"] for r in standards))

        glossary_recs = [r for r in records if r["resource_type"] == "glossary_sense"]
        self.assertEqual(len(glossary_recs), 152)
        self.assertTrue(all(r["rights"]["status"] == "known" for r in glossary_recs))
        kmgbf_recs = [r for r in glossary_recs if r["extensions"]["raw_record"].get("source_id") == "CBD-KMGBF"]
        self.assertEqual(len(kmgbf_recs), 10)
        self.assertTrue(all(r["rights"]["expression"] == "LicenseRef-UN-Public-Domain-Official-Decision" for r in kmgbf_recs))

    def test_validator_receipt_passes(self):
        receipt = validate_canonical.audit(ROOT)
        self.assertEqual(receipt["status"], "passed")
        self.assertEqual(receipt["record_count"], 415)
        self.assertTrue(all(item["ok"] for item in receipt["source_id_parity"].values()))


if __name__ == "__main__":
    unittest.main()



