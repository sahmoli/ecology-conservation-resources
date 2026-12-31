import hashlib
import json
import subprocess
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class MetadataContractTests(unittest.TestCase):
    def test_metadata_validator_passes(self):
        result = subprocess.run(
            ["python3", "scripts/validate_metadata.py", ".", "--json"],
            cwd=ROOT,
            check=False,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        receipt = json.loads(result.stdout)
        self.assertEqual(receipt["status"], "passed")
        self.assertTrue(all(item["ok"] for item in receipt["checks"].values()))

    def test_sidecars_are_manifest_bound(self):
        manifest = json.loads((ROOT / "data/release.json").read_text(encoding="utf-8-sig"))
        for rel in ("data/metadata/schemaorg.jsonld", "data/metadata/dcat.jsonld", "data/metadata/prov.jsonld"):
            self.assertIn(rel, manifest["file_list"])
            digest = hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()
            self.assertEqual(digest, manifest["sha256"][rel])
        schema = json.loads((ROOT / "data/metadata/schemaorg.jsonld").read_text(encoding="utf-8"))
        candidate = [item for item in schema["distribution"] if item["name"].startswith("data/canonical_")]
        self.assertEqual(len(candidate), 2)
        self.assertTrue(all(item["contentUrl"] == "unknown" and item["availability"] == "candidate_only" for item in candidate))

    def test_generation_is_deterministic(self):
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "metadata"
            output.mkdir()
            for rel in ("schemaorg", "dcat", "prov"):
                (output / f"{rel}.jsonld").write_bytes((ROOT / f"data/metadata/{rel}.jsonld").read_bytes())
            before = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in output.iterdir()}
            result = subprocess.run(["python3", "scripts/build_metadata.py", str(ROOT)], check=False, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            after = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in (ROOT / "data/metadata").iterdir()}
            self.assertEqual(before, after)


if __name__ == "__main__":
    unittest.main()
