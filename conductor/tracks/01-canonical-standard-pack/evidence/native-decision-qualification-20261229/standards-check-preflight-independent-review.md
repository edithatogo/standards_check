# Independent review: StandardFlow qualification preflight

Date: 29 December 2026. Reviewer: `/root/consumer_d03`, independent of the
implementation author `/root/science_reconciliation`.

## Disposition

**No unresolved substantive finding in the reviewed five-path source candidate.**
One required reliability finding, R1 below, was reproduced independently,
repaired by the author with a failing regression, and independently rechecked.
This is source and authored compatibility acceptance. Hosted checks, ordinary
protected receiving and receiving-main verification remain outstanding. It is
not native execution, task qualification, registry authentication, model/data
permission or deployment authorization.

The received registry metadata produces an explicit `no_match`: 15 excluded
records, zero eligible records and `execution_authorised: false`. This is an
eligibility lookup, not a replay or scoring of their native observations.

## Scope and frozen identities

Repository: `edithatogo/standards_check`.
Received base commit: `feb1e3aff0444ccd22a06fde1eb501cabbe59b0a`.
Base tree: `f6fe61d024101b48a4eed7474a0b75706df2a16f`.
The candidate consists of uncommitted changes against that base; the base is not
represented as a candidate or receiving commit.

| Reviewed path | Final SHA256 |
| --- | --- |
| `experiments/native-decision-qualification/preflight.py` | `25520d6eddd971033e3ebcaacfa12d55f9fd45a76e7ba283d9b4b393bac68e4d` |
| `experiments/native-decision-qualification/test_preflight.py` | `e1f589d5c5f583e56b5cde1d8934e746b7c9ba104ecb79c2afbcfc40fdc28578` |
| `experiments/native-decision-qualification/README.md` | `cd87952a81d276cc3adcf77d4b888fb8a9acf43411610042fad97b04b4fc68bd` |
| `.github/workflows/native-decision-qualification.yml` | `ac966eaef9015346add136a3848992336b3be12840f5110a9f917c1fa900acfc` |
| `conductor/tracks/01-canonical-standard-pack/plan.md` | `29b666070e99173c95c05e60724522c17f3b2887a4301539f75b6f2c524bf772` |

I independently recomputed SHA256 and Git blob identities for all five paths,
and compared seven preserved paths directly with the base Git objects. The
Track 01 change is append-only. The new README's three relative links resolve.

Read context: repository `AGENTS.md`, `CONTRIBUTING.md`, Conductor index/workflow,
affected Track 01 history and T01.063–064 ownership, Conductor router, optional
human review policy, source-reconciliation review skill, and applicable Ponytail
and code-review guidance. The exact upstream Conductor submodule is not
materialized in this sparse worktree; its router and repository instructions
were available. No new roadmap or compulsory human approval was introduced.

## Implementation and scientific boundaries

The adapter delegates record validation and eligibility to the real
`models_lang_decisions.qualification.validate_registry` and `select_qualified`.
It does not implement a second selector, evaluator, classifier or scoring layer.
The received source is exactly:

- Revision `f07555443d26459ffb6412c210e59b44034e4f63`.
- Tree `e7389f6a13556aac6cf8d5bbd8e2aac60ca608d0`.
- Package version `0.6.0`.
- Explicit byte pins for the package initializer, qualification module, contract
  module and the registry-v1/result-v2 schemas.

I independently verified the actual checkout identity and all five shared
source/schema hashes, in addition to the adapter's own checks. No new inference
or statistical dependency is installed. An arbitrary installed wheel is not
accepted as this exact source checkout.

The fixed task, `synthetic` data class and development rights-scope string are
passed unchanged to the shared selector. Hardware/runtime identifiers and the
snapshot date must be supplied explicitly. The real selector enforces exact
task/runtime/hardware/data/rights matching, local execution mode, passing task
scope, validity and invalidation rules. Functional-only records cannot satisfy
this query. The adapter does not invent a different threshold or interpret the
scope string as a grant of rights.

Authored positive records exercise matching without creating scientific
evidence. Every successful lookup still returns no inference, no new requests,
no new scientific qualification, no deployment authority and no canonical-pack
promotion; the shared selection also reports no execution authorization.

The README correctly states that structural validation and hash-bound local
evidence do not authenticate an arbitrary registry export. The consumer retains
ground-truth, task acceptance and deployment ownership. Its 36 already-consumed
development requests are not relabelled as an independent holdout. The optional
lane does not receive these different native reports through an RS D03 profile.

## Reliability finding and resolution

### R1 — required, resolved: decoder rejection escaped the CLI contract

At initial module SHA256
`3ee9404a7ce5742c76843e08ca50d4e1ffc288bb256c3a2c1d7101824d16859f`,
an authored 5,019-byte registry input containing an oversized decimal integer
raised ordinary `ValueError` from the pinned JSON decoder. The adapter caught
`ContractError` and `OSError` at this boundary, so this rejection escaped its
documented structured `invalid` / exit-2 outcome. Other independently checked
invalid input forms returned `registry_invalid` as intended. This was an error
reporting defect; it did not admit a model or grant authority.

The author added a CLI regression, observed the failure, and changed only the
existing registry decode/validation catch to `ValueError` plus `OSError`.
`ContractError` is already a `ValueError` subclass. The parser's numerical limit,
shared source pin, selector rules and evidence predicates were not changed.

I independently reproduced the repaired CLI regression and repeated all seven
bounded invalid-input cases: duplicate keys, nonfinite values, invalid UTF-8,
list-shaped root, excessive nesting, the decimal conversion rejection and an
input exceeding the byte bound. Each now raises the stable
`PreflightError("registry_invalid")`; the new CLI regression verifies the exact
JSON result and exit code 2.

The existing tests separately retain missing registry, changed evidence, stale
date, missing/changed consumer identity and selector identity outcomes. The
second evidence validation remains active; changing evidence between validation
and selection is rejected. A later evidence read error is reported unavailable.
No fallback to an eligible or successful lookup is added.

## Workflow and compatibility review

The new workflow has automatic pull-request/push paths and manual dispatch. Its
only repository permission is `contents: read`; both checkouts disable credential
persistence and submodules. It uses already-present exact Actions pins, the
exact f075 source checkout and a separate `PYTHONPATH`. Commands run standard
library fixture tests and a metadata-only no-match query. There is no model
runtime installation, model invocation, saved-response evaluator, repository
write, release or deployment command. The artifact step preserves only the
preflight metadata, including the intentionally authored hardware/runtime
query; these identifiers do not describe or qualify the GitHub runner.

These seven paths remain byte-identical to the received base:

- `.github/workflows/ci.yml`.
- `scripts/native_decision_development.py`.
- `scripts/hosted_specialist_development.py`.
- `contracts/examples/native-decision-development-v1.protocol.json`.
- `contracts/examples/semantic-reconciliation-synthetic-v1.json`.
- `requirements/python-tests.txt`.
- `requirements/ci-python312-linux-x86_64.lock.txt`.

In particular, the existing Assurance checkout still pins
`ae72bcc2c39e2ea91319af5b11e29d69547ec987`. The protocol remains SHA256
`d56791d2c6a7b48cde0972625ab6c6247998152c3c43b439c4786b614bf5ee98`
and the fixture remains SHA256
`55d1dd465c413a4d64890974de42a9719c63b7a711f8172eb70b35160b28c3d0`.
The original question order, orientation, thresholds, denominator and execution
restrictions are not modified. T01.063–064 retain their open scientific gates.

## Independently reproduced checks

Environment: CPython 3.12.16, pytest 9.0.3. This is the available focused
compatibility environment, not the complete pinned StandardFlow CI environment.
Both commands used `PYTHONDONTWRITEBYTECODE=1`,
`PYTEST_DISABLE_PLUGIN_AUTOLOAD=1`, the exact received f075 `src` on `PYTHONPATH`,
and the candidate worktree as the working directory.

```sh
python -B -m pytest -q --tb=short -p no:cacheprovider \
  tests/test_native_decision_development.py \
  experiments/native-decision-qualification/test_preflight.py
```

Result: **45 passed, 13 subtests passed**, 0.75 seconds, exit 0.

```sh
python -B -m unittest discover \
  -s experiments/native-decision-qualification -p 'test_*.py' -v
```

Result: **13 tests passed**, 0.112 seconds, exit 0. These are the same new tests
through the actual optional workflow entry point, not 13 additional cases.

Additional checks: seven independent invalid-input cases; exact source/schema
and preserved-base identities; README link resolution; existing Actions pin
reuse; append-only track change; `git diff --check`, all passed.

The original registry metadata-only lookup used bytes SHA256
`915381ccc00087fdd19bf547959d65d5492773f9c607208bf60b8dcb485cdb0b`.
It returned `no_match`, 15 excluded records, zero eligible records and no
execution authority. No performance metric was recomputed or claimed.

The separate workflow-inventory pytest could not collect in this focused
environment because `yaml` / PyYAML is not installed. Its policy and the new
workflow were read directly. This is an explicit validation limitation, not a
passing inventory test. Full locked dependency, actionlint/workflow policy,
repository CI and receiving-main checks remain the integrator's gates. I did
not install dependencies or alter those gates to obtain a pass.

## Review records and remaining gates

Independent records in the coordinator's `agent-reports` directory:

- `standards-check-preflight-independent-identities.json`: initial candidate and
  preserved-file identities.
- `standards-check-preflight-independent-negative-cases.json`: initial R1
  observation and six correctly rejected cases.
- `standards-check-preflight-independent-final-identities.json`: final five
  candidate identities and seven preserved base-file hashes.
- `standards-check-preflight-independent-final-checks.json`: repaired negative
  cases, shared-source byte proof and metadata-only no-match result.
- `standards-check-preflight-independent-static-checks.json`: link/workflow/pin
  checks and the explicit inventory-test environment limitation.
- `standards-check-preflight-independent-compatibility.log` and
  `standards-check-preflight-independent-workflow-unittest.log`: actual final
  independent command output.

The author retains the initial failing and repaired regression logs separately.
No historical failure was rewritten. I made no edits to the five author-owned
paths and performed no remote mutation, model execution or saved-response
scoring. The receiving commit must be observed after ordinary protected
integration; this review supplies no invented candidate, receiving or deployment
identity.
