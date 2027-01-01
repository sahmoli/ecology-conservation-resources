#!/usr/bin/env python3
"""Quickstart: Load Ecology & Conservation Open Resources in Python (standard library only)."""

from __future__ import annotations

import csv
import json
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[1] / "data"


def read_csv_rows(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def main() -> None:
    release = json.loads((DATA_DIR / "release.json").read_text(encoding="utf-8"))
    grants = read_csv_rows(DATA_DIR / "grants.csv")
    journals = read_csv_rows(DATA_DIR / "journals.csv")
    cfps = read_csv_rows(DATA_DIR / "journal-cfps.csv")
    conferences = read_csv_rows(DATA_DIR / "conferences.csv")
    glossary = read_csv_rows(DATA_DIR / "glossary" / "glossary.csv")

    print(
        f"Release {release['checked_date_bjt']} | "
        f"{len(grants)} grants, {len(journals)} journals ({len(cfps)} CFPs), "
        f"{len(conferences)} conferences, {len(glossary)} core glossary senses"
    )

    # Example 1: Double-blind journals with a $0 publishing path
    db_zero = [
        j for j in journals if j.get("review_model") == "double" and j.get("zero_fee_path") == "true"
    ]
    print(f"\nDouble-blind + $0-path journals ({len(db_zero)}):")
    for j in db_zero[:5]:
        print(f"  - {j['name_en']} ({j['oa_mode']}) -> {j['guidelines_url']}")

    # Example 2: Catch common EN->ZH translation pitfalls
    probes = ("拱心石物种", "生态利基", "已实现生态位")
    print("\nTranslation-pitfall checks:")
    for q in probes:
        hits = [g for g in glossary if q in (g.get("pitfall_zh") or g.get("forbidden_zh", ""))]
        for h in hits:
            print(f"  - Avoid '{q}' -> {h['zh_pref']} ({h['en_us']}) [{h['sense_id']}]")


if __name__ == "__main__":
    main()
