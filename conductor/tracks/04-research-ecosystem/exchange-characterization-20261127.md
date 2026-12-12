# Track 04 — pinned consumer exchange characterization (2026-11-27)

## Scope and authority

T04.001–004; [#161](https://github.com/edithatogo/standards_check/issues/161), [Searchright #843](https://github.com/edithatogo/searchright/issues/843). This is a bounded source-level/fixture characterization, not a receiving-service canary, adapter, specification approval, pack admission, new publication result, or permission to export real data. StandardFlow owns standard identity, rights, source anchors, interpretations, recipes and derived artefacts. Searchright owns review state and PRISMA counts. No producer or consumer runtime dependency, schema, passport, licence decision, search decision or count is changed.

## Exact inputs

- [StandardFlow receiving base](https://github.com/edithatogo/standards_check/commit/ede0ac97e787c44d5288308eb2f378684d431c3e): native synthetic pack blob `21d442e22285504a78ae54797582da9c9e2d727c`, envelope schema blob `d9ffc0541226da8791582a2283d81a839822b605`.
- [Searchright source](https://github.com/edithatogo/searchright/commit/444c5199c0887c0259fe47c3d2545b5c6b877d6d): [passport](https://github.com/edithatogo/searchright/blob/444c5199c0887c0259fe47c3d2545b5c6b877d6d/integration/passports/standards-check-reporting-packs.json) blob `ffe89ec515620fcc3c094a25a2058e64e4cd62ee`, [contract suite](https://github.com/edithatogo/searchright/blob/444c5199c0887c0259fe47c3d2545b5c6b877d6d/integration/consumer-contract-suite.json) blob `81840a63bd2fd8bb1b3b302a7e3680294054796f`. Both directions are prepared, not executed. The passport still pins StandardFlow `f1e7b6c6e283865c1b7dbb34dbe33d8bf6f6c799`; its licence status is review-required and revision updates, network access and external writes are disabled.
- Retained unmodified, MIT-licensed schema and synthetic fixture snapshots in `tests/fixtures/searchright-exchange/` with original licence. Sources at the exact Searchright revision: `contracts/json-schema/standard-pack.v1.schema.json` (blob `271de4643fc480fda20c2b43e06b7d7ca78a5242`), `contracts/json-schema/prisma-flow.v1.schema.json` (blob `f875e09380ae1e3d3e339e7239ca42bf4c4c6009`), `integration/fixtures/standardflow-review-flow-evidence.json` (blob `ae30c2135f2af0a23c194b8319a097b87f67cac2`). SHA-256 checked in the tests. These are not copies of restricted reporting guideline text.

## Observations and preservation requirements

| Check | Observed | Disposition |
| --- | --- | --- |
| Native synthetic pack against consumer schema | Rejected; different schema identity and strict object shape. No native structured authority, verification, rights or requirements field in consumer schema. Consumer control accepted; adding the native rights field rejected. | Hold lossless exchange. Do not translate source identity, field-level rights or verification to an unqualified label or discard them. |
| Historical Searchright review-flow envelope | Accepted by native ecosystem envelope schema, but artifact provenance is a mutable PR head. False immutable flag, altered authority and producer rejected. | Require a real immutable receipt from the producer; do not rewrite historical provenance. |
| Envelope counts against Searchright flow schema | Nine required fields missing, two extra fields. A separate complete synthetic control passes; omission of each of its 16 required fields, a negative count and an extra aggregate field fail. | Keep the fixture held for rendering; request explicit complete count evidence and preserve unknown vs zero. No inference of reason-level counts. |
| StandardFlow recipe/pack identifiers | Historical fixture uses `prisma/2020` and `prisma-2020/new-review/databases-and-registers`; current recipe declares `org.prisma/prisma/2020` and `org.prisma/prisma-2020/new-databases-registers`. | Require explicit edition/recipe mapping and tests, not string similarity. |

The missing flat flow fields are schema_version, review_id, records_databases, records_registers, records_other, automation_removed, other_removed, full_text_exclusions and reports_included. The aggregate-only records_identified and reports_excluded are not fields of that strict flow schema. The native flow contract is also structured by template, source stream, prior review and included counts; a schema-valid outer envelope is not evidence that the render payload is complete.

## Same-version schema drift

Compared the parsed schema definitions at the consumer passport pin and current StandardFlow base:

| Schema | Old Git blob | Current Git blob | Material changes |
| --- | --- | --- | --- |
| standard-pack.v1 | 975c069f6e5074e51460c12ff858251293b53586 | 01e45d12e6bf64e0a4ddcdced5aee8c7ee3e4771 | Required verification, explicit rights fields, requirement display/verbatim/guidance fields, stricter identity and evidence expectations. |
| artifact-recipe.v1 | 7e22adbf2c2eee8f5370d36837b3345f2f984d09 | 032b243037a50a3798e70b1154fd9b89e7557e46 | Generic inputs replaced by explicit source, contract, layout, nodes, edges and reading order; output restrictions. |
| ecosystem-evidence.v1 | d9ffc0541226da8791582a2283d81a839822b605 | d9ffc0541226da8791582a2283d81a839822b605 | Unchanged bytes. |

The nominal version identifiers did not change. This demonstrates why exact content pins matter and why a reviewed compatibility/version decision must precede a consumer repin. No old version overwritten and no new version approved in this increment.

## CEDAR and MIRcat reuse (bounded inspection)

- [MIRcat MIACA project description](https://github.com/FAIRsharing/mircat/blob/3953ebe2f7d6447deaa9acb275b4c1fb82b7fd0f/miaca/schema/project_description_schema.json), blob `e09f41a6470bc0ca6b72b6a3b1dfe403977102ba`, is an observed JSON Schema draft-04 domain model with explicit required content and references. Reuse the approach to domain fields and JSON-LD/context mapping; test source-anchor, requirement identity, rights and interpretation-status preservation separately. Its particular controls array uses minLength rather than minItems; that is a candidate constraint test, not a finding about all MIRcat models.
- [CEDAR template validation schema](https://github.com/metadatacenter/cedar-model-validation-library/blob/f57f0327728164f080d25a048014dda84f0eb821/schema/template.json), blob `ecc6ab2ec4f179eedaae0a50edff87c65d5da71a`, has a distinct draft-04 template/artifact model with version, context and UI metadata. Reuse existing template mechanisms where applicable. Do not assert that they preserve the StandardFlow obligation, provenance or evidence distinctions without a real synthetic import/export and validation receipt.

These are source observations only. No CEDAR/MIRcat validator, service or full round-trip was executed; no new interchange format proposed as a substitute.

## Verification and next gate

Local isolated replay using jsonschema 4.26.0: `python -m pytest -q --import-mode=importlib tests/test_searchright_exchange.py` — three tests passed, using byte-verified consumer snapshots and exact Git blobs for the native pack/envelope. Mutation of the retained pack-schema bytes failed the digest test; restored bytes. Full repository CI and receiving-runtime validation remain pending. No real round-trip, release, scientific qualification or complete directory-wide implementation claimed.

Next: jointly agree a loss-accounted read-only mapping with Searchright #843, including explicit source/edition/version, immutable authority and provenance, item identity/order, independent verification and per-item rights/holds. Test wrong edition, missing counts, mutated values and rollback with synthetic inputs. Keep the prior consumer passport and degraded native-render mode until both sides have accepted receipts. Qualify CEDAR/MIRcat with actual native template tools in a separate bounded fixture exercise. Keep T04.001–004 open until their complete acceptance evidence exists. Do not change the representation draft or extend schema authority merely to make the tests pass.

## Receiving-main and loss-accounted mapping increment

Protected #197 merged at `d486016d819f2720d805d6f64d346e8eaa248bac`; tested head 093c50065af9001c22ffd2240462730001b58928 passed seven required checks, 936 Python tests (three skips) and 91.25% combined coverage. [Assurance 45898429609](https://github.com/edithatogo/standards_check/actions/runs/45898429609). Receiving main [45901768806](https://github.com/edithatogo/standards_check/actions/runs/45901768806) and seven protection contexts passed; merged branch deletion read back. The optional offline-security runner remains queued. No gates bypassed.

The new synthetic qualification helper `scripts/qualify_searchright_exchange.py` exercises two explicitly separate directions with the existing JSON Schemas. It is not a production adapter. No passport, canonical pack/schema, or consumer state changes.

| Direction | Mapping | Required companion or hold |
| --- | --- | --- |
| StandardFlow pack to Searchright view | Preserve exact pack identity/version, ordered item IDs, printed label fallback, source link and normalized requirement. Only synthetic CC0 reporting fixture scope. | Original pinned source is authoritative for structured rights, verification, title, source anchors, verbatim text, guidance, section, applicability/evidence and relationships. Synthetic custom family; crosswalks are explicitly unmapped. |
| Searchright flat counts to StandardFlow flow | Require explicitly selected new database/register-only template, explicit safe integer counts, reason labels and per-reason counts, consistent arithmetic and distinct studies/reports. | Original flat source retains reason IDs, explicit zero other-source count and schema identity. Missing, unknown or unsupported template/stream/count evidence is rejected. Never infer previous-review values or manufacture a reason. |

Each candidate receipt records the named mapping version, status, digest of original and view (compact sorted JSON, not a pack lock) and companion fields. Restoration checks an independently supplied source digest and recomputed receipt and returns a copy of the retained original. This is **companion-dependent conservation**, not lossless reconstruction from either view, cryptographic authentication, provenance acceptance or a receiving-system canary. The synthetic boundary is an experimental scope restriction, not rights determination. The flow equations provide an independent bounded source-side check, not a substitute for the native Rust validator. The existing historical incomplete envelope remains held and unmodified.

Local RED: missing module. GREEN: 44 focused pytest cases (three characterization and 41 new cases) passed; isolated combined line/branch coverage of the new helper 100% (64 statements, six branches). Exact Git blob IDs of the local native schemas 01e45d12e6bf64e0a4ddcdced5aee8c7ee3e4771 and 93e9ef57157c17c0915226626cbe40481e341ed9 match main; consumer fixture/schema pins from #197 retained. Positive cases include ordered subitem and explicit/inherited rights, absent relationship field, null display number, 10 identified/8 screened/5 sought/4 assessed/2 reports/1 study with two separately identified exclusion reasons. Negative controls include each missing flat field, wrong version/review/template, duplicate IDs, held rights, unsupported streams, unsafe count/aggregate, failed conservation, mutated order/receipt/anchor and independently pinned source mismatch.

Proposed clarification for a future representation profile: RGI-03/04/07/08/11 exchange conformance must distinguish self-contained lossless round-trip from source-companion-dependent preservation and explicitly enumerate unrepresentable fields, mapping version, supported input subset, reject conditions and immutable source identity. Preserve the current 0.1.0 digest. Do not issue or approve a new version until the requirement text, compatibility and actual consumer evidence are reviewed. Do not duplicate the E1–E21 evidence collector in #192; provide exact source/receipt references.

Remaining: full hosted lint/security/coverage qualification on this candidate; execute the mapped flow using the existing locked native CLI, compare independent expected scene counts, then obtain an actual receiving Searchright pack/flow canary with fallback. Require jointly agreed source/receipt pin and explicit field loss, rights/authority and count conservation. Native CEDAR/MIRcat round-trip, profile amendment, external feedback and publication eligibility remain separate holds. No additional dependency or external write of research data.

### Exact-head workflow-policy correction — 27 November 2026

PR #198 head `aa3c15245e63aee3d603834e31673e59652b3eb3`, [Assurance 45902493376](https://github.com/edithatogo/standards_check/actions/runs/45902493376), [workflow-policy job 140191365982](https://github.com/edithatogo/standards_check/actions/runs/45902493376/job/140191365982): ESLint and Ruff lint passed; the pinned Ruff 0.17.6 formatter rejected the new helper at line 63, with 80 other maintained files already formatted. The downstream aggregate 140192333300 failed; no failure in the mapping tests was observed. Python job 140191365958 recorded 977 passed, three skipped, 91.29% combined coverage, helper 64/64 statements and 6/6 branches, and patch coverage 100% (90% target). Rust/API/cross-platform and other ordinary required contexts passed at the old head. These receipts are historical; offline security was queued.

Smallest correction: wrap three overlength expressions in the helper; non-whitespace characters are unchanged. No semantic edits, workflow/threshold/dependency changes, source repin, consumer change, or native execution. The local environment lacks the pinned formatter; require actual exact-new-head hosted format and full assurance results and independent review before integration. T04.001–004 remain open. Next native gate: use the same complete synthetic flat-flow fixture and the locked StandardFlow Rust CLI offline; compare independently specified counts at all nine scene nodes, reading order, labels/ARIA and text equivalent; reject a one-count mutation without producing an artifact, retain source and mapping/CLI/output pins and negative receipt. This is native conservation, not downstream consumer qualification. No additional scope is authorized by this correction.

First formatting rerun at `fc6452b626e45e15d224b8f31bcdd36a21fa7d26`, [Assurance 45912772462, job 140224811822](https://github.com/edithatogo/standards_check/actions/runs/45912772462/job/140224811822), still rejected one generator expression at line 138:83. Preserve this failed receipt. Follow-up splits only the generator's `for` clause onto its own line; all three original expression ASTs and the follow-up generator AST are unchanged. New exact-head maintained checks and independent review are still required. No merge or next-gate execution authorized by the formatting change.

### Native conservation gate — candidate execution

#198 exact head `dfb5186f7121522ded9fea0266d12e535b60b275`: [workflow-policy job 140225346063](https://github.com/edithatogo/standards_check/actions/runs/45912877355/job/140225346063) and aggregate passed. Python 977 passed, 3 skipped, combined 91.29%, patch 100%; all seven protected contexts and CodeQL passed. [Independent review](https://github.com/edithatogo/standards_check/pull/198#issuecomment-7205868212) completed without findings or unresolved threads. Protected squash merge `62ca1e027a7c5c9500e2c0787814b3d9d06b9a1d`; branch deletion read back. [Receiving Assurance 45913342187](https://github.com/edithatogo/standards_check/actions/runs/45913342187) was in progress at inspection. Offline security queued.

T04.003 next execution is explicitly native, with no Searchright service, network acquisition, passport repin or shared-schema change. Freeze the existing flat-flow test data without changing values in `tests/fixtures/searchright-exchange/complete-flow.json`; existing Python tests consume the same file. The new explicit native test uses the existing locked StandardFlow CLI built by Assurance, existing scene/SVG validators and count parser; ordinary Python discovery does not try to build a second CLI. Run scene-json, SVG and text on the candidate mapping and compare independent count vectors at nine nodes, eight edges, label and ARIA counts, exclusion labels/order and complete text equivalent. Directly mutate records_screened by +1 in the mapped native input; require native validation SF-PRISMA-010 and no output artifact, not merely Python precheck rejection. Retain the synthetic original, mapped view/receipt, outputs, negative input and stderr plus SHA-256 pins of inputs, contracts, mapping, lock/toolchain, test and executable in the existing Python coverage artifact. No new workflow, production dependency or production adapter; native results are pending the hosted test. This is a bounded native rendering test, not consumer runtime acceptance. Keep T04.001–004 open; next after native success is a jointly owned, separately qualified receiving canary under existing Searchright #843, then native CEDAR/MIRcat comparisons and any future profile clarification.


### Verified native execution and protected integration — 29 November 2026

[PR #199](https://github.com/edithatogo/standards_check/pull/199) merged through normal
protection as `930ae661ebecd826f4c4108d983116adf83fbce9`. The final candidate was
`eb28124130a8932083346c7ce25e85da22569345`, based on `62ca1e027a7c5c9500e2c0787814b3d9d06b9a1d`.
The receiving tree `7ca53ee407f7a95ff6a8f9daaa75e3982b24f426` exactly matches the candidate.
Merged branch deletion was read back. Earlier pending and failed receipts above remain historical.

[Assurance 45913432578](https://github.com/edithatogo/standards_check/actions/runs/45913432578)
checked out test merge `7f4bcc6494e62f464ea1fbee0a90f42fd242bc07`.
The [Python job](https://github.com/edithatogo/standards_check/actions/runs/45913432578/job/140226915065)
recorded 977 regressions passed, three skipped, the explicit native test passed in 0.44 seconds,
and 91.29% combined coverage (13,549 covered statements/branches out of 14,842).
All seven app-bound required contexts, CodeQL, patch coverage, three operating-system jobs,
workflow policy, dependency review and boundary mutations passed on the candidate.
[Automated exact-head review](https://github.com/edithatogo/standards_check/pull/199#issuecomment-7205949592)
completed without findings or unresolved threads. A separate read-only implementation review
found no blocking issue. No human approval is claimed; the existing policy requires none.

Downloaded [Python artifact 15160778295](https://github.com/edithatogo/standards_check/actions/runs/45913432578/artifacts/15160778295).
Its archive digest matched GitHub metadata, its `commit.txt` matched the tested merge,
all eight artifact hashes matched, and all nine source/code/contract pins matched the checkout.
The [retained receipt](native-conservation-receipt-20261129.json) preserves those exact bindings
and the original native observations. The observed result was:

| Native assertion | Observed result |
| --- | --- |
| Numerical labels and ARIA labels | All nine independently expected node vectors matched. |
| Topology and order | Nine nodes in exact reading order; eight independently specified edge endpoints. |
| Full-text exclusions | Synthetic A then Synthetic B, one report each. |
| Output conservation | SVG structure, visible text, accessible labels and full text matched the scene. |
| Direct native one-count mutation | Exit 1; `SF-PRISMA-010` and `SF-PRISMA-011`; rejected SVG absent. |
| Authority and admission | Candidate-only mapping, consumer runtime unqualified, zero canonical packs promoted. |

This is one synthetic fixture and one database/register-only template. Full SVG/text consistency
uses the generated scene as its reference; there is no independent full-label or edge-kind
oracle. The enclosing archive supplies checkout identity. Byte hashes establish integrity,
not provenance authenticity, source rights or consumer acceptance.

#### Receiving-main verification

[Receiving Assurance 46239565183](https://github.com/edithatogo/standards_check/actions/runs/46239565183)
passed at `930ae661ebecd826f4c4108d983116adf83fbce9`. All seven required checks passed.
The native test passed in 0.51 seconds; regressions again recorded 977 passed, three skipped
and 91.29% combined coverage. Downloaded [artifact 15300884572](https://github.com/edithatogo/standards_check/actions/runs/46239565183/artifacts/15300884572),
verified its archive digest and `commit.txt`, and compared all eight native files and nine
source/code/contract pins. The native receipt, executable digest and every retained native
artifact are identical to the candidate evidence. The receiving comparison is retained in
the same [machine-readable receipt](native-conservation-receipt-20261129.json).

[Receiving privacy](https://github.com/edithatogo/standards_check/actions/runs/46239565209)
passed with zero secret, blocking or advisory findings and complete coverage of all five
changed files. [Ten dependency inventories](https://github.com/edithatogo/standards_check/actions/runs/46239565185)
passed with no modified inputs or unmatchable components. The optional
[offline-security run](https://github.com/edithatogo/standards_check/actions/runs/46239565451)
was still queued at inspection; it supplies no detector result.

#### Retrospective and remaining acceptance

The previous receiving push at `62ca1e0` also completed all seven required contexts;
[Assurance 45913342187](https://github.com/edithatogo/standards_check/actions/runs/45913342187)
passed with 977 regressions, three skips and 91.29% combined coverage. Its ten dependency
inventories reported no modified inputs or unmatchable components.
A later [scheduled full-history privacy run](https://github.com/edithatogo/standards_check/actions/runs/46141046246/job/140966829245)
failed on a public coverage-checksum string in separate open PR #180 history. The checksum
matches the public artifact metadata; the exact central-review hold remains with its existing
owner. [New scheduled spillover observation](https://github.com/edithatogo/standards_check/pull/180#issuecomment-7252717811)
links the earlier full triage. No suppression, history rewrite or branch takeover was performed.
The older optional offline-security attempts cancelled after waiting for a qualified runner;
they provide no completed detector evidence.

The source-receipt retrospective command was attempted on the native receipt and rejected it
as an unsupported receipt type: it expects source-survey or authoritative-article records.
No source acquisition occurred in this native increment. Keep that diagnostic contract intact;
use the native receipt's explicit file and code pins for this evidence type. The local quick
profile ran 67 Python tests successfully with three skips, then stopped because Cargo is absent.
The exact hosted native build and full required checks supply the Rust execution evidence.
No additional parser, source acquisition, model or runtime is justified by this successful slice.

Fresh Searchright readback still pins main `444c5199c0887c0259fe47c3d2545b5c6b877d6d` and the old
StandardFlow passport revision. Both consumer interactions remain `prepared_not_executed`.
The existing [receiver request](https://github.com/edithatogo/searchright/issues/843#issuecomment-7204356508)
requires a complete immutable producer receipt, explicit edition/recipe mapping and a native
consumer fixture with degraded-mode and rollback evidence. Its Tracks 08/13 owner retains
that lane. The [verified native receipt handoff](https://github.com/edithatogo/searchright/issues/843#issuecomment-7252754454)
provides the exact receiving revision, complete synthetic input and artifact without changing
the passport. Existing metadata/analytical canaries do not establish pack/flow rendering acceptance.
T04.001–004 remain open. The next available StandardFlow increment is the pinned CEDAR/MIRcat
representation comparison; any service import/export, profile amendment, external feedback
and publication claim retain their separate evidence gates.

Rollback: revert the additive #199 test, fixture extraction and CI invocation through a protected
PR, retaining #197/#198, the original consumer passport and the historical verification record.


### Executed comparator schema slice — 29 November 2026

The [CEDAR/MIRcat comparison](representation-schema-comparison-20261129.md) advances T04.002
from source inspection to 25 reproducible structural observations on exact upstream bytes.
Five focused tests cover source/fixture integrity, generated CEDAR fragment correspondence,
offline reference closure, positive/negative controls and a retained machine-readable report.
The comparison identifies reusable metadata/vocabulary mechanisms and explicit preservation
limits. It does not execute either native service or qualify URI/IRI, JSON-LD or import/export.
The original failed URI expectations and the final shape-only configuration remain explicit.
