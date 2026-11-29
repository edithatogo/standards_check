# Pinned representation schema snapshots

These are unmodified upstream schema and licence bytes for the bounded offline
comparison in `tests/test_representation_schema_comparison.py`. Exact repository
revisions, source paths, Git blobs and SHA-256 digests are in [provenance.json](provenance.json).
Synthetic fixture hashes and the CEDAR fixture's licensed derivation are also recorded there.

- CEDAR: `metadatacenter/cedar-model-validation-library` at
  `f57f0327728164f080d25a048014dda84f0eb821`. Preserve [its full licence](cedar/LICENSE.txt)
  with the schemas and derived fixture. The small `template.json` is an assembly
  fragment; the same-revision `template-meta-schema.json` is the upstream generated,
  self-contained schema used for execution. The test checks their top-level correspondence.
- MIRcat: `FAIRsharing/mircat` at `3953ebe2f7d6447deaa9acb275b4c1fb82b7fd0f`,
  under [BSD-3-Clause](mircat/LICENSE). Retain the MIACA project-description schema
  and its complete two-file reference closure. Its original trailing whitespace
  and missing final newlines are intentional byte-preservation, not formatter ownership.

These files belong under retained Conductor evidence, which existing formatting hooks
already exclude. Do not normalize, edit or silently replace them. All references resolve
only from these local resources; missing resources fail without network retrieval.

The comparison executes Draft-04 structural constraints using the existing Python
`jsonschema` package. Format validation, CEDAR Java-specific checks, template editing,
JSON-LD processing, native services and import/export round-trips are not qualified.
See [the observations and reuse decision](../representation-schema-comparison-20261129.md).
