from __future__ import annotations

import csv
import json
from datetime import date
from pathlib import Path


ENTITY_TYPES = {
    "event": "event",
    "movement": "movement",
    "organisation": "organisation",
    "organization": "organisation",
    "person": "person",
    "principle": "principle",
    "publication": "publication",
}

PATHWAY_KEYWORDS = {
    "adoption": ("signing", "adopt", "corporate", "manifesto"),
    "community": ("community", "conversation", "meetup"),
    "education": ("education", "school", "student", "teaching", "training", "university"),
    "policy_or_standards": ("policy", "parliament", "standard", "government"),
    "practice_change": ("practice", "toolkit", "workshop", "programme"),
    "reach": ("conference", "event", "keynote", "webinar", "members"),
    "research": ("academic", "article", "paper", "publication", "research"),
}


def _pathways(row: dict[str, str]) -> list[str]:
    text = " ".join(
        row.get(key, "") for key in ("Label", "node_type", "subtype", "notes")
    ).lower()
    found = [
        pathway
        for pathway, terms in PATHWAY_KEYWORDS.items()
        if any(term in text for term in terms)
    ]
    return found or ["unknown"]


def _record_from_node(row: dict[str, str], relationships: list[dict[str, str]]) -> dict:
    raw_id = row["Id"].strip()
    node_type = row.get("node_type", "").strip().lower()
    source_ids = [
        f"source_row_{item.strip()}"
        for item in row.get("source_rows", "").replace(";", ",").split(",")
        if item.strip()
    ]
    if not source_ids:
        source_ids = ["source_seed_network"]

    strength = row.get("evidence_strength_max") or "0"
    try:
        evidence_strength = min(5, max(0, round(float(strength))))
    except ValueError:
        evidence_strength = 0

    first_year = row.get("first_year", "").strip()
    date_start = f"{first_year}-01-01" if first_year.isdigit() else None

    return {
        "record_id": f"rec_{raw_id}",
        "status": "verified",
        "title": row.get("Label", raw_id).strip(),
        "summary": row.get("notes", "").strip(),
        "entity_type": ENTITY_TYPES.get(node_type, "evidence_item"),
        "date_start": date_start,
        "date_end": None,
        "location": row.get("geography", "").strip() or None,
        "country": None,
        "sector": [row.get("subtype", "").strip()] if row.get("subtype", "").strip() else [],
        "principles": [],
        "pathways": _pathways(row),
        "evidence_strength": evidence_strength,
        "confidence": "high" if evidence_strength >= 4 else "medium" if evidence_strength >= 2 else "low",
        "source_ids": source_ids,
        "relationships": relationships,
        "date_accessed": date.today().isoformat(),
        "reviewer": "seed-import",
        "notes": row.get("source_urls", "").strip() or None,
    }


def build_data(root: Path) -> None:
    seed_dir = root / "data" / "seed"
    nodes_path = seed_dir / "rpm_gephi_nodes_seed.csv"
    edges_path = seed_dir / "rpm_gephi_edges_seed.csv"
    verified_dir = root / "data" / "verified"
    verified_dir.mkdir(parents=True, exist_ok=True)

    relationships_by_source: dict[str, list[dict[str, str]]] = {}
    with edges_path.open(newline="", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            source = row.get("Source", "").strip()
            target = row.get("Target", "").strip()
            if not source or not target:
                continue
            relationships_by_source.setdefault(source, []).append(
                {
                    "source": f"rec_{source}",
                    "target": f"rec_{target}",
                    "type": row.get("relation", "").strip() or row.get("Label", "").strip() or "related",
                }
            )

    records = []
    with nodes_path.open(newline="", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            node_id = row.get("Id", "").strip()
            if node_id:
                records.append(_record_from_node(row, relationships_by_source.get(node_id, [])))

    out_file = verified_dir / "seed_records.jsonl"
    with out_file.open("w", encoding="utf-8") as f:
        for record in sorted(records, key=lambda item: item["record_id"]):
            f.write(json.dumps(record, ensure_ascii=False) + "\n")

    build_dir = root / "build"
    build_dir.mkdir(exist_ok=True)
    (build_dir / "record_count.json").write_text(
        json.dumps({"verified_records": len(records)}, indent=2),
        encoding="utf-8",
    )
    print(f"Built {len(records)} verified records from seed network")
