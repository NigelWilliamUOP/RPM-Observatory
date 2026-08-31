#!/usr/bin/env python3
"""Synchronise the Public Evidence Observatory catalogue to GitHub.

The script is idempotent. Stable HTML markers identify the programme epic,
increment epics, acceptance gates and 87 requirement issues.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

API = "https://api.github.com"
BACKLOG = Path("project-evidence-observatory/delivery/github_backlog.json")
EXPECTED_SHA256 = "061d69069c20118a83e77532be7a09fff6c00f973479a6755b0bd63265bad59a"
MARKER = re.compile(r"<!--\s*PEO-TRACKER-ID:\s*([^\s]+)\s*-->")
DELAY = float(os.environ.get("PEO_GITHUB_MUTATION_DELAY", "0.40"))


def call(method: str, path: str, payload: dict[str, Any] | None = None) -> Any:
    token = os.environ["GITHUB_TOKEN"]
    url = path if path.startswith("http") else API + path
    body = None if payload is None else json.dumps(payload).encode("utf-8")
    headers = {
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {token}",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "PEO-backlog-sync-v0.3",
    }
    if body is not None:
        headers["Content-Type"] = "application/json"
    for attempt in range(7):
        request = urllib.request.Request(url, data=body, headers=headers, method=method)
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                raw = response.read()
                result = json.loads(raw.decode("utf-8")) if raw else None
                if method != "GET":
                    time.sleep(DELAY)
                return result
        except urllib.error.HTTPError as exc:
            retryable = exc.code in {403, 408, 409, 422, 429, 500, 502, 503, 504}
            if retryable and attempt < 6:
                delay = float(exc.headers.get("Retry-After") or min(60, 2**attempt))
                print(f"Retrying {method} {url} after HTTP {exc.code}: {delay}s")
                time.sleep(delay)
                continue
            detail = exc.read().decode("utf-8", errors="replace")
            raise RuntimeError(f"{method} {url}: HTTP {exc.code}: {detail[:1000]}") from exc
    raise RuntimeError(f"Retries exhausted for {method} {url}")


def pages(path: str) -> list[dict[str, Any]]:
    output: list[dict[str, Any]] = []
    page = 1
    separator = "&" if "?" in path else "?"
    while True:
        batch = call("GET", f"{path}{separator}per_page=100&page={page}")
        if not isinstance(batch, list):
            raise TypeError(f"Expected list from {path}")
        output.extend(batch)
        if len(batch) < 100:
            return output
        page += 1


def marker(tracker_id: str) -> str:
    return f"<!-- PEO-TRACKER-ID: {tracker_id} -->"


def short_title(title: str) -> str:
    return re.sub(r"^\[[^]]+\]\s*", "", title).strip()


def main() -> None:
    repository = os.environ["GITHUB_REPOSITORY"]
    owner, repo = repository.split("/", 1)
    base = f"/repos/{owner}/{repo}"
    raw = BACKLOG.read_bytes()
    actual_hash = hashlib.sha256(raw).hexdigest()
    if actual_hash != EXPECTED_SHA256:
        raise SystemExit(f"Backlog hash mismatch: {actual_hash}")
    backlog = json.loads(raw)
    requirements = backlog["requirements"]
    milestones = backlog["milestones"]
    if backlog["repository"] != repository or len(requirements) != 87 or len(milestones) != 11:
        raise SystemExit("Backlog identity or counts are invalid")
    ids = {row["id"] for row in requirements}
    if len(ids) != 87:
        raise SystemExit("Requirement IDs are not unique")
    for row in requirements:
        unknown = set(row.get("depends_on", [])) - ids
        if unknown:
            raise SystemExit(f"{row['id']} has unknown dependencies: {sorted(unknown)}")

    stats = {"labels": 0, "milestones": 0, "issues_created": 0, "issues_updated": 0}

    existing_labels = {row["name"]: row for row in pages(base + "/labels?")}
    for definition in backlog["labels"]:
        desired = {
            "name": definition["name"],
            "color": definition["color"].lstrip("#"),
            "description": definition.get("description", "")[:100],
        }
        current = existing_labels.get(definition["name"])
        if current is None:
            call("POST", base + "/labels", desired)
            stats["labels"] += 1
        elif current.get("color", "").lower() != desired["color"].lower() or (current.get("description") or "") != desired["description"]:
            encoded = urllib.parse.quote(definition["name"], safe="")
            call("PATCH", base + f"/labels/{encoded}", desired)
            stats["labels"] += 1

    existing_milestones = {row["title"]: row for row in pages(base + "/milestones?state=all&")}
    milestone_map: dict[str, dict[str, Any]] = {}
    for definition in milestones:
        description = (
            definition["description"]
            + "\n\nExit gate: "
            + definition["exit_gate"]
            + "\n\nManaged from project-evidence-observatory/delivery/github_backlog.json."
        )
        payload = {"title": definition["title"], "state": "open", "description": description}
        current = existing_milestones.get(definition["title"])
        if current is None:
            current = call("POST", base + "/milestones", payload)
            stats["milestones"] += 1
        elif current.get("description") != description or current.get("state") != "open":
            current = call("PATCH", base + f"/milestones/{current['number']}", payload)
            stats["milestones"] += 1
        milestone_map[definition["key"]] = current

    issues: dict[str, dict[str, Any]] = {}
    for issue in pages(base + "/issues?state=all&"):
        if "pull_request" in issue:
            continue
        match = MARKER.search(issue.get("body") or "")
        if match:
            issues[match.group(1)] = issue

    def ensure_issue(tracker_id: str, title: str, body: str, labels: list[str], milestone: int | None) -> dict[str, Any]:
        payload: dict[str, Any] = {"title": title, "body": body, "labels": labels}
        if milestone is not None:
            payload["milestone"] = milestone
        current = issues.get(tracker_id)
        if current is None:
            current = call("POST", base + "/issues", payload)
            issues[tracker_id] = current
            stats["issues_created"] += 1
            return current
        current_labels = sorted(label["name"] for label in current.get("labels", []))
        desired_labels = sorted(labels)
        current_milestone = (current.get("milestone") or {}).get("number")
        if current.get("title") != title or current_labels != desired_labels or current_milestone != milestone or current.get("state") != "open":
            payload["state"] = "open"
            current = call("PATCH", base + f"/issues/{current['number']}", payload)
            issues[tracker_id] = current
            stats["issues_updated"] += 1
        return current

    programme = backlog["programme"]
    ensure_issue(
        programme["id"],
        programme["title"],
        marker(programme["id"]) + "\n\n# Programme epic\n\n" + programme["description"],
        ["peo", "type:epic"],
        None,
    )
    for item in milestones:
        epic_id = f"PEO-{item['key']}-EPIC"
        gate_id = f"PEO-{item['key']}-GATE"
        milestone_number = milestone_map[item["key"]]["number"]
        ensure_issue(
            epic_id,
            f"[{epic_id}] {item['short_title']}",
            marker(epic_id) + "\n\n# " + item["short_title"] + "\n\n" + item["description"],
            ["peo", "type:epic", f"increment:{item['number']}"],
            milestone_number,
        )
        ensure_issue(
            gate_id,
            f"[{gate_id}] Acceptance gate: {item['short_title']}",
            marker(gate_id) + "\n\n# Acceptance gate\n\n" + item["exit_gate"],
            ["peo", "type:acceptance", f"increment:{item['number']}"],
            milestone_number,
        )
    for row in requirements:
        item = next(m for m in milestones if m["key"] == row["milestone"])
        labels = [
            "peo",
            "type:requirement",
            f"priority:{row['priority'].lower()}",
            f"component:{row['component_slug']}",
            f"increment:{item['number']}",
        ]
        skeleton = marker(row["id"]) + "\n\n# Requirement\n\n" + row["requirement"]
        ensure_issue(row["id"], row["title"], skeleton, labels, milestone_map[row["milestone"]]["number"])

    def issue_link(tracker_id: str, text: str) -> str:
        return f"- [ ] #{issues[tracker_id]['number']} **{tracker_id}** — {text}"

    targets: dict[str, str] = {}
    programme_lines = [
        marker(programme["id"]),
        "",
        "# Public Evidence Observatory MVP v0.3",
        "",
        programme["description"],
        "",
        "## Fixed boundary",
        "",
        *[f"- {item}" for item in programme["constraints"]],
        "",
        "## Delivery sequence",
        "",
    ]
    for item in milestones:
        epic_id = f"PEO-{item['key']}-EPIC"
        gate_id = f"PEO-{item['key']}-GATE"
        programme_lines.append(f"- [ ] #{issues[epic_id]['number']} **{item['key']} — {item['short_title']}**; gate #{issues[gate_id]['number']}")
    programme_lines.extend([
        "",
        "## Programme completion",
        "",
        "Close this epic only when every acceptance-gate issue is closed and the reproducible MVP definition of done has been demonstrated.",
        "",
        "## Source of truth",
        "",
        "- `project-evidence-observatory/MVP_REQUIREMENTS_v0.3.md`",
        "- `project-evidence-observatory/requirements/requirements_catalogue_v0.3.csv`",
        "- `project-evidence-observatory/delivery/github_backlog.json`",
        "",
    ])
    targets[programme["id"]] = "\n".join(programme_lines)

    by_id = {row["id"]: row for row in requirements}
    for item in milestones:
        rows = [row for row in requirements if row["milestone"] == item["key"]]
        epic_id = f"PEO-{item['key']}-EPIC"
        gate_id = f"PEO-{item['key']}-GATE"
        epic_lines = [
            marker(epic_id), "", f"# {item['short_title']}", "", item["description"], "", "## Deliverables", "",
            *[f"- {deliverable}" for deliverable in item["deliverables"]],
            "", "## Traceable requirements", "",
            *[issue_link(row["id"], short_title(row["title"])) for row in rows],
            "", "## Exit gate", "", f"- [ ] #{issues[gate_id]['number']} {item['exit_gate']}",
            "", "## Programme", "", f"Parent programme: #{issues[programme['id']]['number']}", "",
        ]
        targets[epic_id] = "\n".join(epic_lines)
        gate_lines = [
            marker(gate_id), "", f"# Acceptance gate: {item['short_title']}", "", f"**Gate statement:** {item['exit_gate']}",
            "", "## Required evidence", "",
            *[issue_link(row["id"], ("SHOULD: " if row["priority"] == "SHOULD" else "") + row["acceptance_evidence"]) for row in rows],
            "", "## Gate decision", "",
            "- [ ] All MUST requirements are closed with acceptance evidence attached or linked.",
            "- [ ] Any open SHOULD requirement has an explicit deferral decision.",
            "- [ ] The exit-gate statement has been demonstrated in a reproducible run.",
            "- [ ] The last approved release remains intact following any failed test.",
            "", f"Parent epic: #{issues[epic_id]['number']}", "",
        ]
        targets[gate_id] = "\n".join(gate_lines)

    for row in requirements:
        item = next(m for m in milestones if m["key"] == row["milestone"])
        epic_id = f"PEO-{item['key']}-EPIC"
        gate_id = f"PEO-{item['key']}-GATE"
        lines = [
            marker(row["id"]), "", "# Requirement", "", row["requirement"], "", "## Traceability", "",
            f"- **Requirement ID:** `{row['id']}`",
            f"- **Component:** {row['component']}",
            f"- **Priority:** {row['priority']}",
            f"- **Specification section:** {row.get('spec_section') or 'Not specified'}",
            f"- **Increment:** #{issues[epic_id]['number']} ({item['key']} — {item['short_title']})",
            f"- **Acceptance gate:** #{issues[gate_id]['number']}",
            "", "## Dependencies", "",
        ]
        if row.get("depends_on"):
            lines.extend(issue_link(dep, short_title(by_id[dep]["title"])) for dep in row["depends_on"])
        else:
            lines.append("No catalogue dependency. Repository or operator access may still be required.")
        lines.extend([
            "", "## Acceptance evidence", "", f"- [ ] {row['acceptance_evidence']}",
            "", "## Definition of done", "",
            "- [ ] Implementation is merged with tests or reproducible evidence.",
            "- [ ] The acceptance evidence above is attached or linked.",
            "- [ ] Relevant schemas, source definitions and documentation are updated.",
            "- [ ] No bulk public-source payload, credential or private evidence is committed to GitHub.",
            "- [ ] Provenance and version identifiers are preserved in generated outputs.", "",
        ])
        if row.get("blocks"):
            lines.extend(["## Downstream issues", ""])
            lines.extend(f"- Blocks #{issues[child]['number']} **{child}** — {short_title(by_id[child]['title'])}" for child in row["blocks"])
            lines.append("")
        lines.extend([
            "## Source of truth", "",
            "Generated from `project-evidence-observatory/requirements/requirements_catalogue_v0.3.csv`. Amend the catalogue and synchroniser input rather than changing traceability fields only in GitHub.", "",
        ])
        targets[row["id"]] = "\n".join(lines)

    for tracker_id, body in targets.items():
        current = issues[tracker_id]
        if (current.get("body") or "") != body:
            issues[tracker_id] = call("PATCH", base + f"/issues/{current['number']}", {"body": body})
            stats["issues_updated"] += 1

    expected = 1 + 2 * len(milestones) + len(requirements)
    tracked = {programme["id"], *[f"PEO-{m['key']}-EPIC" for m in milestones], *[f"PEO-{m['key']}-GATE" for m in milestones], *ids}
    missing = sorted(tracked - set(issues))
    if missing or len(tracked) != expected:
        raise SystemExit(f"Backlog incomplete: missing={missing}, expected={expected}, tracked={len(tracked)}")
    print(json.dumps({"repository": repository, "managed_issues": expected, **stats}, indent=2))


if __name__ == "__main__":
    main()
