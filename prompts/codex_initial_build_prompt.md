# Codex Prompt: Build the RPM Observatory

You are working in a GitHub repository intended to become the public RPM Observatory.

Build the system described in `CODEX_BUILD_BRIEF.md`, `ARCHITECTURE.md`, `DATA_MODEL.md`, `SCANNING_PIPELINE.md`, `SITE_SPEC.md`, `GOVERNANCE_AND_QUALITY.md` and `ACCEPTANCE_TESTS.md`.

Implement a maintainable Python-first static-site pipeline with these targets:

```bash
make install
make validate
make scan
make build-data
make export-network
make build-site
make test
```

Constraints:

- Do not publish candidate records as verified.
- Use deterministic stable IDs.
- Keep all data in version-controlled JSONL/CSV files.
- Create a monthly scan workflow that can run without paid API keys using the curated source registry.
- Allow optional search API use through repository secrets.
- Build Gephi-ready exports.
- Write tests before broad refactors.
- Add documentation for local use, GitHub Pages deployment and review process.

Deliver in a PR with a short summary, test results and any unresolved assumptions.
