# Source Traceability for the Technical Design

This pack is aligned with public documentation and impact-evidence lessons.

## GitHub Pages

GitHub Pages is a static-site hosting service that publishes HTML, CSS and JavaScript from a GitHub repository, optionally after a build process. The Observatory uses this because a transparent, public, version-controlled evidence site is sufficient for the first phase.

Source: GitHub Docs, "What is GitHub Pages?"

## GitHub Actions schedule

GitHub Actions supports scheduled workflows using cron syntax. Scheduled workflows run on the default branch, use UTC by default, and can be delayed or dropped under high load, especially at the start of the hour. This is why the proposed schedule uses `37 5 3 * *` rather than `0 5 1 * *`.

Source: GitHub Docs, "Events that trigger workflows: schedule".

## GitHub token and permissions

The workflow should explicitly set least-privilege permissions. It needs `contents: write` to write candidate files or branches, `pull-requests: write` if it opens PRs, and `pages: write`/`id-token: write` for Pages deployment.

Source: GitHub Docs, "Use GITHUB_TOKEN for authentication in workflows".

## GitHub Search API

The GitHub Search API is suitable for discovering RPM mentions in public repositories, but its search endpoints have custom rate limits. It should be used as a narrow source adapter, not as the main web-search strategy.

Source: GitHub Docs, "REST API endpoints for search".

## REF-style impact discipline

The source report supplied for this project shows that strong impact cases connect a research-derived tool or framework to partner adoption, changed practice and corroborated benefits. The Observatory data model therefore distinguishes reach, adoption, practice change and outcome impact.

Source: supplied REF impact lessons report.
