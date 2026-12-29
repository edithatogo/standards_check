# Native decision qualification preflight

This optional offline lane asks the shared `models_lang` registry whether it contains task-qualified
evidence matching StandardFlow's existing synthetic standards-comparison development scope. It calls
the existing deterministic selector and returns its exact eligibility and exclusion results. It does
not run a model, evaluate saved answers, choose a new threshold, or promote a canonical pack.

Ownership stays with T01.063–064 / #111/#158 and Track 05. StandardFlow owns the task, references and
operational acceptance. `models_lang` owns its qualification records and selector. This lookup does
not authenticate an arbitrary registry export or create a scientific approval from its contents.

## Frozen inputs and separate dependencies

The optional lane uses received `models_lang` revision
`f07555443d26459ffb6412c210e59b44034e4f63`, tree
`e7389f6a13556aac6cf8d5bbd8e2aac60ca608d0`, package version **0.6.0**.
It verifies the imported checkout's commit and tree, the package/selector/contract bytes, and the
versioned registry-v1/result-v2 schema bytes. A different or unavailable identity fails explicitly.
This requires an exact source checkout; an unbound installed wheel is insufficient for this lane.

The existing Assurance job retains `ae72bcc2c39e2ea91319af5b11e29d69547ec987` for its original native
decision parser. Neither that pin nor its experiment changes. No global dependency file is updated,
and this optional job uses only Python 3.12's standard library plus the pinned shared source.

The existing [native protocol](../../contracts/examples/native-decision-development-v1.protocol.json)
remains SHA256 `d56791d2c6a7b48cde0972625ab6c6247998152c3c43b439c4786b614bf5ee98`.
The existing [synthetic fixture](../../contracts/examples/semantic-reconciliation-synthetic-v1.json)
remains SHA256 `55d1dd465c413a4d64890974de42a9719c63b7a711f8172eb70b35160b28c3d0`.
Both original byte identities are checked before lookup. All **36 planned requests**, question
ordering, legacy B-relative-to-A orientation and original thresholds remain frozen. These are
already-consumed development examples, not an independent holdout.

## Read-only query

Use a separate checkout of the received source. Set `PYTHONPATH` only for this optional command:

```sh
PYTHONPATH=/path/to/models_lang-f075/src python -B \
  experiments/native-decision-qualification/preflight.py \
  --registry-root /path/to/models_lang-f075 \
  --hardware-id "$DECLARED_HARDWARE_ID" \
  --runtime-id "$DECLARED_RUNTIME_ID" \
  --as-of 2026-12-29
```

Hardware and runtime identifiers are required exact query values. Supply the identifiers for the
configuration under review; no inference, normalization or default runtime is introduced. The fixed
task is `standardflow-native-decision-development-v1`, data class is `synthetic`, and requested rights
scope is `standardflow_synthetic_standards_comparison_development`. This scope names the intended
benign development use; it grants no model or data permission. The shared selector also requires
local execution evidence. Consumer execution approval remains a separate decision.

The registry snapshot date must equal the explicitly requested `--as-of` date. Its original bytes
and hash-bound evidence are validated by the shared contract. An older export cannot establish the
absence of newer invalidations. Refreshing a registry or dependency pin needs a separate reviewed
revision; this command never downloads, updates or repairs evidence.

Output goes to standard output. Input files are unchanged. Outcomes are:

| Outcome | CLI result | Meaning |
|---|---|---|
| Valid registry with no eligible record | Exit 0; `status: completed`, `selection.status: no_match` | Lookup succeeded; evidence is insufficient for an exact task match. |
| Valid matching records | Exit 0; `selection.status: matched` | Original records are returned for review, with `execution_authorised: false`. |
| Missing registry or identity evidence | Exit 2; `status: unavailable`, a specific reason | No lookup result is claimed. |
| Changed identity, invalid registry/evidence or invalid query | Exit 2; `status: invalid`, a specific reason | The supplied inputs cannot support this lookup. |

Functional-only records cannot satisfy the task query. Task, hardware, runtime, data/rights scope,
validity and invalidation exclusions come from `models_lang`, with no second selector or scoring
implementation. Any matched record still needs the consumer's actual task acceptance and deployment
decision. Every preflight reports no inference, no new requests, no new scientific qualification,
no deployment authority and zero canonical packs promoted.

## Authored compatibility checks

```sh
PYTHONPATH=/path/to/models_lang-f075/src python -B -m unittest discover \
  -s experiments/native-decision-qualification -p 'test_*.py' -v
```

The positive and negative records in these tests are explicitly authored software fixtures stored
in temporary directories. They are not native results, independent labels or qualification records.
Tests call the real pinned selector for exact matching, functional-only exclusion, expired/invalidated
or hosted evidence, unchanged input bytes and explicit error/no-match outcomes.

The separate [workflow](../../.github/workflows/native-decision-qualification.yml) uses the existing
pinned Actions and read-only contents permission. It installs no model runtime and performs no model
execution. Its retained `no-match-fixture.json` uses the deliberately authored query identifiers
`authored-cpu` and `authored-runtime`; these do not identify or qualify the GitHub runner. The received
registry has no passing task qualification for this consumer. The original 36-case native evaluator
and historical receiving evidence remain separate.

## Receiving and rollback

Local source checks do not close hosted CI, protected receiving, independent scientific references
or deployment gates. The integrator must review the exact candidate, run the applicable existing
checks and this optional job, and retain the received commit and results in the existing track.
No 0.7.0 functionality is required. A future repin must update the explicit source/schema identities
and rerun compatibility checks without altering the historical native protocol.

Rollback removes this optional directory/workflow and its additive track entry. It does not change
the production Rust contracts, original parser pin, model execution conditions or frozen records.
