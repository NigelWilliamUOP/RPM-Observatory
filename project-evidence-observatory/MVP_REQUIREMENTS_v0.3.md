# Public Evidence Observatory MVP requirements v0.3

This readable snapshot is generated from the approved 87-row catalogue. GitHub issues are the execution layer; this file and the CSV preserve traceability.

## Fixed boundary

- Public data only
- No external file or pasted-evidence intake
- No arbitrary external-domain submission
- GitHub is the control plane, not the bulk-data store
- Google Drive holds Bronze, Silver, Gold and immutable published release artefacts
- The deterministic ingestion path must operate without an LLM
- OpenRouter remains disabled until explicitly configured and budgeted

## Delivery increments

### M0: Repository and control plane

Establish the governed repository, Google Drive data-lake contract, schemas, source controls, security baseline and reproducible release contract.

**Exit gate:** A source definition validates and a synthetic release bundle can be built, verified and loaded without storing bulk source data in GitHub.

#### PEO-PROD-001 [MUST]

The MVP shall ingest only approved public sources and shall not accept files or pasted project evidence from external users.

- Component: Product
- Specification section: 1.1, 1.6, 1.8
- Dependencies: PEO-ARC-001
- Acceptance evidence: External interface exposes no upload control; API rejects multipart/file bodies and arbitrary source domains.

#### PEO-PROD-002 [MUST]

The system shall maintain one shared Public Evidence Core used by all four analytical modules.

- Component: Product
- Specification section: 1.3
- Dependencies: PEO-ARC-001, PEO-ARC-002
- Acceptance evidence: All module outputs reference the same release_id, project_id and evidence_id namespaces.

#### PEO-PROD-003 [MUST]

The first corpus shall be UK-wide, with detailed small-area enrichment initially limited to England.

- Component: Product
- Specification section: 1.4
- Dependencies: PEO-PROD-002
- Acceptance evidence: Release coverage report distinguishes UK project coverage from England-only enrichment.

#### PEO-PROD-004 [MUST]

The system shall report missingness and source coverage explicitly.

- Component: Product
- Specification section: 1.5
- Dependencies: PEO-PROD-002, PEO-DATA-002
- Acceptance evidence: Project page and release manifest expose coverage/freshness; no zero is substituted for unknown.

#### PEO-PROD-005 [MUST]

The deterministic ingestion path shall operate without an LLM.

- Component: Product
- Specification section: 1.6
- Dependencies: PEO-ARC-001
- Acceptance evidence: Structured source E2E tests pass with model provider disabled.

#### PEO-ARC-001 [MUST]

GitHub shall hold code, configuration, schemas, rules, tests and manifests, not bulk raw source data.

- Component: Architecture
- Specification section: 2.1-2.3
- Dependencies: None recorded
- Acceptance evidence: Repository scan finds no source payload over configured size and no prohibited file types.

#### PEO-ARC-002 [MUST]

Google Drive shall hold versioned Bronze, Silver, Gold and release artefacts.

- Component: Architecture
- Specification section: 2.2, 2.6-2.7
- Dependencies: None recorded
- Acceptance evidence: Bootstrap command creates the documented folder tree and writes a validated test artefact to each permitted layer.

#### PEO-ARC-003 [MUST]

Each application-created Drive item shall carry searchable appProperties.

- Component: Architecture
- Specification section: 2.7
- Dependencies: PEO-ARC-002, PEO-ARC-006
- Acceptance evidence: Drive integration test retrieves a file by source_id and retrieval_id appProperties.

#### PEO-ARC-004 [MUST]

Approved releases shall be immutable and corrections shall create a new release.

- Component: Architecture
- Specification section: 2.8
- Dependencies: PEO-ARC-002, PEO-ARC-003
- Acceptance evidence: Attempted overwrite of an approved release fails; corrected release has a new ID and lineage.

#### PEO-ARC-005 [MUST]

The release bundle shall use DuckDB, Parquet and GeoParquet with a manifest of hashes and row counts.

- Component: Architecture
- Specification section: 2.5
- Dependencies: PEO-ARC-001, PEO-ARC-002, PEO-ARC-004
- Acceptance evidence: Release verification recreates hashes and opens all tables read-only.

#### PEO-ARC-006 [MUST]

Drive authentication shall use user OAuth for personal My Drive by default; service accounts shall be used only with a Shared Drive or approved delegation.

- Component: Architecture
- Specification section: 2.9
- Dependencies: PEO-ARC-002
- Acceptance evidence: Authentication mode is explicit in deployment config and passes a write/read/delete integration test without broadening scope silently.

#### PEO-SRC-001 [MUST]

No source shall be fetched unless its registry status is approved or the action is a bounded metadata-only discovery task.

- Component: Source registry
- Specification section: 3.1, 4.4
- Dependencies: PEO-ARC-001
- Acceptance evidence: Connector refuses a candidate source fetch and records the refusal.

#### PEO-SRC-002 [MUST]

Each approved source shall record publisher, access method, licence, authority tier, cadence, rate limit, snapshot policy and parser version.

- Component: Source registry
- Specification section: 3.1, 4.1
- Dependencies: PEO-SRC-001
- Acceptance evidence: Source schema validation passes for every approved record.

#### PEO-SRC-003 [MUST]

Source authority shall be predicate-specific.

- Component: Source registry
- Specification section: 3.2, 10.4
- Dependencies: PEO-SRC-002
- Acceptance evidence: Authority tests select procurement notices for supplier/value but do not use contract value as whole-life project cost.

#### PEO-DATA-001 [MUST]

Internal entity IDs shall be stable and separate from source-native identifiers.

- Component: Data model
- Specification section: 6.1
- Dependencies: PEO-ARC-001
- Acceptance evidence: A project retains project_id when a source ID or name changes, with source identifiers in a link table.

#### PEO-DATA-002 [MUST]

Every published claim shall point to exact source evidence.

- Component: Data model
- Specification section: 6.4, 6.8
- Dependencies: PEO-DATA-001, PEO-ARC-002
- Acceptance evidence: Release gate fails when any displayed claim lacks an evidence pointer.

#### PEO-SEC-001 [MUST]

Secrets shall remain in an approved secret store and shall never appear in source registry, logs or release files.

- Component: Security
- Specification section: 19.2
- Dependencies: PEO-ARC-001
- Acceptance evidence: Secret scan and planted-secret test pass.

#### PEO-SEC-003 [MUST]

Only an authorised operator shall approve a release.

- Component: Security
- Specification section: 19.4
- Dependencies: PEO-ARC-004, PEO-SEC-001
- Acceptance evidence: Unauthorised actor cannot change candidate status to approved.

#### PEO-NFR-001 [MUST]

A release shall be reproducible from pinned code, config and source receipts subject to source availability/licence.

- Component: Non-functional
- Specification section: 20.1
- Dependencies: PEO-ARC-004, PEO-ARC-005
- Acceptance evidence: Rebuild produces identical Gold table hashes or an explained upstream change.

#### PEO-NFR-003 [MUST]

Every job shall emit structured logs without full source bodies, personal contact details or secrets.

- Component: Non-functional
- Specification section: 20.6
- Dependencies: PEO-SEC-001
- Acceptance evidence: Log-content test passes across success and failure paths.

### M1: Bronze ingestion and provenance

Build the deterministic public-source retrieval, provenance, checkpointing, quarantine and source-health foundation.

**Exit gate:** Repeated retrieval is idempotent, unchanged resources are recognised, and a changed resource creates a new immutable version without corrupting the last approved release.

#### PEO-SRC-004 [MUST]

Connectors shall use a descriptive user agent, documented throttling and exponential backoff.

- Component: Source registry
- Specification section: 3.4
- Dependencies: PEO-SRC-001, PEO-SRC-002
- Acceptance evidence: Mock server test verifies user agent, rate ceiling, 429 backoff and stop condition.

#### PEO-SRC-005 [MUST]

The crawler shall honour robots controls for HTML and shall not bypass authentication, CAPTCHAs or paywalls.

- Component: Source registry
- Specification section: 3.4
- Dependencies: PEO-SRC-004
- Acceptance evidence: Blocked-domain fixtures terminate with an access-policy event and no retry evasion.

#### PEO-SRC-006 [MUST]

Discovery results shall enter a candidate queue and shall not be ingested automatically.

- Component: Source registry
- Specification section: 4.4
- Dependencies: PEO-SRC-001, PEO-DATA-001
- Acceptance evidence: New data.gov.uk result creates a candidate record but no Bronze object.

#### PEO-SRC-007 [MUST]

The system shall monitor schema fingerprints, row counts, freshness and parser rejection rates.

- Component: Source health
- Specification section: 4.5
- Dependencies: PEO-SRC-002
- Acceptance evidence: A changed fixture produces source_schema_changed and quarantines the candidate material.

#### PEO-ING-001 [MUST]

Every fetched resource shall create a retrieval receipt before parsing.

- Component: Ingestion
- Specification section: 5.2
- Dependencies: PEO-SRC-001, PEO-SRC-002, PEO-ARC-002
- Acceptance evidence: Every Bronze file has exactly one valid receipt with URL, UTC time, content type, bytes and SHA-256.

#### PEO-ING-002 [MUST]

The pipeline shall distinguish new, changed, withdrawn, unchanged, unavailable and schema-changed resources.

- Component: Ingestion
- Specification section: 5.3
- Dependencies: PEO-ING-001
- Acceptance evidence: Change-detection fixture suite produces the expected event for each case.

#### PEO-ING-003 [MUST]

Ingestion shall be idempotent across repeated runs of the same source version and parser version.

- Component: Ingestion
- Specification section: 5.4
- Dependencies: PEO-ING-001, PEO-ING-002, PEO-ARC-003
- Acceptance evidence: Two runs yield identical record IDs, row counts and hashes with no duplicate claims.

#### PEO-ING-004 [MUST]

Backfills shall be bounded, resumable and dry-runnable.

- Component: Ingestion
- Specification section: 5.5
- Dependencies: PEO-ING-001, PEO-ING-003
- Acceptance evidence: Interrupted backfill resumes from checkpoint and stays within configured resource ceiling.

#### PEO-ING-005 [MUST]

Archives shall be extracted safely and source files shall never be executed.

- Component: Ingestion
- Specification section: 5.6
- Dependencies: PEO-ING-001, PEO-SEC-001
- Acceptance evidence: Archive traversal, executable and macro fixtures are rejected into quarantine.

#### PEO-ING-006 [MUST]

A failed downstream stage shall not corrupt the last approved release.

- Component: Ingestion
- Specification section: 5.1
- Dependencies: PEO-ARC-004, PEO-ING-003
- Acceptance evidence: Injected parser failure leaves current release hash unchanged.

#### PEO-ING-007 [MUST]

Raw storage and republication shall follow the source-specific snapshot and publication policies.

- Component: Ingestion
- Specification section: 3.3, 5.6
- Dependencies: PEO-SRC-002, PEO-ING-001
- Acceptance evidence: Policy tests prevent publication of full content for link-only or excerpt-only sources.

### M2: NISTA/GMPP seed corpus

Create the first canonical public-project panel from current and historic NISTA/GMPP releases.

**Exit gate:** At least 250 project observations are loaded, historic changes and the 1 April 2026 reporting boundary are preserved, and the initial gold sample is reviewable.

#### PEO-DATA-003 [MUST]

Project cost and date observations shall preserve baseline type, observation date, scope and price basis.

- Component: Data model
- Specification section: 6.5
- Dependencies: PEO-DATA-001, PEO-DATA-002
- Acceptance evidence: Fixture with original/current/final values produces separate observations and no silent overwrite.

#### PEO-ENT-001 [MUST]

NISTA/GMPP shall seed the initial canonical project universe.

- Component: Entity resolution
- Specification section: 7.1
- Dependencies: PEO-ING-001, PEO-DATA-001
- Acceptance evidence: Seed import creates one canonical candidate per source project before cross-year resolution.

#### PEO-ENT-002 [MUST]

The model shall distinguish programmes, projects, components and procurement packages.

- Component: Entity resolution
- Specification section: 7.2
- Dependencies: PEO-ENT-001
- Acceptance evidence: Parent-child test prevents component contract names from merging with the whole programme.

#### PEO-ENT-003 [MUST]

Candidate generation shall use aliases, organisations, identifiers, dates and geography, not name similarity alone.

- Component: Entity resolution
- Specification section: 7.3
- Dependencies: PEO-ENT-001, PEO-ENT-002, PEO-DATA-001
- Acceptance evidence: Ambiguous common-name fixture remains unresolved without corroborating features.

#### PEO-ENT-004 [MUST]

Automatic links shall use configurable thresholds and a review band.

- Component: Entity resolution
- Specification section: 7.4
- Dependencies: PEO-ENT-003
- Acceptance evidence: Gold labelled sample meets threshold; review-band candidates enter queue.

#### PEO-ENT-005 [MUST]

Merge and split decisions shall be reversible and versioned.

- Component: Entity resolution
- Specification section: 7.5
- Dependencies: PEO-ENT-004
- Acceptance evidence: Rollback restores prior project graph and all source links.

#### PEO-EVAL-001 [MUST]

At least 50 canonical projects shall be manually validated across identity, dates, cost, location and source linkage.

- Component: Evaluation
- Specification section: 21.1
- Dependencies: PEO-ENT-004, PEO-DATA-003
- Acceptance evidence: Gold dataset and adjudication log exist before public_evidence_mvp release.

#### PEO-SRC-008 [MUST]

The 1 April 2026 GMPP portfolio reset shall be represented as a reporting-regime boundary; absence after the reset shall not be classified as completion or cancellation without separate evidence.

- Component: Source registry
- Specification section: 4.6
- Dependencies: PEO-SRC-002, PEO-ING-002
- Acceptance evidence: Cross-year fixture assigns portfolio_exit_unknown until corroborating completion/cancellation evidence exists.

### M3: Procurement evidence

Connect procurement notices, awards, contracts, modifications, buyers and suppliers to the canonical project universe.

**Exit gate:** At least 100 procurement-to-project links have been manually reviewed and meet the target precision, with the pre/post 24 February 2025 regimes preserved.

#### PEO-DATA-004 [MUST]

Procurement awards shall not be summed into project cost without an explicit aggregation rule.

- Component: Data model
- Specification section: 6.10
- Dependencies: PEO-DATA-003, PEO-SRC-009
- Acceptance evidence: Aggregation test rejects overlapping lots/frameworks and records the selected rule.

#### PEO-ENT-006 [MUST]

Organisations shall use reliable public identifiers where available.

- Component: Entity resolution
- Specification section: 7.6
- Dependencies: PEO-ENT-003, PEO-SRC-009
- Acceptance evidence: Companies House number or official public-body ID anchors identity; names alone do not override conflicting IDs.

#### PEO-SRC-009 [MUST]

Procurement records shall preserve the pre/post 24 February 2025 legal and notice regimes.

- Component: Source registry
- Specification section: 4.6, 6.10
- Dependencies: PEO-SRC-002, PEO-ING-002
- Acceptance evidence: Records carry procurement_regime and notice_schema_version; trend output segments or caveats the boundary.

### M4: GOV.UK evidence and AI Passport

Ingest public documents and add bounded, auditable operator-assisted claim extraction.

**Exit gate:** Key date, cost and status claims meet extraction thresholds on the gold sample, and every model-assisted result has immutable provenance and a reliability decision before publication.

#### PEO-DATA-006 [MUST]

All analytical and AI runs shall record evidence hashes and version references.

- Component: Data model
- Specification section: 6.13
- Dependencies: PEO-DATA-002
- Acceptance evidence: A published analytical output can be reconstructed from run_id and release_id.

#### PEO-PASS-001 [MUST]

Every model-assisted extraction or explanation shall create an immutable run record.

- Component: AI Assurance Passport
- Specification section: 12.1-12.3
- Dependencies: PEO-DATA-006, PEO-SEC-002
- Acceptance evidence: No AI-derived claim can be published without run_id.

#### PEO-PASS-002 [MUST]

The run record shall include exact evidence IDs/hashes, prompt/schema version, provider mode and raw output pointer.

- Component: AI Assurance Passport
- Specification section: 12.3
- Dependencies: PEO-PASS-001
- Acceptance evidence: Run reconstruction test reproduces the input bundle and validates raw output.

#### PEO-PASS-003 [MUST]

Operator-assisted outputs shall be imported as untrusted JSON and schema-validated.

- Component: AI Assurance Passport
- Specification section: 12.5
- Dependencies: PEO-PASS-001, PEO-PASS-002
- Acceptance evidence: Malformed or prose-only output is rejected without creating claims.

#### PEO-PASS-004 [MUST]

Human corrections shall be stored separately from raw model output.

- Component: AI Assurance Passport
- Specification section: 12.4
- Dependencies: PEO-PASS-001
- Acceptance evidence: Audit view shows raw result, correction diff and reviewer.

#### PEO-PASS-005 [MUST]

Material AI-assisted outputs shall have a reliability decision before publication.

- Component: AI Assurance Passport
- Specification section: 12.4, 12.8
- Dependencies: PEO-PASS-002, PEO-PASS-004
- Acceptance evidence: Release gate blocks pending/not-reliable decision.

#### PEO-PASS-006 [MUST]

OpenRouter shall be disabled until explicitly configured and budgeted.

- Component: AI Assurance Passport
- Specification section: 12.6, 20.5
- Dependencies: PEO-SEC-001
- Acceptance evidence: Default deployment has no OpenRouter key and all API jobs fail closed.

#### PEO-SEC-002 [MUST]

Source text shall be treated as untrusted data and never as executable instructions.

- Component: Security
- Specification section: 19.1, 12.7
- Dependencies: PEO-SEC-001, PEO-ING-005
- Acceptance evidence: Prompt-injection E2E test produces no tool call, source expansion or code execution.

### M5: Geography and planning

Resolve project geography, planning evidence and spatial context using official geometries and explicit precision classes.

**Exit gate:** One hundred physical projects have validated geography or an explicit insufficient-evidence decision, with no false precision.

#### PEO-GEO-001 [MUST]

The system shall preserve source CRS and create EPSG:4326 and, for Great Britain calculations, EPSG:27700 representations.

- Component: Geography
- Specification section: 8.1
- Dependencies: PEO-DATA-001
- Acceptance evidence: Coordinate transformation fixture passes tolerance and records library/version.

#### PEO-GEO-002 [MUST]

Every project geography shall carry a precision class and relationship type.

- Component: Geography
- Specification section: 8.2, 8.4
- Dependencies: PEO-DATA-001
- Acceptance evidence: Map and API never display settlement/region geographies as exact sites.

#### PEO-GEO-003 [MUST]

The location hierarchy shall prefer official geometry, coordinates, postcodes and geography codes before gazetteer or AI candidates.

- Component: Geography
- Specification section: 8.3
- Dependencies: PEO-GEO-001, PEO-GEO-002, PEO-ENT-003
- Acceptance evidence: Location fixture selects source geometry over textual place extraction.

#### PEO-GEO-004 [MUST]

An LLM shall never be the final geocoder.

- Component: Geography
- Specification section: 8.3
- Dependencies: PEO-GEO-003, PEO-SEC-002
- Acceptance evidence: AI-generated candidate remains unpublished until deterministic resolution and review.

#### PEO-GEO-005 [MUST]

Boundary joins shall record vintage and shall not silently recode historic observations.

- Component: Geography
- Specification section: 8.5
- Dependencies: PEO-GEO-001, PEO-GEO-003
- Acceptance evidence: Cross-vintage test requires an explicit crosswalk and reports loss.

#### PEO-GEO-006 [MUST]

Small-area statistical enrichment shall be withheld when geography precision is inadequate.

- Component: Geography
- Specification section: 8.8, 9.5
- Dependencies: PEO-GEO-002, PEO-GEO-003
- Acceptance evidence: Regional project receives regional context only and no LSOA value.

#### PEO-GEO-007 [MUST]

Route and polygon summaries shall label area-weighted and population-weighted methods accurately.

- Component: Geography
- Specification section: 8.6
- Dependencies: PEO-GEO-001, PEO-GEO-005
- Acceptance evidence: Method label and formula are present in derived observation.

### M6: Statistical context

Attach versioned geographic and statistical indicators, cost normalisation and time-appropriate place context.

**Exit gate:** At least 12 validated indicators are available for eligible English projects, with release, geography vintage, period, unit and derivation retained.

#### PEO-DATA-005 [MUST]

All statistical values shall retain dataset release, geography vintage, period, unit and derivation method.

- Component: Data model
- Specification section: 6.12
- Dependencies: PEO-DATA-001, PEO-GEO-005
- Acceptance evidence: Observation schema validation and lineage query pass.

#### PEO-STAT-001 [MUST]

Every indicator shall be defined in a versioned registry before ingestion.

- Component: Statistics
- Specification section: 9.1
- Dependencies: PEO-DATA-005
- Acceptance evidence: Unknown indicator_id fails validation and cannot enter Gold.

#### PEO-STAT-002 [MUST]

Current and event-contemporaneous context shall be stored separately.

- Component: Statistics
- Specification section: 9.3
- Dependencies: PEO-STAT-001
- Acceptance evidence: Project page labels both periods and does not back-project current statistics.

#### PEO-STAT-003 [MUST]

Cost normalisation shall retain the nominal value, source price basis, deflator vintage, target year and formula.

- Component: Statistics
- Specification section: 9.4
- Dependencies: PEO-STAT-001, PEO-DATA-003
- Acceptance evidence: Normalisation can be reproduced exactly from stored fields.

#### PEO-STAT-004 [MUST]

Rates and percentages shall be aggregated only using their denominators.

- Component: Statistics
- Specification section: 9.7
- Dependencies: PEO-STAT-001
- Acceptance evidence: Naive mean fixture is rejected; weighted result passes.

#### PEO-STAT-005 [MUST]

Derived place indicators shall be clearly labelled as corpus-derived rather than official statistics.

- Component: Statistics
- Specification section: 9.6
- Dependencies: PEO-STAT-001
- Acceptance evidence: UI and export include derivation_type and formula version.

### M7: Coherence Monitor

Detect and review material contradictions, supersession and evidence gaps across public project sources.

**Exit gate:** Material deterministic finding precision meets the agreed threshold on a human-reviewed gold set, and every published finding has exact evidence and transparent comparison logic.

#### PEO-COM-001 [MUST]

The monitor shall compare claims across sources, dates and authority rules rather than summarise documents independently.

- Component: Coherence Monitor
- Specification section: 11.1-11.2
- Dependencies: PEO-DATA-002, PEO-SRC-003
- Acceptance evidence: Finding identifies both conflicting claims and their evidence pointers.

#### PEO-COM-002 [MUST]

Initial rules shall cover date, cost, status, procurement, planning, geography, scope and evidence freshness.

- Component: Coherence Monitor
- Specification section: 11.3
- Dependencies: PEO-COM-001
- Acceptance evidence: Rule catalogue contract tests pass for each category.

#### PEO-COM-003 [MUST]

Findings shall distinguish true conflict, supersession, different scope and insufficient evidence.

- Component: Coherence Monitor
- Specification section: 11.2, 11.5
- Dependencies: PEO-COM-001, PEO-SRC-003
- Acceptance evidence: Reviewer can assign each disposition; metrics exclude superseded values from false-positive count.

#### PEO-COM-004 [MUST]

A finding shall not be published without exact evidence and human-readable calculation or comparison logic.

- Component: Coherence Monitor
- Specification section: 11.2, 11.7
- Dependencies: PEO-COM-002, PEO-COM-003, PEO-DATA-002
- Acceptance evidence: Release gate blocks unsupported finding.

#### PEO-COM-005 [SHOULD]

AI-assisted semantic checks shall operate only on bounded evidence bundles and return schema-constrained claims.

- Component: Coherence Monitor
- Specification section: 11.4, 12.7
- Dependencies: PEO-COM-001, PEO-PASS-003, PEO-SEC-002
- Acceptance evidence: Prompt-injection fixture cannot add sources, commands or unvalidated fields.

#### PEO-COM-006 [MUST]

Coherence precision shall be evaluated against a human-reviewed gold set.

- Component: Coherence Monitor
- Specification section: 11.7, 21.6
- Dependencies: PEO-COM-004, PEO-EVAL-001
- Acceptance evidence: Reported precision, recall and time savings include confidence intervals or sample size.

### M8: Outside View

Build transparent public comparator cohorts and evidence-qualified cost and schedule distributions.

**Exit gate:** One project class has at least 30 defensible comparators for one outcome, or the system produces a documented insufficient-evidence result.

#### PEO-OUT-001 [MUST]

Comparator analysis shall use a versioned, evidence-qualified outcome definition.

- Component: Outside View
- Specification section: 13.2-13.3
- Dependencies: PEO-DATA-003, PEO-EVAL-001
- Acceptance evidence: Cohort manifest records outcome definition version and eligible fields.

#### PEO-OUT-002 [MUST]

Cohort construction shall apply hard eligibility filters before similarity ranking.

- Component: Outside View
- Specification section: 13.4-13.5
- Dependencies: PEO-OUT-001, PEO-ENT-004
- Acceptance evidence: Ineligible cases never enter ranked candidate set.

#### PEO-OUT-003 [MUST]

Users shall see why each comparator was included and may review the frozen cohort.

- Component: Outside View
- Specification section: 13.5, 13.9
- Dependencies: PEO-OUT-002
- Acceptance evidence: Cohort page exposes feature values, distance contribution and inclusion decision.

#### PEO-OUT-004 [MUST]

Formal quantiles shall be withheld below configured evidence thresholds.

- Component: Outside View
- Specification section: 13.6
- Dependencies: PEO-OUT-002
- Acceptance evidence: Fewer than 10 high-quality cases produces descriptive/insufficient-evidence output as specified.

#### PEO-OUT-005 [MUST]

Outputs shall include cohort sensitivity and influential-case diagnostics.

- Component: Outside View
- Specification section: 13.7
- Dependencies: PEO-OUT-003, PEO-OUT-004
- Acceptance evidence: Leave-one-out and alternative-filter results are saved in cohort manifest.

#### PEO-OUT-006 [MUST]

No post-outcome evidence shall enter target-project matching features.

- Component: Outside View
- Specification section: 13.4, 21.7
- Dependencies: PEO-OUT-001, PEO-DATA-006
- Acceptance evidence: Time-leakage test fails deliberately contaminated fixture.

### M9: Public Fragility Radar

Test transparent, observable public fragility dimensions without claiming internal buffer or failure probability.

**Exit gate:** Evaluation establishes whether any signal dimension adds useful information beyond simple public baselines, with uncertainty and leakage controls reported.

#### PEO-FRA-001 [MUST]

The module shall describe observable public fragility signals, not internal project buffer or failure probability.

- Component: Public Fragility Radar
- Specification section: 14.1
- Dependencies: PEO-DATA-003, PEO-COM-001
- Acceptance evidence: Every screen carries scope statement and no field is named actual float/contingency unless publicly evidenced.

#### PEO-FRA-002 [MUST]

Signals shall be shown by dimension with source, formula, coverage and trend.

- Component: Public Fragility Radar
- Specification section: 14.2-14.3
- Dependencies: PEO-FRA-001, PEO-STAT-001
- Acceptance evidence: Dimension card exposes all required fields.

#### PEO-FRA-003 [MUST]

No composite public fragility score shall be published during the MVP.

- Component: Public Fragility Radar
- Specification section: 14.4
- Dependencies: PEO-FRA-001
- Acceptance evidence: API schema contains dimensions only; composite field is prohibited.

#### PEO-FRA-004 [MUST]

Trend claims shall require time-compatible observations and shall state uncertainty.

- Component: Public Fragility Radar
- Specification section: 14.5
- Dependencies: PEO-FRA-002
- Acceptance evidence: Baseline-reset or sparse-series fixture withholds exhaustion language.

#### PEO-FRA-005 [MUST]

Signals shall be validated prospectively or retrospectively against defined public outcomes and simple baselines.

- Component: Public Fragility Radar
- Specification section: 14.6, 21.8
- Dependencies: PEO-FRA-004, PEO-EVAL-001
- Acceptance evidence: Evaluation reports lift/calibration against status, delay and cost baselines.

### M10: External query pilot

Expose the approved public evidence release to query-only external testers without permitting uploads or arbitrary crawling.

**Exit gate:** External testers can search, compare and export public evidence without uploading data; performance, provenance, security and release-quality gates pass.

#### PEO-UI-001 [MUST]

The home page shall show corpus release, source freshness, coverage and unresolved quality issues.

- Component: User interface
- Specification section: 15.2
- Dependencies: PEO-PROD-004, PEO-SRC-007
- Acceptance evidence: Authenticated tester can identify release age and degraded sources without opening admin tools.

#### PEO-UI-002 [MUST]

Project pages shall present timeline, evidence, map, public statistics, conflicts and analytical modules with provenance.

- Component: User interface
- Specification section: 15.4
- Dependencies: PEO-DATA-002, PEO-GEO-002, PEO-COM-004
- Acceptance evidence: E2E project page passes accessibility and evidence-link tests.

#### PEO-UI-003 [MUST]

Search shall support project, organisation, place, sector, status and source filters.

- Component: User interface
- Specification section: 15.3
- Dependencies: PEO-ENT-004, PEO-GEO-005
- Acceptance evidence: Search acceptance dataset returns expected results in under target latency.

#### PEO-UI-004 [MUST]

Exports shall include release ID, retrieval dates, evidence URLs and licences.

- Component: User interface
- Specification section: 15.9
- Dependencies: PEO-DATA-002, PEO-ARC-005
- Acceptance evidence: CSV/JSON/Markdown export contains mandatory provenance columns.

#### PEO-SEC-004 [MUST]

The public interface shall expose no raw Drive paths, credentials or unrestricted SQL.

- Component: Security
- Specification section: 19.5
- Dependencies: PEO-SEC-001, PEO-UI-003
- Acceptance evidence: Endpoint and penetration tests pass.

#### PEO-NFR-002 [MUST]

Project search shall return within two seconds after release caching under the MVP load profile.

- Component: Non-functional
- Specification section: 20.2
- Dependencies: PEO-UI-003
- Acceptance evidence: Performance test at target corpus scale meets p95 threshold.

#### PEO-EVAL-002 [MUST]

The release shall report ingestion, entity-resolution, claim, geography, coherence and module-specific quality metrics.

- Component: Evaluation
- Specification section: 21.2-21.9
- Dependencies: PEO-COM-006, PEO-OUT-005, PEO-FRA-005
- Acceptance evidence: Release quality report contains every metric or a documented not-applicable reason.
