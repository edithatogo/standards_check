# Track 04: executable CEDAR and MIRcat schema comparison

T04.002 / [#161](https://github.com/edithatogo/standards_check/issues/161), based on
StandardFlow `930ae661ebecd826f4c4108d983116adf83fbce9`. This bounded comparison
executes pinned upstream Draft-04 schema constraints on synthetic inputs. It does
not execute the CEDAR Java validator, an upstream service, JSON-LD processing or
an import/export round-trip. No adapter, shared contract, passport or source right changes.

## Exact inputs and execution

The [snapshot manifest](representation-snapshots/provenance.json) binds seven original
schema/licence files (120,433 bytes) by Git blob and SHA-256, plus two synthetic fixtures.
Full upstream licences accompany the snapshots. The CEDAR positive control derives
from its same-pinned, licensed empty-template example with an explicit synthetic
identity, name, description and held annotation. The MIRcat project is synthetic.

| Source | Exact revision and executable schema | Scope |
| --- | --- | --- |
| CEDAR | [f57f0327, generated template meta-schema](https://github.com/metadatacenter/cedar-model-validation-library/blob/f57f0327728164f080d25a048014dda84f0eb821/src/main/resources/template-meta-schema.json), blob `7495e47dd0c77f34daefe0ea8c0578daf7869caa` | Complete published meta-schema, with its top level checked against the earlier pinned `schema/template.json` fragment. |
| MIRcat | [3953ebe2, MIACA project-description schema](https://github.com/FAIRsharing/mircat/blob/3953ebe2f7d6447deaa9acb275b4c1fb82b7fd0f/miaca/schema/project_description_schema.json), blob `e09f41a6470bc0ca6b72b6a3b1dfe403977102ba` | One domain model plus exact `xref_schema.json` and `dbreference_schema.json` dependencies. |

The upstream [CEDAR instructions](https://github.com/metadatacenter/cedar-model-validation-library/blob/f57f0327728164f080d25a048014dda84f0eb821/README.md)
distinguish generated self-contained meta-schemas from source fragments and Java-specific
URI/IRI compatibility behavior. The experiment reuses those published schema bytes rather
than implementing another schema assembler. Registry retrieval is disabled; absent CEDAR
definitions, absent MIRcat dependencies and an unretained URL reference all fail locally.

Command: `python -m unittest tests.test_representation_schema_comparison -v`.
Local runtime: `jsonschema 4.26.0`, `referencing 0.37.0`. Final result: five tests pass,
including 25 explicitly expected schema observations: 13 accepted and 12 rejected.
These counts describe selected controls, not estimates of model accuracy or general coverage.
The test writes `target/coverage/representation-schema-comparison.json` after matching all
observations. It includes runtime, manifest/test/native-pack fixture hashes, per-case outcomes,
and explicit zero promotion/no round-trip/no native-service boundaries. The existing Python
coverage artifact retains this report without a new workflow or dependency. The
[local observation receipt](representation-schema-receipt-20261129.json) preserves the
initial passing outcomes and exact test/manifest hashes; hosted receipt verification is separate.

### Retained initial failure and format boundary

The first local run used `FormatChecker()` and matched 23 of 25 expectations. Two
invalid-URI controls were unexpectedly accepted: the CEDAR annotation `@id` and the MIRcat
nested reference `@id`. That installation's available format checkers were `color`, `date`,
`email`, `idn-email`, `idn-hostname`, `ipv4`, `ipv6`, `regex`, `time`, and `uuid`; `uri` and
`date-time` were absent. The repository pins plain `jsonschema` without its optional URI
format dependencies. An unavailable format checker did not enforce those annotations.

The final deterministic experiment explicitly supplies **no format checker** and records
both invalid-URI acceptances as an unevaluated format boundary. They are not upstream schema
defects and provide no evidence about CEDAR's Java validation. No existing validator was
changed, no custom URI implementation was added, and no format qualification is claimed.

## Observations and reuse decision

| Executed control | Observation | Decision |
| --- | --- | --- |
| CEDAR synthetic template and single-field violations | Baseline accepted; missing context, wrong model version, wrong context namespace, numeric UI-order entry and numeric annotation value rejected. | Reuse the existing template metadata, version, context, UI and annotation mechanisms when a future adapter is justified. |
| CEDAR held annotation | Changing `held` to `verified`, or dropping the annotation, remained schema-valid. | Annotation shape does not enforce StandardFlow evidence-state meaning or preservation. An explicit companion contract and native round-trip are still needed. |
| CEDAR UI linkage | A string naming a nonexistent field in the UI order remained schema-valid. | This generic meta-schema test does not qualify field/order referential integrity; native CEDAR structural checks remain untested. |
| MIRcat project and nested vocabulary reference | Baseline accepted; missing or empty process, non-array controls, non-string control item and nested reference missing ID rejected. | Reuse domain-field and vocabulary-reference modeling where applicable; this MIACA project model is not a reporting-obligation model. |
| MIRcat empty controls | Empty array accepted; the pinned array has `minLength`, not `minItems`. | This one schema does not impose a nonempty controls array through Draft-04 validation. Preserve the observed gap; do not generalize to all MIRcat models or edit the upstream snapshot. |
| Extra `standardflow_evidence` in either control | Structured companion accepted; replacing it with an integer also accepted. MIRcat also accepted a changed held status inside it. | Unknown extension acceptance is not a preservation guarantee. Keep source anchors, requirement IDs/order, rights and held-state enforcement under a separately qualified contract. |
| Direct native Standard Pack | Rejected by both schemas. | Neither tested object model is a drop-in Standard Pack wire format. This does not prove that a reviewed adapter or CEDAR template cannot represent the information. |

No new representation is justified by these controls. Preserve StandardFlow's existing
authority and exact companion evidence, and reuse the existing upstream mechanisms only
where their demonstrated constraints match the receiving requirement. The next comparator
gate is an actual native template/import/export exercise with explicit item identities,
ordering, source anchors and field-level rights/holds; format and JSON-LD behavior require
their own qualified runtime. T04.001–004 remain open. Searchright's receiving canary remains
in its existing Tracks 08/13 lane under #843, independent of this comparison.

## Verification and rollback

All original snapshot bytes and both synthetic fixture hashes are checked before execution;
a byte mutation is rejected. Five tests passed locally. The pre-change quick profile ran
67 Python tests with three skips and no failures, then stopped because local `cargo` is absent. Hosted exact-head
checks and independent review remain required. Remove the additive test, synthetic fixtures
and retained comparator snapshots to roll back; no production behavior or consumer pin changes.

The existing `scripts.review_source_receipts` diagnostic was run against a source-metadata
projection of the seven retained snapshot records: seven current records, no comparable prior
machine receipt, and no diagnostic findings. This diagnostic indexed the metadata and applied its configured rules without a baseline;
it does not independently validate snapshot hashes or licence interpretation. The separate
byte checks above establish snapshot identity. Schema semantics, format behavior and native
receiving-system qualification remain separate.
