# GitHub Plugin Playbook

Use this playbook when working through the ChatGPT GitHub connector/plugin.

## Repository requirement

The connector can create or update files in an existing repository when given a repository full name such as `owner/repo`. It cannot infer your preferred organisation, repository name, branch policy or Pages settings. Create or identify the repository first, then use this pack.

Suggested repository name:

```text
rpm-observatory
```

Suggested visibility: public.

## First GitHub-plugin task

Ask ChatGPT/Codex to create a new branch if branch creation is available in your environment. If branch creation is not available, create the repository manually and upload this pack, or ask Codex in the repo to implement the pack from a single uploaded zip.

## File upload sequence

Start with:

1. `README.md`
2. `CODEX_BUILD_BRIEF.md`
3. `ARCHITECTURE.md`
4. `DATA_MODEL.md`
5. `SCANNING_PIPELINE.md`
6. `.github/workflows/monthly-scan.yml`
7. `.github/workflows/build-site.yml`
8. `config/source_registry.yml`
9. `data/schema/observatory_record.schema.json`
10. `prompts/codex_initial_build_prompt.md`

Then upload the remaining files.

## Suggested Codex issue title

```text
Build RPM Observatory public GitHub Pages site with monthly scan workflow
```

## Suggested Codex issue body

Use the contents of `prompts/codex_initial_build_prompt.md`.

## Branch protection recommendation

Require pull requests for changes to `data/verified/`, `config/source_registry.yml`, workflow files and publication templates. Automated scans should open PRs rather than push directly to the default branch.
