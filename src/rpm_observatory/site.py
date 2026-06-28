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
            if line.strip(): records.append(json.loads(line))
    return records


def build_site(root: Path) -> None:
    public = root / "public"
    public.mkdir(exist_ok=True)
    records = load_records(root)
    env = Environment(loader=FileSystemLoader(root / "site"), autoescape=select_autoescape())
    template = env.get_template("index.html.j2")
    html = template.render(records=records, generated=datetime.now(timezone.utc).isoformat())
    (public / "index.html").write_text(html, encoding="utf-8")
    (public / "records.json").write_text(json.dumps(records, indent=2), encoding="utf-8")
    export_network(root)
    print(f"Built site with {len(records)} verified records")


