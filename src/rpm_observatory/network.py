from __future__ import annotations

import csv
import json
from pathlib import Path

import networkx as nx


def _records(root: Path):
    data_dir = root / "data" / "verified"
    if not data_dir.exists():
        return []
    rows = []
    for file in data_dir.glob("*.jsonl"):
        for line in file.read_text(encoding="utf-8").splitlines():
            if line.strip(): rows.append(json.loads(line))
    return rows


def export_network(root: Path) -> None:
    public = root / "public" / "downloads"
    public.mkdir(parents=True, exist_ok=True)
    G = nx.DiGraph()
    for rec in _records(root):
        G.add_node(rec["record_id"], label=rec["title"], node_type=rec["entity_type"], evidence_strength=rec["evidence_strength"])
        for rel in rec.get("relationships", []):
            G.add_edge(rel["source"], rel["target"], relationship=rel["type"], record_id=rec["record_id"])
    with (public / "rpm_nodes.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Id", "Label", "node_type", "evidence_strength"])
        for node, attrs in G.nodes(data=True):
            writer.writerow([node, attrs.get("label", node), attrs.get("node_type", "unknown"), attrs.get("evidence_strength", "")])
    with (public / "rpm_edges.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Source", "Target", "Type", "relationship", "record_id"])
        for src, dst, attrs in G.edges(data=True):
            writer.writerow([src, dst, "Directed", attrs.get("relationship", "related"), attrs.get("record_id", "")])
    nx.write_graphml(G, public / "rpm_network.graphml")
    print(f"Exported network with {G.number_of_nodes()} nodes and {G.number_of_edges()} edges")
