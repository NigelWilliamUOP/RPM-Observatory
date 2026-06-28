from __future__ import annotations

import json
from pathlib import Path
from datetime import datetime, timezone

from jinja2 import Environment, FileSystemLoader, select_autoescape

from .network import export_network


def load_records(root: Path):
    data_dir = root / "data" / "verified"
    if not data_dir.exists():
        return []
    records = []
    for file in data_dir.glob("*.jsonl"):
        for line in file.read_text(encoding="utf-8").splitlines():
            if line.strip():
                records.append(json.loads(line))
    return sorted(records, key=lambda record: (record.get("entity_type", ""), record.get("title", "")))


def _unique_values(records: list[dict], key: str) -> list[str]:
    values = set()
    for record in records:
        value = record.get(key, [])
        if isinstance(value, list):
            values.update(item for item in value if item)
        elif value:
            values.add(value)
    return sorted(values)


def build_site(root: Path) -> None:
    public = root / "public"
    records_dir = public / "records"
    public.mkdir(exist_ok=True)
    records_dir.mkdir(exist_ok=True)
    records = load_records(root)
    generated = datetime.now(timezone.utc).isoformat()
    env = Environment(loader=FileSystemLoader(root / "site"), autoescape=select_autoescape())

    index_template = env.get_template("index.html.j2")
    index_html = index_template.render(records=records, generated=generated)
    (public / "index.html").write_text(index_html, encoding="utf-8")

    records_template = env.get_template("records.html.j2")
    records_html = records_template.render(
        records=records,
        generated=generated,
        entity_types=_unique_values(records, "entity_type"),
        pathways=_unique_values(records, "pathways"),
    )
    (records_dir / "index.html").write_text(records_html, encoding="utf-8")

    (public / "records.json").write_text(json.dumps(records, indent=2), encoding="utf-8")
    export_network(root)
    print(f"Built site with {len(records)} verified records")
