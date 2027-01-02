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
        self.assertEqual(canonical["deadline"], {"kind": "official", "value": "2027-01-01"})

    def test_expired_cfp_is_closed(self):
        row = {"journal_en": "Example Journal", "topic_en": "Expired Topic", "topic_zh": "已截止专题", "deadline": "2026-12-31", "official_url": "https://example.org/cfp"}
        canonical = build_canonical_records.canonical_record(row, resource_type="journal_cfp", source_path="data/journal-cfps.csv", dataset_license="CC-BY-4.0", dataset_checked_at="2027-01-01", reference_date="2027-01-01")
        self.assertEqual(canonical["deadline"], {"kind": "closed", "value": "2026-12-31"})
        self.assertEqual(canonical["status"], "closed")

    def test_rights_unknown_is_never_known(self):
        for record, ds_lic in [({}, None), ({}, ""), ({}, "unknown"), ({"license": "unknown"}, "unknown")]:
            rights, status = build_canonical_records.rights_state(record, ds_lic, "data/example.json")
            self.assertEqual(status, "unknown")
            self.assertEqual(rights["status"], "unknown")
            self.assertEqual(rights["expression"], "unknown")

    def test_standards_license_mappings(self):
        for lic in ("CC_BY_4_0", "CC0_OR_CC_BY", "MIT_OR_APACHE_2", "CC_BY_SA", "LicenseRef-UN-Public-Domain-Official-Decision", "UN/CBD Public Document", "UN-CBD"):
            rights, status = build_canonical_records.rights_state({"source_license": lic, "official_url": "https://example.org"}, None, "data/standards/standards.json")
            self.assertEqual(status, "known", lic)
            self.assertTrue(rights["url"].startswith("https://"), lic)
        for lic in ("PROPRIETARY_STANDARD_LINK_ONLY", "PUBLISHER_TERMS_LINK_ONLY", "CC_BY_NC"):
            rights, status = build_canonical_records.rights_state({"source_license": lic, "official_url": "https://example.org"}, None, "data/standards/standards.json")
            self.assertEqual(status, "restricted", lic)
        rights, status = build_canonical_records.rights_state({"source_license": "OPEN_COMMUNITY_TERMS", "official_url": "https://example.org/terms"}, None, "data/standards/standards.json")
        self.assertEqual(status, "known")
        self.assertEqual(rights["url"], "https://example.org/terms")

    def test_wave1_gate_and_export_syntax(self):
        receipt = validate_wave1.validate(ROOT)
        self.assertEqual(receipt["status"], "passed")
        metadata = json.loads((ROOT / "data/exports/citation-export.json").read_text(encoding="utf-8"))
        self.assertEqual(metadata["included_count"] + metadata["omitted_count"], 415)
        glossary = json.loads((ROOT / "data/glossary/glossary.json").read_text(encoding="utf-8"))["entries"]
        by_id = {e["sense_id"]: e for e in glossary}
        for sid, variant in (
            ("population.allee_effect", "阿利效应"),
            ("niche.ecological", "生态龛"),
            ("niche.realized", "实现生态位"),
            ("community.flagship_species", "旗舰物种"),
            ("landscape.fragmentation", "生境碎片化"),
            ("stats.hierarchical_model", "等级贝叶斯模型"),
        ):
            self.assertIn(variant, by_id[sid]["zh_alt"])
            self.assertNotIn(variant, by_id[sid]["pitfall_zh"])
        bib_text = (ROOT / "data/exports/citations.bib").read_text(encoding="utf-8")
        ris_text = (ROOT / "data/exports/citations.ris").read_text(encoding="utf-8")
        self.assertNotIn("@article{", bib_text)
        self.assertIn(r"Nature Ecology \& Evolution", bib_text)
        self.assertIn(r"Trends in Ecology \& Evolution", bib_text)
        self.assertIn("year = {", bib_text)
        self.assertTrue(ris_text.startswith("TY  - "))
        self.assertNotIn("\n#", "\n" + ris_text)
        self.assertIn("TY  - SER\n", ris_text)
        self.assertIn("PY  - ", ris_text)
        self.assertEqual(export_citations.build(ROOT)["included_count"], metadata["included_count"])


if __name__ == "__main__":
    unittest.main()

