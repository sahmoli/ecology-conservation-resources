"""Best-effort link health report for scheduled CI runs."""
from __future__ import annotations
import argparse, json, urllib.error, urllib.request
from pathlib import Path

def main() -> int:
    parser = argparse.ArgumentParser(); parser.add_argument("root", nargs="?", type=Path, default=Path(".")); args = parser.parse_args()
    manifest = json.loads((args.root / "data/release.json").read_text(encoding="utf-8-sig"))
    records = json.loads((args.root / "data/canonical_records.json").read_text(encoding="utf-8-sig"))["records"]
    urls = {manifest.get("website"), manifest.get("repository")}
    urls.update(r.get("official_url") for r in records if isinstance(r.get("official_url"), str) and r["official_url"].startswith(("http://", "https://")))
    results = []
    for url in sorted(u for u in urls if u):
        try:
            request = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "eco-resources-link-health/1"})
            with urllib.request.urlopen(request, timeout=10) as response:
                results.append({"url": url, "status": response.status, "ok": 200 <= response.status < 400})
        except Exception as exc:  # best-effort scheduled evidence
            results.append({"url": url, "status": None, "ok": False, "error": type(exc).__name__})
    print(json.dumps({"checked": len(results), "results": results}, ensure_ascii=False, sort_keys=True))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
