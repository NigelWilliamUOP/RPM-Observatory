# RPM Observatory GitHub Site: Codex Build Pack

This pack specifies a public GitHub Pages observatory for tracking the diffusion, adoption and impact of Responsible Project Management (RPM). It is designed for Codex to implement in an existing GitHub repository.

The site should do six things:

1. publish a public, searchable catalogue of RPM people, organisations, events, publications, projects, instruments, principles and evidence items;
2. scan monthly for new candidate records using a transparent source registry and optional search API adapters;
3. separate unverified candidates from verified public records;
4. keep all data in version-controlled files so each change is auditable;
5. export Gephi-ready nodes and edges after each accepted update;
6. display dashboards showing reach, adoption, practice change and verified outcomes.

## Recommended implementation

Use a static site plus a data pipeline:

- **GitHub Pages** for hosting the public site.
- **GitHub Actions** for monthly scanning, validation, site build and deployment.
- **SQLite/DuckDB + CSV/JSONL** for data processing.
- **Markdown/JSON/CSV in-repo data** for transparency and low maintenance.
- **Human review PRs** for new candidate records before publication.

## Build order for Codex

1. Implement the data model and validators.
2. Load seed data from the existing RPM network and instrument pack.
3. Build the monthly scanner.
4. Build the human-review candidate workflow.
5. Build the static site.
6. Add Gephi exports and dashboards.
7. Add tests, documentation and operational checks.

See `CODEX_BUILD_BRIEF.md` for the full instruction set.
