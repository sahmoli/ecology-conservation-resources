"""Run the release gate and write a deterministic machine-readable receipt."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from verify_release import audit, _read_candidate


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("candidate", nargs="?", type=Path, default=Path("."))
    parser.add_argument("--json", action="store_true", dest="as_json")
    parser.add_argument("--receipt", type=Path, help="also write the receipt to this path")
    args = parser.parse_args()
    try:
        receipt = audit(_read_candidate(args.candidate))
    except Exception as exc:  # noqa: BLE001
        receipt = {"status": "failed", "error": str(exc), "candidate": str(args.candidate)}
        status = 1
    else:
        receipt["candidate"] = str(args.candidate)
        receipt["gate"] = "pass"
        status = 0
    payload = json.dumps(receipt, ensure_ascii=False, sort_keys=True, indent=2) + "\n"
    if args.receipt:
        args.receipt.parent.mkdir(parents=True, exist_ok=True)
        args.receipt.write_text(payload, encoding="utf-8", newline="\n")
    if args.as_json:
        print(payload, end="")
    elif status:
        print(f"resource validation failed: {receipt['error']}", file=sys.stderr)
    else:
        print("resource validation passed")
        for warning in receipt.get("warnings", []):
            print(f"WARNING: {warning}")
    return status


if __name__ == "__main__":
    raise SystemExit(main())
