# Migration from Existing RPM Evidence and Gephi Packs

The existing RPM Gephi network and Observatory instrument files should be used as seed material, not as final verified Observatory data.

## Seed files included

- `data/seed/rpm_gephi_nodes_seed.csv`
- `data/seed/rpm_gephi_edges_seed.csv`
- `data/seed/06_observatory_data_dictionary.csv`
- `data/seed/07_observatory_relationships.csv`
- `data/seed/05_rpm_maturity_scale.csv`

## Migration task for Codex

Write a one-off migration script:

```bash
python scripts/migrate_seed_network.py
```

It should:

1. convert seed nodes into candidate entity records;
2. convert seed edges into candidate relationships;
3. mark all migrated records as `needs_review` unless the evidence source is already strong enough;
4. preserve original labels and node types;
5. write `data/candidates/seed_migration.jsonl`.

Do not publish seed data as verified without review.
