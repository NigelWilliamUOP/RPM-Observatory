# GitHub delivery backlog: Public Evidence Observatory v0.3

- Traceable requirements: **87**
- Delivery increments: **11**
- Managed GitHub issues: **110**

## Increment sequence

- **M0 — Repository and control plane**: 20 requirements. Gate: A source definition validates and a synthetic release bundle can be built, verified and loaded without storing bulk source data in GitHub.
- **M1 — Bronze ingestion and provenance**: 11 requirements. Gate: Repeated retrieval is idempotent, unchanged resources are recognised, and a changed resource creates a new immutable version without corrupting the last approved release.
- **M2 — NISTA/GMPP seed corpus**: 8 requirements. Gate: At least 250 project observations are loaded, historic changes and the 1 April 2026 reporting boundary are preserved, and the initial gold sample is reviewable.
- **M3 — Procurement evidence**: 3 requirements. Gate: At least 100 procurement-to-project links have been manually reviewed and meet the target precision, with the pre/post 24 February 2025 regimes preserved.
- **M4 — GOV.UK evidence and AI Passport**: 8 requirements. Gate: Key date, cost and status claims meet extraction thresholds on the gold sample, and every model-assisted result has immutable provenance and a reliability decision before publication.
- **M5 — Geography and planning**: 7 requirements. Gate: One hundred physical projects have validated geography or an explicit insufficient-evidence decision, with no false precision.
- **M6 — Statistical context**: 6 requirements. Gate: At least 12 validated indicators are available for eligible English projects, with release, geography vintage, period, unit and derivation retained.
- **M7 — Coherence Monitor**: 6 requirements. Gate: Material deterministic finding precision meets the agreed threshold on a human-reviewed gold set, and every published finding has exact evidence and transparent comparison logic.
- **M8 — Outside View**: 6 requirements. Gate: One project class has at least 30 defensible comparators for one outcome, or the system produces a documented insufficient-evidence result.
- **M9 — Public Fragility Radar**: 5 requirements. Gate: Evaluation establishes whether any signal dimension adds useful information beyond simple public baselines, with uncertainty and leakage controls reported.
- **M10 — External query pilot**: 7 requirements. Gate: External testers can search, compare and export public evidence without uploading data; performance, provenance, security and release-quality gates pass.

## Component coverage

- Product: 5
- Architecture: 6
- Source registry: 8
- Source health: 1
- Ingestion: 7
- Data model: 6
- Entity resolution: 6
- Geography: 7
- Statistics: 5
- Coherence Monitor: 6
- AI Assurance Passport: 6
- Outside View: 6
- Public Fragility Radar: 5
- User interface: 4
- Security: 4
- Non-functional: 3
- Evaluation: 2

## Synchronisation

`scripts/sync_peo_github_backlog.py` creates or updates labels, milestones, the programme epic, increment epics, acceptance gates and requirement issues. Stable HTML markers make reruns idempotent.
