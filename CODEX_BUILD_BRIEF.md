# Codex Build Brief: RPM Observatory Public GitHub Site

## Product goal

Build a public, evidence-led GitHub Pages site that tracks Responsible Project Management (RPM) activity and impact pathways over time. The system must support monthly scans, candidate review, verified records, dashboards, and Gephi exports.

## Non-negotiable design choices

- The public site must distinguish **candidate**, **verified**, **rejected**, **archived** and **needs-review** records.
- A monthly scan must not silently publish new claims. It should open a pull request or create a candidate file for review.
- Each published record must include source URL, source type, date accessed, evidence type, confidence rating and claim type.
- Each impact claim must identify the pathway: reach, adoption, practice change, outcome impact, policy/standards influence, education influence, or research influence.
- The Observatory must export Gephi-compatible node and edge CSVs plus GraphML or GEXF.
- The system must be runnable locally and in GitHub Actions.

## Core entities

- Movement
- Person
- Organisation
- Event
- Publication
- Principle
- Instrument
- Project / Case
- Evidence item
- Outcome claim
- Source
- Scan run
- Candidate record
- Relationship

## Required pages

1. `/` Overview dashboard.
2. `/records/` searchable catalogue.
3. `/pathways/` impact pathways by sector and evidence strength.
4. `/network/` network map plus downloadable Gephi exports.
5. `/timeline/` chronological view of RPM diffusion.
6. `/evidence/` evidence-quality guide and evidence register.
7. `/methods/` methods, inclusion criteria, scan sources and known limitations.
8. `/submit/` contribution instructions using GitHub Issues.

## Required commands

Implement these commands through Python entry points or Makefile targets:

```bash
make install
make validate
make scan
make build-data
make build-site
make export-network
make test
```

## Data pipeline

1. Read `config/source_registry.yml` and `config/search_queries.yml`.
2. Fetch source pages, feeds and optional search API results.
3. Extract candidate mentions.
4. Normalise entities and relationships.
5. Deduplicate against existing records.
6. Score confidence and evidence type.
7. Write candidates to `data/candidates/YYYY-MM.jsonl`.
8. Create a pull request for human review.
9. After approved merge, rebuild verified datasets and public site.

## Acceptance criteria

The implementation is acceptable when:

- `make test` passes locally.
- `make validate` rejects malformed records.
- a manual workflow dispatch can generate a candidate scan file.
- a site build produces `/public/index.html` and data downloads.
- the network export contains nodes and edges with stable IDs.
- all published records have source metadata and status fields.
- the README explains monthly scanning, review and publication.
