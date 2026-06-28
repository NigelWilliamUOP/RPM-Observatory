from __future__ import annotations

import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

import requests
import yaml
from bs4 import BeautifulSoup

RPM_PATTERNS = [
    re.compile(r"responsible project management", re.I),
    re.compile(r"responsiblepm\.com", re.I),
    re.compile(r"manifesto for responsible project management", re.I),
]


def stable_id(prefix: str, *parts: str) -> str:
    raw = "|".join(p or "" for p in parts).lower().encode("utf-8")
    return f"{prefix}_{hashlib.sha1(raw).hexdigest()[:12]}"


def fetch_text(url: str, timeout: int = 20) -> tuple[str, str]:
    response = requests.get(url, timeout=timeout, headers={"User-Agent": "RPM-Observatory/0.1"})
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    title = soup.title.get_text(" ", strip=True) if soup.title else url
    for tag in soup(["script", "style", "noscript"]):
        tag.decompose()
    text = soup.get_text(" ", strip=True)
    return title, text


def classify_pathway(text: str) -> list[str]:
    t = text.lower()
    pathways = []
    if any(w in t for w in ["webinar", "conference", "workshop", "members", "signatory"]): pathways.append("reach")
    if any(w in t for w in ["adopted", "used by", "embedded", "applied"]): pathways.append("adoption")
    if any(w in t for w in ["course", "students", "curriculum", "teaching"]): pathways.append("education")
    if any(w in t for w in ["policy", "standard", "guidance", "government"]): pathways.append("policy_or_standards")
    return pathways or ["unknown"]


def run_scan(root: Path, month: str) -> None:
    config = yaml.safe_load((root / "config" / "source_registry.yml").read_text(encoding="utf-8"))
    out_dir = root / "data" / "candidates"
    run_dir = root / "data" / "scan_runs"
    out_dir.mkdir(parents=True, exist_ok=True)
    run_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / f"{month}.jsonl"
    scan_run_id = stable_id("scan", month, datetime.now(timezone.utc).isoformat())
    candidates = []
    for source in config.get("sources", []):
        url = source.get("url")
        if source.get("scan_method") not in {"page", "site_search"}:
            continue
        try:
            title, text = fetch_text(url)
        except Exception as exc:
            continue
        if any(p.search(text) for p in RPM_PATTERNS):
            parsed = urlparse(url)
            rec = {
                "record_id": stable_id("rec", url, title),
                "status": "candidate",
                "title": title[:240],
                "summary": f"Candidate RPM mention found on {parsed.netloc}.",
                "entity_type": "source",
                "date_start": None,
                "date_end": None,
                "location": None,
                "country": None,
                "sector": [source.get("source_type", "unknown")],
                "principles": [],
                "pathways": classify_pathway(text[:5000]),
                "evidence_strength": 1,
                "confidence": "medium" if source.get("trust_level") == "medium" else "high",
                "source_ids": [source["source_id"]],
                "relationships": [],
                "date_accessed": datetime.now(timezone.utc).date().isoformat(),
                "reviewer": None,
                "notes": f"URL: {url}",
                "scan_run_id": scan_run_id,
                "candidate_reason": "RPM term found in configured source. Human review required."
            }
            candidates.append(rec)
    if candidates:
        existing = set()
        if out_file.exists():
            for line in out_file.read_text(encoding="utf-8").splitlines():
                if line.strip(): existing.add(json.loads(line)["record_id"])
        with out_file.open("a", encoding="utf-8") as f:
            for rec in candidates:
                if rec["record_id"] not in existing:
                    f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    run_meta = {
        "scan_run_id": scan_run_id,
        "month": month,
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "sources_checked": len(config.get("sources", [])),
        "candidates_found": len(candidates)
    }
    (run_dir / f"{month}.json").write_text(json.dumps(run_meta, indent=2), encoding="utf-8")
    print(json.dumps(run_meta, indent=2))
