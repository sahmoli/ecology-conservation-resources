import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class MetadataContractTests(unittest.TestCase):
    def test_metadata_validator_passes(self):
        result = subprocess.run(
            [sys.executable, "scripts/validate_metadata.py", ".", "--json"],
            cwd=ROOT,
            check=False,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        receipt = json.loads(result.stdout)
        self.assertEqual(receipt["status"], "passed")
        self.assertTrue(all(item["ok"] for item in receipt["checks"].values()))

    def test_sidecars_are_manifest_bound_and_cross_platform(self):
        manifest = json.loads((ROOT / "data/release.json").read_text(encoding="utf-8-sig"))
        for rel in ("data/metadata/schemaorg.jsonld", "data/metadata/dcat.jsonld", "data/metadata/prov.jsonld"):
            self.assertIn(rel, manifest["file_list"])
            digest = hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()
            self.assertEqual(digest, manifest["sha256"][rel])
        schema = json.loads((ROOT / "data/metadata/schemaorg.jsonld").read_text(encoding="utf-8"))
        derived = [
            item for item in schema["distribution"]
            if item["name"].startswith(("data/canonical_", "data/exports/"))
            or item["name"] in {"data/glossary/ecology-core.tbx", "data/glossary/ecology-core.skos.jsonld"}
        ]
        self.assertEqual(len(derived), 7)
        self.assertTrue(all(item["contentUrl"] == "unknown" and item["availability"] == "derived_artifact" for item in derived))
        by_name = {item["name"]: item for item in schema["distribution"]}
        self.assertEqual(by_name["data/exports/citations.bib"]["encodingFormat"], "application/x-bibtex")
        self.assertEqual(by_name["data/exports/citations.ris"]["encodingFormat"], "application/x-research-info-systems")
        self.assertEqual(by_name["data/glossary/ecology-core.tbx"]["encodingFormat"], "application/xml")
        self.assertEqual(by_name["data/glossary/ecology-core.skos.jsonld"]["encodingFormat"], "application/ld+json")

        prov = json.loads((ROOT / "data/metadata/prov.jsonld").read_text(encoding="utf-8"))
        activity = next(item for item in prov["@graph"] if item.get("@type") == "prov:Activity")
        used_ids = [item.get("@id", "") for item in activity.get("prov:used", [])]
        self.assertFalse(any(m in u for u in used_ids for m in ("/data/canonical_", "/data/exports/", "/ecology-core.tbx", "/ecology-core.skos.jsonld")))

    def test_generation_is_deterministic(self):
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "metadata"
            output.mkdir()
            for rel in ("schemaorg", "dcat", "prov"):
                (output / f"{rel}.jsonld").write_bytes((ROOT / f"data/metadata/{rel}.jsonld").read_bytes())
            before = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in output.iterdir()}
            result = subprocess.run([sys.executable, "scripts/build_metadata.py", str(ROOT)], check=False, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            after = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in (ROOT / "data/metadata").iterdir()}
            self.assertEqual(before, after)


if __name__ == "__main__":
    unittest.main()
