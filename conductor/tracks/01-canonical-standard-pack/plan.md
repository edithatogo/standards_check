# Plan: Canonical Standard Pack runtime

Status: **implementation complete; hosted integration accepted at the recorded revision**. Implementation: **source implemented**. Evidence: **fixture proven** for the runtime and synthetic fixtures. Hosted runtime acceptance applies to PR #60 revision `bfe2255fda85b891c2f68044676c0b777d92c38c`; exact receipts and historical verification are retained in [evidence.json](evidence.json). PR #83 subsequently promoted the PRISMA checklist to 42 source-reconciled items. That source comparison has its own bounded evidence below; receiving revisions, normalized interpretations, migration parity and external qualification require separate acceptance.

## Phase 1: Contract and rights model

- [x] **T01.001** ([#82](https://github.com/edithatogo/standards_check/issues/82)) Extend the pack schema with verification and item-level rights.
- [x] **T01.002** ([#82](https://github.com/edithatogo/standards_check/issues/82)) Add strict Rust DTOs, portable IDs and stable diagnostics.
- [x] **T01.003** ([#82](https://github.com/edithatogo/standards_check/issues/82)) Enforce verification, source, relationship, rights and evidence invariants.

## Phase 2: Canonicalization and lockfiles

- [x] **T01.004** ([#82](https://github.com/edithatogo/standards_check/issues/82)) Implement integer-only deterministic canonical JSON and SHA-256.
- [x] **T01.005** ([#82](https://github.com/edithatogo/standards_check/issues/82)) Implement bounded recursive pack locks with symlink rejection and mutation checks.
- [x] **T01.006** ([#82](https://github.com/edithatogo/standards_check/issues/82)) Add atomic lock writing and deterministic lock verification.

## Phase 3: Reference pack and interfaces

- [x] **T01.007** ([#82](https://github.com/edithatogo/standards_check/issues/82)) Migrate the original 27-item PRISMA 2020 corpus into a rights-aware provisional pack (historical PR #60 state; superseded by the 42-item pack in PR #83).
- [x] **T01.008** ([#82](https://github.com/edithatogo/standards_check/issues/82)) Add source manifest, CSL citation and conservative verification status.
- [x] **T01.009** ([#82](https://github.com/edithatogo/standards_check/issues/82)) Add text/JSON CLI operations and deterministic pack-validation scripts.

## Phase 4: Evidence and review

- [x] **T01.010** ([#82](https://github.com/edithatogo/standards_check/issues/82)) Add unit, property, lock, CLI and schema tests.
- [x] **T01.011** ([#82](https://github.com/edithatogo/standards_check/issues/82)) Generate and commit the dependency lock and PRISMA content lock in CI.
- [x] **T01.012** ([#82](https://github.com/edithatogo/standards_check/issues/82)) Obtain passing Linux lint/test, cross-platform test and pack-drift receipts for the recorded original head.
- [x] **T01.013** ([#82](https://github.com/edithatogo/standards_check/issues/82)) Review automated PR findings and implement bounded-read, checked-arithmetic, required-field, URI and portable-path corrections.
- [x] **T01.014** ([#82](https://github.com/edithatogo/standards_check/issues/82)) Add regression tests for pack/lock input limits and atomic temporary-file ownership.
- [x] **T01.015** ([#82](https://github.com/edithatogo/standards_check/issues/82)) Add an RFC 6901 regression test while retaining the correct tilde-before-slash escape order.
- [x] **T01.016** ([#82](https://github.com/edithatogo/standards_check/issues/82)) Remove all one-use transfer and review workflows from the branch.

## Integration and remaining evidence gates

- [x] **T01.017** ([#82](https://github.com/edithatogo/standards_check/issues/82)) Merge foundation PR #59 into main as `a8bfec446d219b770e76a23b44d1f08d9e00465d`.
- [x] **T01.018** ([#82](https://github.com/edithatogo/standards_check/issues/82)) Retarget PR #60 from the former foundation branch to `main`.
- [x] **T01.019** ([#82](https://github.com/edithatogo/standards_check/issues/82)) Reconcile the repaired runtime with current-main legacy, dependency and workflow changes.
- [x] **T01.020** ([#82](https://github.com/edithatogo/standards_check/issues/82)) Record passing hosted checks at `bfe2255fda85b891c2f68044676c0b777d92c38c`, including Linux, macOS and Windows.
- [x] **T01.021** ([#82](https://github.com/edithatogo/standards_check/issues/82)) Reconcile all 42 PRISMA checklist texts to the retained official PDF, with source identity, item numbers, page anchors and item-specific receipts.
- [ ] **T01.022** ([#82](https://github.com/edithatogo/standards_check/issues/82)) Complete independent review of normalized interpretations and evidence expectations; retain broader legacy-corpus rights and later external/publication acceptance separately.
- [ ] **T01.023** ([#82](https://github.com/edithatogo/standards_check/issues/82)) Complete migration parity and independent methodological/usability/accessibility qualification.

Hosted integration acceptance is recorded for the exact revision above; it does not transfer
automatically to later changes. Checklist transcription, rights, migration parity, independent
methodological/accessibility qualification and publication have separate evidence scopes.

## PRISMA source and rights review, 19 November 2026

The initial [source and rights evidence assessment](../../prisma2020-source-rights-20261119.md) documented the official CC BY 4.0 checklist licence and correctly retained the then-27-item pack as unverified. It describes the state before PR #83, not the current pack.

## Receiving review, 20 November 2026

PR #83 merged as `da7e780dad139980cadfc40fb0fec44d90f6af50` with 42 items, `source_reconciled` status and a regenerated lock. The retained 67,506-byte official PDF has SHA-256 `2eedbd5452741f9615307a0bce21a8198c0597ce2a0a8a0fd7e140d64b08c625`. All 42 current texts match its complete numbered rows after Unicode NFKC and whitespace normalization.

The [receiving review](../../prisma2020-receiving-review-20261120.md) records the integration regressions and bounded repair: preserve the historical 27-item migration input, update current-pack test expectations while retaining unverified-fixture coverage, and bind both ledger and live pack to complete numbered PDF rows. Source reconciliation does not establish correctness of normalized interpretations, migration semantic parity, external methodological validity, accessibility or publication acceptance.

## Phase 5: Automated triangulated source reconciliation (incremental, planned)

Own this work in Track 01; Track 03 owns legacy repair/migration ([#95](https://github.com/edithatogo/standards_check/issues/95)); Track 05 owns independent qualification. [#111](https://github.com/edithatogo/standards_check/issues/111) owns source discovery/acquisition, [#82](https://github.com/edithatogo/standards_check/issues/82) owns PRISMA interpretation. Preserve the accepted runtime's status: this is additional **source preparation and assurance**, not a change to the production checklist runtime or a claim of external validation.

The [local original text triage](../../source-reconciliation/legacy-source-text-triage-20261124.md) and [authoritative article-table PR #132](https://github.com/edithatogo/standards_check/pull/132) are complementary: reuse their source selection, parsers and receipts; do not duplicate acquisition or build a second importer. PR #132 has merged at `739d9ed4b7a4f7879e7932131cc9dc4e828be110`; the retained 82-row candidate ledger passed the receiving-main Canonical Standard Pack offline comparison at `a60dce3670f77391b1ee85dae40392f5e52aff27` ([run 45290073823](https://github.com/edithatogo/standards_check/actions/runs/45290073823)). This is not a fresh live acquisition, complete source-side hierarchy qualification or four new admitted packs.

### Ordered deliverables and stop rules

- [x] **T01.024** ([#111](https://github.com/edithatogo/standards_check/issues/111)) **T01.5a — lexical diagnostic baseline.** Extend the existing local probe with item-by-item outcomes, stable legacy ordinals, fingerprint-only evidence, token-bounded lexical comparison and a separate punctuation/case-preserving normalized comparison. Distinguish short, absent, ambiguous/repeated and present phrases; retain aggregate metrics and the unconditional zero-admission boundary. Synthetic tests must cover substring false positives, punctuation/negation changes, duplicates, short items and no source-text leakage. Reuse the current Python coverage artifact, no new dependencies. Bounded implementation merged in [#134](https://github.com/edithatogo/standards_check/pull/134) at `43f95026989eb32363d2bcfcf3c71f3dfbae8092`; no semantic or source-admission claim. Receiving-main and corpus-wide evidence remain separate.
- [ ] **T01.025** ([#111](https://github.com/edithatogo/standards_check/issues/111)) **T01.5b — structure before semantics.** Prefer primary JATS/XML/HTML tables, then CSV/DOCX tables, then digital PDF. Reuse the existing article-table parser and PRISMA numbered-row comparator; require exact edition, source hash, printed IDs, complete rows, order, hierarchy, subitems and page/table/span anchors. Independently extract from source before consulting legacy text. Never treat a legacy count or heading as an oracle. Compare full text, with a documented fidelity normalization distinct from tolerant search. Missing/duplicate/reordered rows or ambiguous anchors remain held; no cross-edition substitution. Legacy-side bounded extraction merged [#135](https://github.com/edithatogo/standards_check/pull/135) at `f3740d54b89c32b1b750f641bfca307f604f204d`; shared reader integration and live XML structural receipts merged in [#132](https://github.com/edithatogo/standards_check/pull/132) at `739d9ed4b7a4f7879e7932131cc9dc4e828be110`; exact-head authoritative table and patch coverage passed, receiving and independent hierarchy qualification remain separate. Keep this stage open for independent source-side hierarchy/subitems, supported-format coverage, and live pinned replay; do not treat flat snapshots as complete structure. Bounded DOCX/CSV/XLSX extraction merged in [#136](https://github.com/edithatogo/standards_check/pull/136) at `963121b9e536adce604e53d4352a871be24ad5b1`, including the reviewed XLSX expansion and formula-row repairs, explicit unverified EcoEvo archive cohort and exact fingerprint-to-anchor diagnostics; see the [local triage evidence](../../source-reconciliation/legacy-source-text-triage-20261124.md). Qualify on actual bytes before advancing. The bounded static HTML table reader merged in [#137](https://github.com/edithatogo/standards_check/pull/137) at `a60dce3670f77391b1ee85dae40392f5e52aff27`. Source HTML corpus qualification remains open. The EcoEvo cross-format benchmark merged in [#138](https://github.com/edithatogo/standards_check/pull/138) at `04dce6c931ac95af21123e77c4b075f1e703b9ad`; retained CSV/DOCX/XLSX candidate evidence is recorded in [the benchmark receipt](../../source-reconciliation/ecoevo-format-benchmark-20261124.md). Independent official-byte/PDF-row qualification remains open.
- [ ] **T01.026** ([#111](https://github.com/edithatogo/standards_check/issues/111)) **T01.5c — independent parser benchmark.** Compare existing pdfplumber and already-used pdftotext (Poppler) first, preferably independent official representations of one edition. Measure layout/row failures before evaluating additional Rust parsers or bounded OCR for scanned files. A second parser consuming the same flawed intermediate text is not independent evidence. Preserve source bytes, parser versions and anchors; no OCR-only certification.
- [ ] **T01.027** ([#158](https://github.com/edithatogo/standards_check/issues/158)) **T01.5d — classical NLP comparator.** Begin with regex, token-boundary matching and stdlib difflib on aligned rows. Test clause segmentation, negation, modality, applicability, quantifiers, conjunction/disjunction, temporal conditions and argument preservation. Only if residual errors justify it, benchmark spaCy Matcher/DependencyMatcher as an offline reference, then Rust regex, unicode-segmentation, sentencex or other maintained Rust equivalents as needed. Do not port working Python solely for language uniformity or link NLP into `standardflow-core`.
  [PR #154](https://github.com/edithatogo/standards_check/pull/154) is the opt-in field-level reference; see [classical NLP evidence](classical-linguistic-nlp-20261124.md). Observed v1 recall 70.83% to 91.67% with dependency parsing, but precision 89.47% to 57.89%; all 14 added false fields were role alerts. Bounded v2 role/scope repair is a development iteration, not independent qualification. [PR #155](https://github.com/edithatogo/standards_check/pull/155) separately owns NLI and blinded model-agent adjudication; do not duplicate its pipeline. Keep the existing #150 projection marker baseline and zero-admission boundary.
- [ ] **T01.028** ([#158](https://github.com/edithatogo/standards_check/issues/158)) **T01.5e — statistical alignment and NLI.** Test lightweight cross-encoder NLI (e.g. MiniLM) on source/candidate pairs in both directions, with optional in-memory retrieval only if exact IDs/lexical alignment fail. Entailment both ways is a signal, not proof; one-way entailment, contradiction and neutrality are separate diagnostics. Evaluate Rust ort/tokenizers versus existing Python reference inference only when the measured benefit warrants a runtime dependency. No vector database.
- [ ] **T01.029** ([#158](https://github.com/edithatogo/standards_check/issues/158)) **T01.5f — decision and tiny-model experiment (conditional).** If residual errors merit it, compare a source-span/typed-output decision model (verify actual Liquid AI model ID, weights, licence, runtime and capabilities before pinning; d1-2B is a candidate) and a tiny generative comparator (LFM2.5-230M or comparable). Test classification, source-span extraction, conditionality and layout localisation only where relevant. No unreviewed remote model code or automatic weight download in ordinary CI.
- [ ] **T01.030** ([#158](https://github.com/edithatogo/standards_check/issues/158)) **T01.5g — small model escalation (conditional).** Benchmark one additional small model (e.g. Qwen 0.8B-class or LFM 1–2B-class, exact model to be qualified) only when previous layers leave material errors. Constrained schema/grammar output via an existing compatible runtime such as llama.cpp; independently check all fields against original spans. No custom inference engine, multi-agent orchestration, service, vector index or fine-tuning infrastructure absent measured need.
- [ ] **T01.031** ([#111](https://github.com/edithatogo/standards_check/issues/111)) **T01.5h — unattended reconciliation and admission.** Escalate at item/field level; independently sample apparently successful cases to detect correlated false acceptance. Keep unresolved cases held with explicit reasons. Run deterministically offline after explicit pinned acquisition; candidate pack validation, rights, interpretation, external methodological approval and publication remain distinct gates. No automatic promotion from parser/model agreement.

### Independent benchmark and evidence

See [cross-family format benchmark](cross-family-format-benchmark.md) for the
edition-scoped extension. Retain qualified EcoEvo dialect and independent PDF geometry;
other unsupported formats and unknown denominators remain held.

Use the accepted 42-item PRISMA primary-source comparator as a bounded positive control, not ground truth for normalized interpretation; the historical 27-item migration and ten STARD-copy rejections as independent structural/negative controls. Use PRISMA-EcoEvo PDF/CSV discrepancies as unlabelled diagnostics, and qualify selected independent guideline editions as they become available. Add synthetic single-change negatives (missing negation/condition/subitem, wrong item binding, duplicates/reorder, modality, numeric quantifier, AND/OR). Split development/test by guideline family and edition, not individual sentences; no validation against unqualified legacy arrays.

Measure item/subitem precision/recall/completeness, exact anchored text fidelity, false acceptance among accepted cases, abstention/coverage, semantic discrepancy detection, time and peak memory; use risk–coverage curves and calibration metrics for probabilistic methods. Report paired incremental improvement and uncertainty on held-out data; do not set an arbitrary confidence cutoff or equate zero observed errors with zero risk. Retain a new method only if it improves error detection or coverage at an acceptable resource cost without weakening required gates. Thresholds must be justified and pinned before the held-out run.

Use existing revision-bound CI artifacts and contracts: source/edition, byte hashes, extractor and normalization identity/version, item/anchor or explicit missing-anchor status, field-level findings, exact tool/model/tokenizer/runtime/prompt/quantization pins when applicable, test split, run configuration and limitations. Rights-unclear text stays out of public artifacts; use hashes, offsets and diagnostics. No new evidence service, schema framework or model runtime until a specific measured requirement exists. Routine CI remains offline and model-free; experimental qualification runs separately with explicitly acquired/pinned assets. Roll back each additive comparator independently; no change to canonical pack or user progress.

**Ponytail stop rule:** implement the first deterministic slice, test and merge it before adding more machinery. Reassess the residual errors, already-installed tools and maintenance burden at each boundary. Skip or reorder experimental stages when evidence supports it; record why. All unchecked stages are planned, not implemented or qualified.

### T01.5b/h — catalogue-wide acquisition batch (24 November 2026)

**Decision:** run the published EQUATOR catalogue as one logical census, rather
than requiring a separate investigation or GitHub issue for every record.
Use deduplicated bounded provider requests, stable source IDs, explicit
failure/abstention outcomes and existing source readers. The census is not
a declaration that every listed resource is an applicable, rights-cleared
reporting checklist.

- Producer ownership and coverage remain in [#111](https://github.com/edithatogo/standards_check/issues/111).
  [#139](https://github.com/edithatogo/standards_check/pull/139) is the
  candidate implementation for catalogue-wide exact DOI/PMID resolution and
  OA XML leads using Europe PMC, plus acquisition of six selected primary
  statement articles. Do not mark this candidate merged or its census
  successful until the hosted artifact and exact receiving commit are observed.
- The priority manifest selects ARRIVE 2.0 (21 main rows, nested lettered
  components held), CONSORT 2025 (42 printed rows), SPIRIT 2025 (53), STARD
  2015 (34), TRIPOD+AI 2024 (52), and STROBE 2007 (separate source table and
  study-design artifacts requiring identification). These are independent
  source expectations, **not observed successful extraction counts**.
  [#120](https://github.com/edithatogo/standards_check/issues/120) retains
  CONSORT/SPIRIT diagram and source rights boundaries; the existing
  [#121](https://github.com/edithatogo/standards_check/pull/121) is a separate
  metadata/synthetic diagram lane. Keep TRIPOD 2015 separate from 2024.
- Preserve all catalogue rows, even where identifiers are absent, malformed,
  ambiguous, conflicting or lookup is incomplete. Deduplicate repeated
  publications before source acquisition. Record coverage and the distinct
  counts of metadata candidates, actual downloaded sources, supported source
  structure, independently reconciled rows, held rows and admitted packs.
- After inspecting the census, run eligible OA acquisitions as one explicitly
  scoped, bounded batch (using the provider's supported access routes). Reuse
  the existing JATS/HTML/DOCX/CSV/XLSX/PDF extraction layers; avoid a new
  crawler, arbitrary download URLs, or reprocessing unchanged verified bytes.
  Resume unresolved work by source identity rather than starting over.
  Keep a separate ledger for source identity, licence, edition, item/row
  fingerprints, full subitem/condition/applicability and cross-format evidence.
- Full-catalogue processing is a census of observable extraction outcomes, not
  statistical proof of semantic accuracy. The existing 82-row and 42-row
  reference cohorts are bounded regression controls, not a random sample of
  the catalogue. Independently evaluate error modes and false acceptance on
  held-out families/formats before promoting a new parser or automated decision
  rule. Do not automatically admit a pack from a successful metadata lookup,
  an OA flag, matching counts, parser agreement or similarity.
- Receiving-main pack workflow passed offline on the stated revision; its
  separate Assurance run [45290073575](https://github.com/edithatogo/standards_check/actions/runs/45290073575)
  failed preparing the Python job's locked Rust CLI (unsupported metadata
  version in the existing installation). This remains an operations/Track 05
  qualification issue, not source-table failure or proof that main is fully green.

**Disposition:** T01.5b, T01.5c and T01.5h remain open for actual acquisition,
independent structure/comparison, rights, semantics and admission. Keep
T01.5d–g conditional on measured residual errors. No new model or service
is required for the census.

### Trial-reporting edition metadata and synthetic examples

[#121](https://github.com/edithatogo/standards_check/pull/121) corrects CONSORT/SPIRIT publication metadata and identifies TRIPOD+AI 2024 separately from 2015. Trial-reporting source entries and synthetic examples remain unqualified; no Canonical Pack, checklist rights, source-byte or methodological claim follows. Continue exact-edition acquisition and item/subitem reconciliation under [#120](https://github.com/edithatogo/standards_check/issues/120), retaining #95/#82 holds and the [guideline admission checklist](../../../CONTENT_POPULATION_WORKFLOW.md). The earlier 719-record catalogue is historical; current survey evidence remains in the Phase 5 record.

### T01.5c/d/h and analytical projections — implementation increment

See [requirements and design](source-reconciliation-design.md) for the MoSCoW
acceptance criteria, Mermaid dataflow and disposition model. The candidate
implementation adds whole-row independent Poppler layout comparison, rule-based
linguistic discrepancy diagnostics, an offline review queue with deterministic
sampling, and typed Parquet projections from pinned sources and canonical packs.
Keep T01.5c/d/h open for actual corpus replay, independent held-out error
measurement, receiving CI and resumed live acquisition (#142). No NLI or model
runtime is required. Existing runtime status is unchanged. Refs #111/#95/#82;
Track 05 independent qualification and Track 04 consumer handoff remain separate.

### Independent EcoEvo geometry follow-up

See [EcoEvo geometric reconstruction](ecoevo-pdf-geometry.md); independent native vector and Poppler raster/word geometry replaces one-line header assumption. Closed-band and page-tail qualification, actual 89-item replay and pairwise comparison required. Source/rights gates remain held.


## 24 November — programme of deterministic source resilience

- [x] **T01.032** ([#111](https://github.com/edithatogo/standards_check/issues/111)) Inspect both historical EQUATOR source receipts at upstream revision
  `d74413b15d266334067e1e5c104957601be3ba6c`. First run: 305 identity successes;
  later run: 57 non-overlapping successes, 586 incomplete, 77 missing identifiers.
  No successful full-text acquisition among the later six priority candidates.
- [x] **T01.033** ([#111](https://github.com/edithatogo/standards_check/issues/111)) Qualify the bounded OA inventory and historical-receipt resume (#142), with separate verified current/historical artifacts and receiving-main run 45407700732.
  Historical 362 identity observations are candidate evidence, not a new
  successful receiving run. Changed or conflicting identities remain held.
- [ ] **T01.034** ([#111](https://github.com/edithatogo/standards_check/issues/111)) Qualify the weekly automated acquisition retrospective, fresh-dispatch
  drift comparison, shared XML boundary and 512-case seeded mutation regression.
- [ ] **T01.035** ([#111](https://github.com/edithatogo/standards_check/issues/111)) Configure an authorized PMC ID-converter contact, then verify new provider
  observations. Keep title/author matching and ORCID optional disambiguators;
  registry agreement is not checklist semantic or rights verification.
- [ ] **T01.036** ([#95](https://github.com/edithatogo/standards_check/issues/95), [#111](https://github.com/edithatogo/standards_check/issues/111)) Resolve remaining #111 and #95 source and item-level rights/anchor gates
  before any canonical pack promotion. Preserve #82 independent review gates.

### Versioned acquisition evidence handoff

See [EQUATOR analytical snapshot](equator-analytical-snapshot.md). Reuses #142 scheduled source and retrospective evidence with a strict versioned Parquet export; separate canonical projections and Searchright #843. Historical receipt replay and live receiving evidence remain distinct. No promotion.


### Receiving-main acquisition reconciliation

The #142 candidate retains prior receipt and current live projection observations (artifacts 14918300555 and 14916344312) and the Searchright #851 historical consumer canary. Reconcile hardened source XML ingress with the already-merged #154 opt-in linguistic reconciliation; neither implementation is overwritten. Retain discovery-only identity conflicts, acquisition rights and held candidate statuses, and validate item-count, fingerprint and anchor conservation. No new source authority, rights or canonical pack promotion. Hosted current-base tests and live/replay evidence required before merge.


## Phase 6: Versioned representation and directory assurance

Scope: #158 research programme, #111 directory/source work, #118 technical-specification engagement,
#82/#95 interpretation/rights, and Track 05 empirical publication qualification.
The bounded runtime is complete; the broader representation programme is in progress.

- [x] **T01.037** ([#164](https://github.com/edithatogo/standards_check/issues/164)) Preserve RGI-01–14 in immutable draft profile 0.1.0, with distinct pack/schema,
  guideline-edition, model and profile versions; explicit directional relation semantics.
- [x] **T01.038** ([#164](https://github.com/edithatogo/standards_check/issues/164)) Implement profile digest/contract-pin checks, an append-only baseline comparison,
  and separate hash-bound approval records. No specification has been approved.
- [x] **T01.039** ([#111](https://github.com/edithatogo/standards_check/issues/111)) Integrate #142 after seven exact-head protected checks and actual current/historical
  artifact inspection; reuse its four-table directory projection and existing writer.
- [x] **T01.040** ([#111](https://github.com/edithatogo/standards_check/issues/111)) Observe all seven #142 receiving-main checks; merge #153 after current-base checks
  and retain strict/layout-normalized differences and all fourteen-family holds.
- [x] **T01.041** ([#31](https://github.com/edithatogo/standards_check/issues/31)) Observe #153 and #160 on receiving revisions e2797940 and 82e4a1ef; all seven protected checks passed, with successful native Pages deployment at 82e4a1ef.
- [x] **T01.042** ([#158](https://github.com/edithatogo/standards_check/issues/158)) Define d1-2B as a conditional complementary-evidence experiment; standalone
  superiority is not required. Predeclare useful gain, harmful changes and review budget.
- [ ] **T01.043** ([#158](https://github.com/edithatogo/standards_check/issues/158)) Freeze untouched family strata and thresholds, qualify the existing #155 benchmark,
  then run the isolated d1-2B experiment if source/model/runtime prerequisites pass.
- [ ] **T01.044** ([#161](https://github.com/edithatogo/standards_check/issues/161)) Validate implementation-neutral conformance with a real downstream consumer;
  technical approval, item-level admission and EQUATOR feedback remain distinct.

[Current evidence and sequence](representation-programme-20261124.md) is the
single receipt for this increment. No additional crawler, exporter, database or
production model is introduced.

## Data conservation and external review

- [ ] **T01.045** ([#149](https://github.com/edithatogo/standards_check/issues/149)) Complete the analytical-projection acceptance and consumer conservation obligations, preserving the existing four-table producer and disposing of competing proposals explicitly.
- [x] **T01.046** ([#118](https://github.com/edithatogo/standards_check/issues/118)) Post the versioned profile and optional reference implementation to EQUATOR; upstream `equator-website#14` was read back after the authorized browser submission.
- [ ] **T01.047** ([#118](https://github.com/edithatogo/standards_check/issues/118)) Record actual EQUATOR feedback and version any resulting normative amendment; delivery is not endorsement.
- [ ] **T01.048** ([#162](https://github.com/edithatogo/standards_check/issues/162)) Prepare and qualify a selective metadata/evidence dataset release with separate source rights and export permission.

## Multi-checklist composition and requirement mapping

- [ ] **T01.049** ([#82](https://github.com/edithatogo/standards_check/issues/82), [#149](https://github.com/edithatogo/standards_check/issues/149)) Qualify the bounded identity-conserving union and sparse cross-pack candidate preview. No similarity-based deletion.
- [ ] **T01.050** ([#158](https://github.com/edithatogo/standards_check/issues/158)) Freeze and compare statistical retrieval with one qualified embedding challenger; separate retrieval utility from directional equivalence evidence, retain all failures.
- [ ] **T01.051** ([#82](https://github.com/edithatogo/standards_check/issues/82), [#149](https://github.com/edithatogo/standards_check/issues/149)) Qualify reviewed equivalence display groups, applicability-aware implication, conflict and graph projections with original identities conserved.

See [composition and requirement graph design](../../../docs/architecture/CHECKLIST_COMPOSITION.md). The first bounded preview does not authorize merging distinct semantic obligations or admitting new packs.

Composition follow-up (26 November): word and character TF-IDF comparison and optional conservative local display partition; see [composition design and synthetic development receipt](../../../docs/architecture/CHECKLIST_COMPOSITION.md). T01.049–051 remain open for independent real-source, applicability and reviewed-relation qualification. T04.007–008 remain open for pinned consumer evidence. No automatic semantic merge.

## Ontology coverage, network analysis and prospective validation

- [ ] **T01.052** ([#95](https://github.com/edithatogo/standards_check/issues/95), [#111](https://github.com/edithatogo/standards_check/issues/111)) Freeze multiple qualified guideline families and ontology releases (MeSH, OBI, STATO first), eligible concept/scope universe, reference and source rights for E4-E6.
- [ ] **T01.053** ([#82](https://github.com/edithatogo/standards_check/issues/82), [#149](https://github.com/edithatogo/standards_check/issues/149), [#158](https://github.com/edithatogo/standards_check/issues/158)) Produce validated graph, vector, concept mapping, citation/co-citation and gap-audit tables with explicit denominators, sensitivity and matched figures (E4-E7).

The [follow-up protocol](../../../docs/research/composition-graph-protocol.v0.1.0.md) and [analytical contract](../../../contracts/analysis/requirement-graph.v0.1.0.json) define the planned output and workflow registry. Existing T01.049-051 remain open for independent scientific evidence; the merged #171 candidate is only a bounded synthetic implementation (684 tests, 91.21% combined Python coverage on its qualified head). No empirical gap or relation admission.

The [independent-family acquisition batch](../../source-reconciliation/independent-family-intake-20261126.md) uses existing priority survey and retrospective evidence with explicit publisher co-publications. T01.052 remains open for source and rights qualification, family-disjoint sampling and independent review; no new canonical or benchmark admission.

### Five-class blinded adjudication and comparator qualification

See [semantic reconciliation qualification](semantic-reconciliation-qualification.md). T01.5d/e: retain the prior synthetic and first blinded receipt; improve insufficient agreement using numbered evidence spans and stronger separately pinned model-agent processes, freeze a family-disjoint five-class controlled benchmark from actual pinned source rows and separate natural candidate pairs. T01.5f/g: one additional NLI comparator only on a predeclared material baseline deficit against independent formal controls or qualified agent consensus. No automatic admission; insufficient consensus stays held. No human labelling or adjudication in this benchmark.

Witness-v2 scientific gate failed (artifact 14924523529); experimental DeBERTa 29/30 vs MiniLM 16/30 on formal controls. Condition-v3 bounded follow-up preserves the scientific threshold and natural-pair hold. See the semantic qualification receipt.

26 November integration hold (#155): prior Assurance run 45626930697 failed maintained Ruff (95 violations) and combined Python coverage (85.86%, 7987/9302 versus 90.5% floor). The semantic scripts remain in the maintained coverage denominator. Current-base deterministic checks must qualify before explicitly authorizing the separate model experiments. Original reference failure and thresholds are unchanged. Legacy experiment labels describe B relative to A; RGI-06 describes A relative to B. Preserve historical receipts, and implement a tested, explicit direction adapter/version before downstream graph use. No source or semantic admission.

26 November assurance increment (#155): merge receiving main `341f5388` without overwriting
the composition, ontology or independent-family intake work. Prior run
[45637024692](https://github.com/edithatogo/standards_check/actions/runs/45637024692)
failed maintained lint (95 diagnostics) and combined Python coverage (86.28%, floor 90.5%).
Apply the pinned Ruff repair from [45751013372](https://github.com/edithatogo/standards_check/actions/runs/45751013372);
all four resulting blob prefixes matched the diagnostic, and its temporary workflow was removed.
Add offline behavioral tests and the explicit direction adapter; six isolated direction tests
passed against the extracted relation implementation, with full hosted verification outstanding.
Keep T01.028–030 and T01.043 open: condition-v3 still fails scientific qualification, and the
new independent-family intake remains held. Do not treat repeat controls or related CONSORT/SPIRIT
editions as independent confirmatory families. No model execution, auto-merge, or admission.

26 November review handoff (#155): all seven required workflow groups passed on head
`2779f19`, with [Assurance 45751485991](https://github.com/edithatogo/standards_check/actions/runs/45751485991)
reporting 724 Python tests passed and 91.59% combined coverage (90.5% floor).
The [qualification receipt](semantic-reconciliation-qualification.md) now records the hash-verified
main source census, prospective independent-family intake slots, and paired historical model
complementarity. Zero of eight priority source candidates qualified for a fresh confirmatory freeze.
Keep T01.028–030, T01.043 and T01.052 open. Ready for code and protocol review is not ready
to merge; no auto-merge, new model run, scientific claim or pack promotion.

### LFM complementary development and source retry

User explicitly requests evaluating Liquid AI models. Separate the exploratory
synthetic lane from E2/E3 and the condition-v3 scientific hold. Reuse the original
36 analyst-authored pairs without retuning; all are development evidence now,
including the former test stratum. Run one challenger at a time against both
retained ONNX comparators, with independent jobs and no combined vote or promotion.
Use the native decision API for d1 and the same existing blinded structured prompt
for LFM3 and LFM2.5. The [qualification receipt](semantic-reconciliation-qualification.md)
records model/runtime pins, predeclared thresholds and limits. Retry the selected
official article transports and alternate issuer files; acquisition is not admission.
T01.028–030, T01.043 and T01.052 remain open. Do not authorize merge from these
synthetic results; fresh independent eligible source components and actual scientific
qualification remain required.


26 November LFM follow-up: actual d1 and LFM3 native inference receipts and exact issuer
PDF acquisition are recorded in [semantic qualification](semantic-reconciliation-qualification.md).
Keep prior failure and original thresholds; extend only the exploratory synthetic lane with
bounded thinking/scale and output-budget ablations and reuse the structural comparator on new
source manifestations. T01.028–030, T01.043 and T01.052 remain open. No source freeze or merge
from diagnostic results.


26 November source structure follow-up: five issuer/publisher PDFs acquired and hash-bound,
zero comparable rows with the existing generic reader; STARD transport and source rights held.
See [semantic qualification](semantic-reconciliation-qualification.md). Restore the Thinking
weight pin at the original publisher upload and verify the later licence independently.
Do not reopen or tune historical scientific control sets; independent cohort freeze held.

### Specialist pipeline and publication extension (26 November)

See [specialist pipeline protocol](../../../docs/research/specialist-pipeline-protocol.v0.1.0.md)
and [prospective E9-E14 contract](../../../contracts/publication/specialist-pipeline.v0.1.0.json).
T01.025, T01.027-030, T01.043, T01.050-053 retain their existing owners and gates.
Use source-native extraction first; compare tiny document/layout models only on held
formats. Test GLiNER boundary tags with exact offsets, a small dense retrieval/reranker
against the existing lexical method, and NLI/d1 on separate evidence tasks. Do not
use models for identity, arithmetic, applicability-rule execution or acceptance.
The costing metadata cohort is a development-only editorial topic-ranking pilot;
keep independent family, rights, reference, ontology and scientific holds explicit.
All native LFM follow-up results and negative evidence are in the qualification receipt.

26 November candidate expansion: [model challenger and evidence record](../../../docs/research/model-challengers-20261126.md).
T01.028–030, T01.043, T01.050–053 remain held pending independent reference and source qualification.
Reuse the observed BGE candidate pool, measure paired losses/gains with permitted local
rerankers, qualify K2-Horizon and MiniCPM publisher assets before inference, and
keep d1.2-ultra, Jev and hosted rerankers as separate opt-in service experiments.
No remote inference in routine PR workflows, source repin or model promotion.

## Orthogonal statistical and symbolic qualification

- [ ] **T01.060** ([#158](https://github.com/edithatogo/standards_check/issues/158)) Qualify split/Mondrian conformal triage with frozen family-disjoint score/reference data, independent rank comparator, explicit abstention and separate selective false-equivalence risk evaluation; the six local synthetic tests are not empirical calibration.
- [ ] **T01.061** ([#82](https://github.com/edithatogo/standards_check/issues/82), [#149](https://github.com/edithatogo/standards_check/issues/149), [#158](https://github.com/edithatogo/standards_check/issues/158)) Qualify source-anchored three-valued applicability and globally consistent typed costing/ontology constraints, with counterexamples, exact finite oracle, preserved identities and no automatic equivalence.
- [ ] **T01.062** ([#95](https://github.com/edithatogo/standards_check/issues/95), [#111](https://github.com/edithatogo/standards_check/issues/111)) Qualify restricted-source coverage and exact leakage comparisons within authorized private processing, preserving rights holds and original source anchors.

See the [orthogonal assurance design](../../../docs/research/orthogonal-assurance-20261126.md). PR #155 remains held for independent reference and family qualification. No new pack admitted.

26 November: reconcile receiving main's orthogonal T01.060–062 with the
[model challenger record](../../../docs/research/model-challengers-20261126.md).
K2 and Qwen 0.6B native development receipts verified; preserve false equivalences
and paired retrieval harm. Prioritize Qwen4B native scale metadata, compact GTE
ModernBERT, and independent source structure before a larger reranker or
production selection. Keep scientific and conformal reference gates held.

26 November source-specific structural diagnostic: exact ARRIVE and STROBE issuer
PDF pins, visually inspected main-ID column bounds and printed-star denominators;
compare pdfplumber and Poppler geometry, retain anchors and any discrepancy,
no checklist text exported. The [challenger record](../../../docs/research/model-challengers-20261126.md)
records the source probe, alternative CC0 ARRIVE JATS and restricted STARD route.
Do not close T01.025, T01.052 or T01.062 on main-ID agreement alone; nested
obligation structure, rights, independent family sample and frozen adjudication remain held.

## Orthogonal task-framing development

- [ ] **T01.063** ([#158](https://github.com/edithatogo/standards_check/issues/158)) Compare direct, option-order, swapped-direction and existential counterexample tasks; evaluate strict agreement and false-equivalence harm against independent references before promotion.
- [ ] **T01.064** ([#158](https://github.com/edithatogo/standards_check/issues/158)) Compare domain-specific reranker query and embedding instructions on the retained costing seed, then qualify independently frozen retrieval and listwise/candidate-order comparisons. Retain separate first-stage fusion and fixed-pool reranking.

See [task formulation](../../../docs/research/orthogonal-task-framing-20261126.md). PR #155 is merged in receiving main; its scientific holds are not closed by integration. Exact ARRIVE and STROBE main-ID geometry passed two readers (21/21 and 22/22); ARRIVE JATS matched 21/21 main rows but both tables hold block boundaries and rights. STARD alternate route 404. T01.025, T01.052 and T01.062 remain open; prioritize nested structure and table/item rights, then independent family sample.

T01.064 development observation: official Qwen3-Embedding-0.6B Q8 native run
45765210583 completed and ZIP verified; raw/instructed macro R@5 70.13%/73.43%,
equal-weight instructed-Qwen+BGE RRF60 76.26% vs BGE 72.01%, eight gains/two
losses at five. See [exact evidence and limitations](../../../docs/research/orthogonal-task-framing-20261126.md).
Keep candidate pools and historical comparisons separate; independent reference
and promotion remain held. Retain the weaker BGE/character RRF result.
## Orthogonal implementation reconciliation — 26 November

[PR #177](https://github.com/edithatogo/standards_check/pull/177) adds the synthetic
split/Mondrian direct-count comparison (T01.060), bounded typed-literal applicability
and exact equivalence-subset oracle (T01.061), and manifest-bound local exact word
n-gram overlap checker (T01.062). See the [shared implementation receipt](../05-maximal-assurance/orthogonal-verification-20261126.md)
for the original hosted test result and receiving qualification status.
PR #155 has since merged its bounded engineering and exploratory assets; independent
family, source rights and scientific gates remain held. Keep all three tasks open:
no empirical calibration, source-anchored recursive rule corpus, full costing alignment,
authorized restricted-corpus coverage or canonical admission has been established.

## Orthogonal qualification follow-up — 26 November

T01.060–062: the [qualification increment](../05-maximal-assurance/orthogonal-qualification-20261126.md)
adds signed ground-rule evaluation with exact source binding, a bounded HiGHS comparator,
a full typed costing candidate audit, family-level selective risk evaluation and private
release-overlap integration. Real rule, reference, semantic mapping and corpus qualification
remain held. No canonical admission or additional experiment registry.


### E9–E11 bounded opt-in sequence — 26 November

Extend the existing specialist protocol and its immutable E9–E14 contract; no new
registry, canonical schema, admission path or observed publication claim.

- **E9 (T01.025, T01.029):** run the synthetic layout comparison first, using the
  existing PDF fixture and independent Poppler layout command against the current
  pdfplumber page extractor. Shared decoder; score exact rows, nesting, footnotes
  and qualifier edges against authored page/region references. Retain incorrect
  and missing facts and costs. The [development receipt](../../../docs/research/e9-layout-development-20261126.md)
  is not a source-rights decision or a neural-model qualification. Next: exact
  repository-runtime replay, independently annotated qualified families, then
  one pinned Granite-Docling challenger if residual layout loss merits it.
- **E10 (T01.027, T01.029), development executed:** compare one compact extractive
  GLiNER2.5-small candidate (the protocol's proposed checkpoint, not yet qualified)
  against existing classical condition/modality/negation rules on identical
  authorized source strings. Freeze model revision, weight/tokenizer/config hashes,
  licence and runtime before inference. Exact typed character-offset spans must
  round-trip to source. Measure precision/recall/F1, missed applicability,
  conditions, exceptions, nested spans, chunk-boundary losses and abstentions,
  including empty/unresolved cases. No generation, canonical writes or remote
  inference. Separate bounded opt-in job and receipt.
- **E11 (T01.050, T01.053, T01.064), development executed:** reuse existing candidate
  ranking, stable IDs, complete-pool checks and paired-retrieval metrics in
  scripts/costing_retrieval.py and requirement-graph contract. Freeze a common
  eligible universe and lexical incumbent rankings; use source-anchored parent
  heading, explicit cross-reference and dependency edges only. Compare lexical
  ranking vs a single deterministic one-hop weighted graph bonus, with weights
  and tie-breaking frozen on development families, no gold-derived edges and
  no changes to eligibility. Report macro-family recall@5, per-query paired
  gained/lost relevant IDs, empty queries, candidate conservation and cost;
  graph edges are advisory, never equivalence evidence. Keep independent
  directional evidence and applicability/rights gates. Separate opt-in job.

E9/E11 are merged (#182/#187); E10 hosted results and follow-up are retained in #186/#189.
See the [original-request and shared recall crosswalk](../../source-reconciliation/specialist-family-gates-20261126.md#original-e9e11-request-recall-coordination-and-acceptance-crosswalk).
Development execution does not complete independent qualification. Use T01.052 and T05.049 for confirmatory
family-component splits: editions, derivatives, translations and extensions stay
together, references and eligible universes locked before evaluation. Each arm
records exact code/data/model/runtime pins, licences, artifact/download bytes,
wall time and peak process memory; retain failed receipts and distinct denominators.
Use only rights-cleared or synthetic inputs in public CI.

E9 hosted replay 45787042673 passed on merge revision `3d8c6726`; verified
artifact and coverage-blocker repair are in the existing E9 receipt. Related
PRs #183–185 retain distinct placement experiments: build on #185's synthetic
span/graph controls, not a duplicate ceiling benchmark. T01.052 source and
family intake holds remain; E10/E11 require actual separately qualified
checkpoint/graph comparisons and independent references.

## Orthogonal reference and experiment follow-up — 26 November 2026

T01.060-062: seven source-corroborated PRISMA conditional subclauses retain all 42 parent requirements. Eighteen named OBI/COB/STATO assertions are isolated by source context. Independent interpretation, typed costing mappings and family sampling remain held. E15-E17 and E21 supplement the single integrated publication.

Conditional-scope audit (T01.061, T01.063 / #158): [source-bound development receipt](../../../docs/research/conditional-scope-audit-20261126.md) verifies the seven candidate anchors and all 42 retained parents; the same meta-analysis trigger does not discharge methods and results together. Exhaustive synthetic fact-state checks preserve unknown and conflict. Independent predicate interpretation and other families remain held.

Model-placement development replay (26 November; #158): T01.063–064 remain open. See [receipt and executable replay](../../../research/model-placement/replay.md). Historical inference receipts joined by exact fixture/candidate IDs; matched request-count routing and equal candidate-budget evidence escalation are exploratory. No scientific admission or model replacement.

T01.064: fresh two-pool MiniLM inference completed in run 45796791489; both arms lost top-five recall versus their own pool. Keep incumbent candidate generation; see replay receipt. No independent scientific qualification.

T01.064/T05.063 shared recall coordination under #158: see [shared missed-match audit and receipt convention](../../../research/model-placement/replay.md#shared-missed-match-coordination-and-bounded-audit--26-november). Existing #183/#185 lane owns joins and failure accounting only; Layout, Offline, Orthogonal and model/framing owners retain their branches and adjudication duties. Bounded 125-positive editorial audit executed; Qwen+BGE pool 104/125 vs BGE 97/125, at review 93 vs 87; all-31 oracle 125/125. Source/evidence/decision unknown, zero independently qualified new families from #188. No scientific acceptance; next dependency source/anchor/independent label lock and downstream receipts on identical opaque IDs. Preserve negative MiniLM and synthetic heading controls, no new registry.

T01.064/T05.063 #158: [shared handoff import and ID convention](../../../research/model-placement/replay.md#shared-audit-handoffs--imported-actual-stage-evidence) reconciles #187 receiving main, verified E9/E10/E11/Offline and source-intake receipts. 1,254 arm-specific rows across 175 distinct editorial/synthetic units (separate denominators), nine unexecuted PRISMA proposals and five acquisition holds. Zero independent positives. Common pool misses 18, ten within ranks 11–15 of either dense arm, four lexical-union candidates at ten. Exact source-file checkout replay is opt-in, no model acquisition. Continue only the shared join; next dependency independently locked source/anchor and positive reference handoff. No acceptance change.

T01.064/T05.063 #158: [verified hosted recall reproduction and locked stage join](../../../research/model-placement/replay.md#full-checkout-reproduction-and-locked-stage-handoff--26-november). Full-file checkout replay 45802682924 succeeded; all retained metrics and 1186 common rows identical; #189 adds 68 observed span outcomes without new reference units. Twelve local focused tests passed, fail-closed same-lock owner/arm/stage, rank and bundle/referral handling. Source-intake checkpoint 45802629341: 200 deferred, 4 held, 1 observed unreconciled; no qualified independent ledger. Retain T01.052/T05.049 and #95/#111/#158; existing #30 offline runner prerequisite. No new schema, registry, source or model promotion. Next dependency the actual owner-supplied blinded source/anchor reference lock and matched downstream receipts. New exact-head protected checks remain required.

### Evidence-action replay development (26 November)

T01.064 / #158: [bounded evidence-action replay](../../../docs/research/evidence-action-replay-20261126.md)
retains the original 36 synthetic pairs, 324 executed acquisition transitions and
matched acquisition/referral comparison. Rule 18/24; forecast 16/24; imagined critic
18/24; observed critic 15/24. All zero false equivalences, six referrals without
review outcomes. No incremental value demonstrated; keep all existing independent
source/reference/scientific holds. See [compact receipt](evidence-action-replay-v1.json).

Evidence-deficit follow-up (T01.063–064 / #158): [retained decision replay](../../../docs/research/evidence-deficit-replay-20261126.md) recovered four missed equivalents using four targeted cached semantic actions. Learned allocation recovered one; fixed recovered none. Four separate formal controls expose three lexical false equivalences; keep equivalence safety and independent scientific gates held.

Evidence verification v3 (T01.063–064 / #158): [finite equivalence gate and paired fresh inference protocol](../../../docs/research/evidence-verification-v3-20261126.md). Three invalid formal equivalences withheld, one genuine verified; 22 focused tests passed locally. Retain full state-specific neural, reranking and proof outcomes; no production or reference promotion.

Exhaustive finite grammar oracle: 36 expressions, 1,296 ordered pairs, all 23 focused tests passed. Fresh inference run [45797316771](https://github.com/edithatogo/standards_check/actions/runs/45797316771) queued on the reconciled E9 base; no fresh model evidence or scientific promotion.

Fresh evidence verification: [hosted receipt](evidence-verification-v3-receipt.json) verifies run 45797316771. Neural reranking added no complete pairs; complete-evidence strict NLI 20/24, strict proof gate 12/24 (eight true equivalences withheld). Formal oracle 4/4, lexical three false equivalences; retain null and negative outcomes. Source-scope audit coordinated with #180; #188 retains independent-family intake. No gate closure.

Evidence coverage follow-up (T01.063–064 / #158): [diagnostic receipt](evidence-replay-diagnostics-v1.json) finds four missing fragments outside the pool, redundant acquisition and a 19/24 to 20/24 gain for both rankers from novelty filtering. Prioritize structural closure and candidate recall before learned reranking; measure source-anchored counterexample utility and correlated model errors. Coordinate scale census with #188. No reference promotion.

T01.063–064 / #158: [factorial placement and order development](../../../docs/research/pipeline-factorial-placement-20261126.md), [case-level receipt](evidence-factorial-v1.json) and [proposed six-factor screen](pipeline-factorial-screening-v1.json). All eight acquisition cells and 16 legal orders executed; the third action adds calls without completeness/decision gain. Separate observed semantic/proof interaction. Prioritize source-bound placement, full or constrained factorial, then adaptive routing only after independent reference qualification. No scientific or production gate closure.

T01.063–064 / #158: [fair factorial redesign](../../../docs/research/factorial-fairness-20261126.md), [full 64-cell plan](pipeline-factorial-full-v2.json) and [observed receipt](factorial-fairness-v2-receipt.json). Equal novel-candidate/fragment budgets; explicit pool recall, coverage match, Bayesian family effects and predictive comparisons. Full valid factorial default, 46,080 historical directory slots held rather than fabricated. Coordinate #188 and shared locked join; no promotion.

T01.064 / #158: [offline policy comparison](../../../docs/research/evidence-policy-20261126.md) reuses actual transitions with feasible action masks and invariant proof gate. One-call learned gain one case; at two calls rule reaches hindsight ceiling; adaptive rule 29 calls vs oracle 23. No larger RL framework until measured residual gap on qualified common inputs. Retain full factorial and source/reference holds.

T01.064 / #158: [post-hoc parent-first comparator](evidence-policy-parent-first-v1-receipt.json) reaches 23 complete and 14 gated correct in 24 calls, no reranking, versus 29 calls for the earlier adaptive rule. Synthetic parent completeness is guaranteed by fixture construction; retain real-source qualification and no promotion. Original report unchanged.


T01.025/031/052/053/064 / #111/#95/#158: [manifestation-aware comparison](cross-family-format-benchmark.md)
and [cross-format reuse design](source-reconciliation-design.md) retain
all 14 hosted cohorts, two complete ordered row fingerprint groups with
holds, upstream byte aliases, and explicit structural/semantic separation.
[Verified priority intake](../../source-reconciliation/specialist-family-gates-20261126.md)
retains TRIPOD 51/52 display matches and 52 scope cells, STROBE 22 candidate
IDs/11 classified rows, both issuer identity holds. Reconcile source
changes before T03 migration and T04 downstream use; reuse #191/#193
for bibliographic/ontology leads, #181 native representation and #192
durable receipts. Preserve T05.049/063 reference and factorial gates.
No scientific promotion.

T01.052–053 / #158 (E4/E6): [catalogue enrichment v1](../../../docs/research/catalogue-enrichment-20261126.md), [hash-bound receipt](../../../research/catalogue/catalogue-enrichment-v1-receipt.json). Executed 720-entry historical census, 41 selected MeSH descriptors, 219 dictionary-matched titles, 120 additional ancestor associations, 40 unverified category suggestions; 42 admitted PRISMA requirements retained, 10 with direct mentions. Five focused tests and deterministic repeat passed locally. No scope, equivalence, rights or independent reference promotion. Freeze ontology releases and qualify semantic roles before comparing neural extraction/linking and graph increment. Coordinate #180/#188/#191/#192 and the existing factorial plan.

T01.052/053/064 / #111/#158: [catalogue vector, crosswalk and tool-selection study](../../../docs/research/catalogue-vector-selection-20261126.md) extends #193. Executed 12 catalogue-title configurations, prevalence control, 826 cross-facet co-occurrences, provisional MeSH coverage and descriptive Pareto; exact primary-paper citation pilot, no exhaustive network. Preserve #191 provider and #188 reference ownership; feed #192 versioned supplement; no fresh neural inference or scientific promotion. Next qualify role-aware spans and crossed dense/sparse representations on common independently locked inputs.


T01.025/031/052/053/064 / #111/#95/#158: [bibliographic recovery and Searchright consumer](../../source-reconciliation/bibliographic-recovery-20261126.md).
All 720 historical IDs retained; 49/76 missing IDs and 37/56 incomplete
lookups expose literal link identifier candidates, no newly qualified
source. Pinned Searchright main and unmerged #844 source/method/policy
crosswalk, metadata-only exact work export and opt-in bounded canary;
upstream security/privacy failures hold actual Rust dependency/execution.
Use existing acquisition owner #188, #183 locked join, no parallel
registry or duplicate provider runtime. Extend the existing retrospective
skill with a bounded evidence-led improvement cycle and explicit stopping
conditions. Independent family lock, citation/impact coverage and all
scientific/production acceptance remain open.


T01.025/031/052/053/064 #111/#95/#158: [persistent gap audit and
Searchright-first workflow](../../source-reconciliation/bibliographic-recovery-20261126.md#persistent-missing-checklist-audit-and-searchright-first-migration).
720 IDs, 708 unchanged, 122 persistent unresolved; 132 current gaps.
Prior hosted canary 11 requests, six exact DOI observations (three works),
one exact PMID, two timeouts, two title-no-match. 886 schema-validated
native strategies for 106 current IDs, 26 non-search routes, 11 prior
attempts excluded. Default Searchright plan and actual qualified compiler
adapter; legacy only explicit comparator. 15 local tests passed.
Runtime/live authority held upstream H-002/security/privacy; no actual
compiler or native live result, no qualified reference lock. Keep #188
source owner, #183 locked join, existing gates and no new registry.

T01.025/031/052/053/064 #111/#95/#158: native Searchright planning replay
45821391956/artifact 15117882759 verified; all 886 strategies and 122
persistent gaps reproduce byte-exactly. Of persistent lookups, 43
provider_request_failed and four circuit-breaker deferred; 75 missing
identifiers. New bounded marginal-coverage selector plans nine distinct
persistent IDs vs seven at eight slots, two/provider in both; three
local tests passed, fresh hosted checks required. This is planning,
not successful search. Existing native compile/live authority and
upstream security holds remain. #185 receiving tree verified, current
catalogue enrichment/vector work retained. No duplicate owner or
registry; source qualification #188, independent labels and same-ID
analysis still held.

T01.052/053/064 / #158: [matched classifier and role follow-up](../../../docs/research/catalogue-classifier-followup-20261126.md) retains six observed sparse cells and original fold lock; balanced logistic improves matched label recovery, explicit title roles leave 206/259 mentions unresolved. Opt-in BGE/Qwen same-fold representation x classifier comparison, pending observed inference. Retain #191/#188 roles, #192 additive supplement and independent source/reference gates; no promotion.

Hosted catalogue embedding follow-up 45836556902: both pinned model assets verified, both stopped before inference on fold reconstruction mismatch across runtimes. Freeze original 719 fold assignments in compact ordered identity-bound form and verify exact prior digest and group isolation before model acquisition. Six new tests and 16 overlay tests passed, all prior case-level outcomes identical; retain both failed archives. New exact-head hosted replay required.

T01.025/031/052/053/064 #111/#95/#158: #191 protected merge ede0ac97
verified. [Role-aware manual recovery and native compiler feasibility](../../source-reconciliation/bibliographic-recovery-20261126.md#protected-integration-and-role-aware-recovery-increment-27-november).
Eight exact planned tokens independently observed; seven primary/co-publication
leads and shared RAMESES development report, two distinct primary leads
on follow-up; no native live execution or qualified sources. Twelve
supplementary source leads handed to #188. Historical measured 11 requests,
7 exact responses/4 work IDs, 30.4659 request seconds; all requested
descriptive strata and missingness retained. Four focused tests pass.
Explicit offline exact pinned native CLI candidate and authority-denial
test added to existing workflow; upstream #831/privacy/H-002 authority
still holds, no admitted runtime. Actual hosted proof, independent
source/reference lock and same-ID recall still required.


T01.063–064 / #111/#158, Tracks 01/05 (16 December 2026):
[Mammoth, Elephant and Nemotron Decision trial bindings](../../../docs/research/model-challengers-20261126.md#16-december-2026--mammoth-elephant-and-nemotron-decision-trial-bindings)
reuse the frozen 36-case development fixture. All three pinned checkpoints
produce offline native System One request plans; the two distinct mutable
Baseten aliases use the existing opt-in hosted harness with its documented
Api-Key scheme. Nine new cases reproduced absent bindings; 19 focused
tests and the full offline Python suite pass (993 passed, three skipped,
Python 3.12.16, hash-verified CI dependencies), based on PR #205 head
`188df3c3afae7f055fe40c9288690c3fc7515c20`. Independent source/protocol
review found no material issue. Hosted CI and Rust checks remain receiving
gates; local Cargo was unavailable. Native runtime admission, actual model
execution, independent calibration/reference and scientific gates remain
held. No inference, credential use, canonical promotion or extra benchmark
runtime.

T01.063–064 / #111/#158 (16 December 2026):
[native bundle export and saved-response evaluation](../../../docs/research/model-challengers-20261126.md#native-request-bundles-and-saved-response-evaluation--16-december-2026)
reuse the frozen 36-case development experiment and pinned shared parser.
Request order, source hashes and failed cases are retained; provider confidence
stays separate from probabilities. Offline contract tests do not close runtime,
independent-reference, correctness-calibration or canonical-pack admission gates.

T01.063–064 / #111/#158 (16 December 2026), shared-runtime receiving pin:
following models_lang #17, use merged source revision
`ae72bcc2c39e2ea91319af5b11e29d69547ec987` in the existing offline CI checkout
and reproduction commands. The prior reviewed PR head
`d3e55e7d641e636893ffbe14d5249ab6fbd3c41f` and merged revision have the identical
Git tree `4adecb12e4d7957de24d6479dd5b721c35e892a0`; this is a durable receiving
reference change with no parser, fixture, protocol, model checkpoint or
runtime behavior change. Preserve the #209 test/coverage evidence as history;
require fresh protected checks for this pin. Rollback restores the prior exact
source pin. Existing scientific and native-execution holds remain unchanged.

T01.063–064 / #111/#158 (16 December 2026), current execution restriction:
the [free-public-only policy](../../../docs/research/model-challengers-20261126.md#free-public-runners-only--16-december-2026)
sets a USD 0 ceiling for the three requested decision candidates. The paid A100
proposal is cancelled. Standard public GitHub runners support offline checks;
anonymous public ZeroGPU is eligible only within its actual free quota and the
existing runtime and identity gates. The two new Baseten aliases are held before
credential or transport access, even with the former hosted opt-in flag. This
supersedes their earlier execution permission while retaining historical evidence,
the three offline plans and saved-response evaluation. Frozen protocols, fixtures,
shared source pins, unrelated providers and workflow protections are unchanged.

Validation from main `530d00229b755ae4a90e1cfe09d3cb3b325277bf`: all eight new
alias rejection cases failed before the guard and passed after it. The specialist
suite passed 27 tests; combined specialist and native offline regressions passed
59 tests on Python 3.12.16 with the pinned shared contract. Ruff, Markdown,
57-item index, offline Conductor and diff checks passed. The pre-change quick
profile ran 67 tests with three optional skips, then stopped because Cargo was
unavailable; the three Node syntax checks passed separately. Exact-head hosted
CI remains a receiving requirement. No model inference or credential access ran.


T01.052/053/064 / #158 (17 December 2026), PR #195 maintenance:
reconcile current main fbb2f2f while preserving both appended plan records and
the current free-public-only decision-model restriction. The original coverage
job passed 938 tests but stopped at 89.93% against the unchanged 90.50%
repository floor. Extend ordinary regressions with matched sparse/dense
classifier cells, unknown and untitled-row conservation, constant labels,
exact archive/fold pins, rejected identities and invalid embeddings. All 13
focused tests passed locally on Python 3.12.16; branch-inclusive follow-up
module coverage rose from 34% to 93%. These fixtures are synthetic: no new
model weights, catalogue observations or scientific reference labels. Fresh
exact-head repository coverage, privacy, inventory, CodeQL and assurance
remain required before integration; no threshold or reference gate changed.

## PR 195 synthetic classifier regressions, 17 December 2026

Reconciled PR 195 with main `fbb2f2f59370bb7d7191dcb107f8d19bb850ab7b`.
Added synthetic positive and rejection tests for matched classifier cells,
unknown labels, missing titles, role candidates, fold identities and exact
input hashes. The local 13-test suite exercises the unchanged research module
at 93% branch-inclusive coverage. The fresh hosted job then exposed four
missing-scikit-learn failures: the local research environment was insufficient
evidence for the ordinary clean CI dependency closure.

Declare the same research scikit-learn 1.8.0, joblib 1.5.3 and threadpoolctl
3.6.0 versions for test-only synthetic execution. Their downloaded PyPI Linux
wheels match the recorded SHA-256 values and BSD-3-Clause metadata. Preserve
all 92 existing lock records; the three additions accept the existing NumPy
and SciPy requirements. The new 95-wheel lock has SHA-256
`a1479dbdb9fa927a9641bcb4c7019c6ae5719a58ab3e86e600830248781995e0`.
The portable profile hash is updated; clean hash-only installation, complete
coverage and protected CI must still pass at the new head. No runtime, model,
catalogue-source, scientific or source-rights admission follows from these
small synthetic regressions. The full neural research qualification stays
opt-in and held on its existing evidence requirements.

T01.025/031/052/053/064 / #111/#95/#158 (17 December 2026), PR #196:
reconcile receiving main `fbb2f2f59370bb7d7191dcb107f8d19bb850ab7b`,
retaining both appended research records and the current free-public-only
execution restriction. Quote the two literal Git tree revision arguments in
the compiler workflow after hosted actionlint reported ShellCheck SC1083.
All 22 focused bibliographic recovery and compiler-boundary tests passed
locally on Python 3.12.16; Markdown, index and offline Conductor checks passed.
The local quick profile ran 67 tests (three optional skips), then stopped
because Cargo was unavailable. The workspace later went offline; the exact
merge is prepared from revision-bound Git blobs through the authenticated
connector. Full fresh protected checks remain required before integration.
No native compilation, provider request, source/reference qualification or
scientific admission is inferred from these maintenance checks.


T01.052/053/064 / #111/#158 (20 December 2026), PR #195:
reconcile branch `084e2b65fe77e8985f8597dc3e0245987582d520` with receiving
main `ac6c28c1bfe82c374989b19cfc217b4a8b3961e2`, preserving both histories.
The two conflicts are limited to the Linux CPython 3.12 CI wheel lock and its
input hashes. Retain all 92 regenerated receiving-main wheel records exactly,
including the security/tool updates, and the three unchanged classifier test
wheels from this branch. Regenerate the three input hashes from the combined
requirements. The resulting 95-wheel closure installed in a fresh Python
3.12.16 environment with binary-only hash enforcement; `pip check` and the
offline, no-dependency dry run of all three declarations passed. All 13 focused
catalogue-follow-up tests passed; Markdown, the 57-item index and offline
Conductor checks passed. The pre-change quick profile passed 67 tests with
three optional skips, then stopped at unavailable Cargo. The complete quick
and full hosted gates remain unqualified locally.

Lock SHA-256: `d53be621990b6a721d74a83d98adef85fc65ead83c006957568d34580d9c2e7b`.
Input-manifest SHA-256: `59d1003c1a84128c0bd489cb15753368a18ad51afd7eaec3331eaa5c07e4b2cf`.
Classifier source, synthetic cases, original folds/model pins, measured results,
coverage floors and source/scientific holds are unchanged. Require fresh protected
checks on this merged candidate and actual receiving-main evidence; historical
success on the old branch is not current qualification. No model run or scientific
promotion is inferred from this dependency-conflict repair.

## Optional qualification lookup — 29 December 2026

T01.063–064 / #111/#158, Tracks 01/05: the isolated
[native decision qualification preflight](../../../experiments/native-decision-qualification/README.md)
reuses the received `models_lang` 0.6.0 deterministic selector at
`f07555443d26459ffb6412c210e59b44034e4f63`. Its separate source/schema pins,
authored compatibility tests and read-only workflow preserve the original
`ae72bcc2c39e2ea91319af5b11e29d69547ec987` native parser dependency and the
unchanged 36-case development protocol, fixture, question order and thresholds.

Source candidate: exact task, runtime, hardware and data/use scope matching;
functional-only rejection; explicit no-match; invalid/missing evidence states;
and no execution, deployment or canonical-pack authority. The received registry
contains no passing task qualification for this consumer. Local authored checks
and an original-registry no-match lookup are software compatibility evidence.
Independent review, complete applicable hosted checks, protected receiving and
post-merge verification remain required. This increment does not close the
existing independent-reference, actual native execution or scientific gates.
