# Data Model

## Record status

Allowed status values:

- `candidate`
- `verified`
- `rejected`
- `needs_review`
- `archived`

## Entity types

Allowed entity types:

- `movement`
- `person`
- `organisation`
- `event`
- `publication`
- `principle`
- `instrument`
- `project_case`
- `evidence_item`
- `outcome_claim`
- `source`
- `scan_run`

## Relationship types

Allowed relationship types:

- `authored`
- `co_authored`
- `hosted`
- `attended`
- `sponsored`
- `endorsed`
- `signed_manifesto`
- `adopted`
- `used`
- `trained`
- `translated`
- `cited`
- `referenced`
- `partnered`
- `evidenced_by`
- `changed`
- `produced`
- `influenced_policy`
- `influenced_standard`
- `taught`
- `derived_from`
- `about_principle`

## Impact pathways

Allowed pathway values:

- `reach`
- `adoption`
- `practice_change`
- `outcome_impact`
- `policy_or_standards`
- `education`
- `research`
- `community`
- `commercial`
- `unknown`

## Evidence strength

Use a five-level evidence scale:

| Score | Label | Meaning |
|---:|---|---|
| 0 | none | No public evidence or only unsupported assertion. |
| 1 | trace | Public mention, listing, event page, signatory line or social-media trace. |
| 2 | engagement | Attendance, course participation, webinar, workshop, public presentation. |
| 3 | adoption | Use of RPM tool/principle/artefact in an organisation, course, PMO or project. |
| 4 | practice change | Evidence that RPM changed a project artefact, decision, gate, method or governance routine. |
| 5 | outcome | Corroborated social, environmental, economic, educational, policy or practice outcome. |

## Confidence rating

Use:

- `high`: direct source from adopter/user or verifiable primary source;
- `medium`: credible secondary source or partial primary evidence;
- `low`: weak, ambiguous or generic mention.

## Canonical record fields

```json
{
  "record_id": "rec_000001",
  "status": "verified",
  "title": "APM webinar on Responsible Project Management",
  "summary": "A public webinar introducing RPM concepts to project professionals.",
  "entity_type": "event",
  "date_start": "2020-05-12",
  "date_end": null,
  "location": "online",
  "country": "GB",
  "sector": ["professional_body", "project_management"],
  "principles": ["purpose", "awareness", "stewardship"],
  "pathways": ["reach", "education"],
  "evidence_strength": 2,
  "confidence": "high",
  "source_ids": ["src_apm_2020_webinar"],
  "relationships": [
    {"source": "org_apm", "target": "event_apm_rpm_webinar_2020", "type": "hosted"},
    {"source": "event_apm_rpm_webinar_2020", "target": "principle_stewardship", "type": "about_principle"}
  ],
  "date_accessed": "2026-06-28",
  "reviewer": "",
  "notes": ""
}
```
