from __future__ import annotations

import argparse
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[2]


def main() -> None:
    parser = argparse.ArgumentParser(prog="rpm-observatory")
    sub = parser.add_subparsers(dest="cmd", required=True)
    scan = sub.add_parser("scan")
    scan.add_argument("--month", default=datetime.now(timezone.utc).strftime("%Y-%m"))
    sub.add_parser("validate")
    sub.add_parser("validate-candidates")
    sub.add_parser("build-data")
    sub.add_parser("export-network")
    sub.add_parser("build-site")
    args = parser.parse_args()

    if args.cmd == "scan":
        from .scanner import run_scan

        run_scan(ROOT, args.month)
    elif args.cmd == "validate":
        from .validate import validate_records

        validate_records(ROOT / "data" / "verified", ROOT / "data" / "schema" / "observatory_record.schema.json")
    elif args.cmd == "validate-candidates":
        from .validate import validate_records

        validate_records(ROOT / "data" / "candidates", ROOT / "data" / "schema" / "candidate_record.schema.json", allow_missing_dir=True)
    elif args.cmd == "build-data":
        from .data import build_data

        build_data(ROOT)
    elif args.cmd == "export-network":
        from .network import export_network

        export_network(ROOT)
    elif args.cmd == "build-site":
        from .site import build_site

        build_site(ROOT)


if __name__ == "__main__":
    main()