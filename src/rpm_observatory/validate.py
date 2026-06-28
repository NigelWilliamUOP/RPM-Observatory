from __future__ import annotations

import json
from pathlib import Path
from jsonschema import Draft202012Validator


def iter_jsonl(path: Path):
    for file in sorted(path.glob("*.jsonl")):
        with file.open("r", encoding="utf-8") as f:
            for line_no, line in enumerate(f, start=1):
                line = line.strip()
                if not line:
                    continue
                yield file, line_no, json.loads(line)


def validate_records(data_dir: Path, schema_path: Path, allow_missing_dir: bool = False) -> None:
    if not data_dir.exists():
        if allow_missing_dir:
            print(f"No directory to validate: {data_dir}")
            return
        raise FileNotFoundError(data_dir)
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema)
    errors = []
    for file, line_no, record in iter_jsonl(data_dir):
        for error in validator.iter_errors(record):
            errors.append(f"{file}:{line_no}: {error.message}")
        if record.get("status") == "verified" and not record.get("reviewer"):
            errors.append(f"{file}:{line_no}: verified record requires reviewer")
        if record.get("evidence_strength", 0) >= 5 and "outcome_impact" not in record.get("pathways", []):
            errors.append(f"{file}:{line_no}: evidence strength 5 requires outcome_impact pathway")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Validated records in {data_dir}")
