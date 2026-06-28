# Codex Issue Prompts

## Issue 1: Data model and validators

Implement JSON schemas and Python validators for Observatory records, candidate records, relationships and sources. Add tests for required fields, allowed values, evidence-strength logic and verified-record source requirements.

## Issue 2: Scanner MVP

Implement source-registry scanning. It should fetch public pages, parse title/date/text, search for RPM query terms, create candidate records and write `data/candidates/YYYY-MM.jsonl`. It must work without any paid search API key.

## Issue 3: Dedupe and classification

Implement URL canonicalisation, DOI detection, title normalisation, source-domain extraction, entity-type classification and confidence scoring.

## Issue 4: Static site

Build the public site pages from verified records only. Include filters, downloads, methods page and evidence-strength explanations.

## Issue 5: Network exports

Generate Gephi-ready node and edge CSV files plus GraphML/GEXF from verified records and relationships.

## Issue 6: GitHub Actions

Implement monthly scan and Pages deployment workflows with least-privilege permissions and manual workflow dispatch.
