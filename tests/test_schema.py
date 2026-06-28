import json
from pathlib import Path
from jsonschema import Draft202012Validator


def test_observatory_schema_loads():
    schema = json.loads(Path('data/schema/observatory_record.schema.json').read_text())
    Draft202012Validator.check_schema(schema)


def test_candidate_schema_loads():
    schema = json.loads(Path('data/schema/candidate_record.schema.json').read_text())
    Draft202012Validator.check_schema(schema)
