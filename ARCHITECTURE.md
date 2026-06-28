# Architecture

## Overview

The RPM Observatory should be a static public site backed by a reproducible data pipeline.

```mermaid
flowchart LR
  A[Source registry] --> B[Monthly scanner]
  C[Optional search API] --> B
  D[GitHub Search API] --> B
  E[Crossref/OpenAlex adapters] --> B
  B --> F[Candidate records JSONL]
  F --> G[Validation and dedupe]
  G --> H[Human review PR]
  H --> I[Verified records]
  I --> J[SQLite/DuckDB build]
  J --> K[Static site pages]
  J --> L[CSV/JSON downloads]
  J --> M[Gephi exports]
  K --> N[GitHub Pages]
```

## Components

### 1. Source registry

`config/source_registry.yml` lists trusted and known sources. Each source has:

- `source_id`
- `name`
- `source_type`
- `url`
- `scan_method`
- `expected_entities`
- `trust_level`
- `notes`

### 2. Scanner

The scanner should support:

- static page fetch
- sitemap discovery
- RSS/Atom feeds
- GitHub search
- Crossref/OpenAlex-style academic metadata adapters
- optional commercial web-search adapter behind repository secrets

### 3. Candidate queue

All new scan hits enter `data/candidates/YYYY-MM.jsonl`. The scanner assigns provisional entity type, relationship type, pathway, confidence and reason.

### 4. Verification layer

Human reviewers promote candidates into `data/verified/*.jsonl`. Reviewers should confirm:

- the source exists;
- the record is about RPM or a clearly related concept;
- the entity and relationship labels are correct;
- the evidence type is not overstated;
- public wording avoids claims not supported by the source.

### 5. Static site

Use a lightweight static generator: MkDocs, Eleventy, Astro, or a plain Python/Jinja generator. A plain Python/Jinja generator is the easiest for Codex and long-term maintenance.

### 6. Network export

Build exports from verified records only:

- `public/downloads/rpm_nodes.csv`
- `public/downloads/rpm_edges.csv`
- `public/downloads/rpm_network.graphml`
- `public/downloads/rpm_network.gexf`

## Data storage choice

Use JSONL for canonical source records and SQLite/DuckDB for derived build artefacts. JSONL is version-control friendly. SQLite/DuckDB supports analytics and dashboard generation.

## Publication rule

The site publishes verified records only. Candidate records may be listed on a methods page as counts, but not as claims.
