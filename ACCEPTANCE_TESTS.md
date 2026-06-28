# Acceptance Tests

## Local tests

```bash
make install
make validate
make test
make build-data
make export-network
make build-site
```

## Required test cases

1. Invalid entity type is rejected.
2. Missing source URL is rejected for verified records.
3. Candidate records may be created without reviewer but verified records may not.
4. Duplicate URLs produce one canonical source and multiple relationships where appropriate.
5. Evidence strength 5 requires an outcome claim and at least one source.
6. Network export contains stable node IDs and edge IDs.
7. Public site build completes with verified records only.
8. Monthly scan can run with no search API key using source registry only.
9. Monthly scan writes candidates, not verified records.
10. A manual workflow dispatch works.

## Definition of done

- The repository has a working GitHub Pages deployment.
- Monthly scan opens a review PR or writes candidate records in a review branch.
- No candidate record appears on the public site as verified evidence.
- All generated datasets include timestamp and build provenance.
