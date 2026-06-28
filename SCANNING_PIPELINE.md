# Monthly Scanning Pipeline

## Purpose

The monthly scan should identify new possible RPM activity without turning every search result into an impact claim. It is a discovery system, not an automatic publication system.

## Trigger

Use GitHub Actions on:

```yaml
on:
  workflow_dispatch:
  schedule:
    - cron: '37 5 3 * *'
```

This runs monthly at 05:37 UTC on the third day of the month. The minute value avoids the start of the hour, when scheduled workflows can be delayed or dropped during high load.

## Query groups

### Core exact queries

- `"responsible project management"`
- `"Responsible Project Management" "Manifesto"`
- `"Responsible Project Management" "responsiblepm.com"`
- `"Responsible Project Management" "Karen Thompson"`
- `"Responsible Project Management" "Nigel Williams"`
- `"A Guide to Responsible Project Management"`
- `"De Gruyter Handbook of Responsible Project Management"`

### Principle bundles

- `"Purpose" "Awareness" "Stewardship" "Responsible Project Management"`
- `"Transparency" "Stewardship" "Balance" "Responsible Project Management"`
- `"Uncertainty" "Anticipation" "Creativity" "Responsible Project Management"`

### Pathway queries

- `"responsible project management" webinar`
- `"responsible project management" course`
- `"responsible project management" conference`
- `"responsible project management" case study`
- `"responsible project management" curriculum`
- `"responsible project management" policy`
- `"responsible project management" standards`

## Source adapters

### Curated web adapter

Fetch known official/professional/academic pages and RSS feeds in `config/source_registry.yml`.

### Search API adapter

Optional. Use repository secrets, for example:

- `SEARCH_API_PROVIDER`
- `SEARCH_API_KEY`
- `SEARCH_API_ENDPOINT`

The adapter must write source metadata and query string to candidate records.

### GitHub search adapter

Search GitHub repositories and README files for RPM terms. Use sparingly because GitHub search has separate limits.

### Academic metadata adapter

Search Crossref/OpenAlex-style APIs for publications using exact RPM terms and title variants. Record DOI, title, authors, year, journal/conference, abstract URL and source metadata.

## Candidate scoring

Initial score rules:

- exact `responsiblepm.com` link: confidence `high`, evidence strength 1 or 2;
- event page with named RPM session: confidence `high`, evidence strength 2;
- publication with RPM in title/abstract: confidence `high`, evidence strength 2 or 3;
- signatory or organisational adoption page: confidence `medium` or `high`, evidence strength 1 to 3;
- generic phrase without RPM movement link: confidence `low`, evidence strength 1, status `needs_review`.

## Dedupe strategy

Generate a stable fingerprint from:

```text
normalised_title + source_domain + year + entity_type
```

Also store URL canonicalisation, DOI, event date and organisation names where available.

## Human review

A monthly workflow should:

1. run scanner;
2. validate candidate JSONL;
3. open a PR with candidate changes;
4. include a summary table in the PR body;
5. label the PR `monthly-scan` and `needs-review`.

## Publication

The public site must publish verified records only. Candidate records can be exposed as aggregate counts but should not appear in public claim pages until reviewed.
