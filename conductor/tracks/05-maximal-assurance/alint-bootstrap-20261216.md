# Pinned alint bootstrap repair — 16 December 2026

Scope: T05.026/T05.037 and [#31](https://github.com/edithatogo/standards_check/issues/31).
The existing repository-health job failed before linting because its pinned composite
action downloads `install.sh` from the former owner's raw-content address.

## Verified source and correction

The GitHub API redirects `asamarts/alint` to repository ID `1214597864`, whose
current full name is `zeropier/alint`. The original action remains pinned to
[`465e70c48ec13774c8cb3bb58856b58b71e3a93d`](https://github.com/zeropier/alint/commit/465e70c48ec13774c8cb3bb58856b58b71e3a93d).
Its `action.yml` embeds the old raw URL, so changing the action owner alone would
leave the failing download unchanged.

The workflow now downloads the same upstream installer bytes from the new owner's
immutable commit URL, checks their SHA-256 before execution, installs the same
`v0.23.0` release and invokes the existing `.alint.yml` configuration. Both shell
steps propagate errors. Permissions, triggers, runner hardening and lint rules
remain in force. The download has HTTPS-only redirects, size/time bounds and a
fixed source revision.

| Evidence | Exact identity |
| --- | --- |
| Pinned upstream action blob | `24df25bc9db0dc09d83e166c5ad403c9b46784db` |
| Pinned upstream installer blob | `dec96d896a6b23385a98fedba4ebb79384da3b27` |
| Installer SHA-256 | `df46af8f623d1a86f67d179d5c3de2117fcec4e515bbdce7c16582969ff60341` |
| Installed Linux archive SHA-256 | `31963e2a5eb2a8bae5558a0cd168a021f03c905c67fba0b02cd8ecae664c7140` |
| Observed binary version | `alint 0.23.0 (465e70c48ec1, built 2026-11-22)` |

The unmodified upstream installer verified the release archive checksum. Its
cosign verification behavior is unchanged: it verifies when a supported cosign
is present, and its documented fallback remains when cosign is absent. No skip
flag was added. Cosign was absent in this local execution; this receipt therefore
does not claim a locally verified release signature.

[Dependabot #207](https://github.com/edithatogo/standards_check/pull/207) retains
ownership of its grouped action upgrades, including alint `v0.24.0`. This repair
does not adopt that release. The overlapping workflow hunk will need reconciliation
when that proposal is updated.

## Local verification and limits

Four new offline bootstrap regressions first failed against the old workflow and
then passed against the repair. They exercise the checked-in shell, verify that
a changed installer is rejected before execution, and preserve a nonzero lint
exit. The actual pinned installer completed successfully, and the installed
alint command returned zero on this checkout. Existing advisory whitespace
notices, including local virtual-environment files, were not suppressed.

`zizmor --offline .github/workflows/repository-health.yml` and `git diff --check`
passed. The pre-change `make quick` Python portion passed 67 tests with three
skips; the Rust formatting portion could not start because Cargo is unavailable
in this environment. This is not a complete quick-profile result.

The later full Python invocation could not write its log after the shared
temporary volume filled (exit 120); the execution environment then disconnected.
No full-suite result is claimed for this increment. Foundation, pack, artifact
and offline Conductor link validators completed successfully before disconnect.

Protected hosted and receiving-main results must be observed on the published
revision. This bootstrap correction does not close independent scientific,
release, offline-runner or updater-handover gates.
