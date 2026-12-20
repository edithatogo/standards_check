# Bounded Python CI hash closure candidate

Owner: Track 05 T05.043 / #30 and #116. The ordinary Ubuntu 24.04 x86_64 Python 3.12 coverage job is the first bounded target. Do not claim hash closure for every runtime or use this wheel lock on other platforms.

The exact source is receiving-main artifact [14959741096](https://github.com/edithatogo/standards_check/actions/runs/45476330311/artifacts/14959741096) at `bd28f4d5dfcac63fd14a7fc08337835cfe0d6760`; the downloaded archive SHA-256 `2ed6506823b7a00fb10b3730d7ba628d8c8725a0e8f4c3e4cb44c0aa6847221a` matched the GitHub API and all internal SHA256SUMS verified. The three install reports (Python tests, legacy and assurance tools) contain 50, 30 and 21 wheel records respectively, all with SHA-256; their deduplicated union is 90 distinct distribution identities with identical versions/hashes for overlaps. No new direct dependency or version is proposed. The lock is mechanically the sorted, normalized name/version/hash union. The expected lock SHA-256 is `ca49dadb39278824e9c51a582b1a3ccefc456a49a96a8ef593555bc1430fb87c`.

The three portable profiles remain the dependency declarations. A native SHA-256 manifest binds their exact bytes to this platform lock; source-profile changes must be accompanied by a reviewed regenerated lock and manifest. Use native pip hash checking and binary-only resolution in a fresh virtual environment, then `pip check` and an offline dry run against all three profiles. Retain the installed environment, install report, interpreter/bootstrap-pip version, lock hashes, unchanged serial coverage and normal negative-control/CI receipts. No shared executable caches or new lock resolver. The actual combined install has not yet run; three isolated inventory observations do not prove the union is executable.

For subsequent review, validate the actual downloaded wheel hashes and installed identities against the lock, ensure protected coverage and negative tests still pass, and compare setup time only as an exploratory observation (not a controlled speed claim). Deliberately stale profile checksums, wrong wheel hashes and missing closure members must fail rather than fall back to unconstrained installation. Do not edit the frozen legacy application. The optional language-reference installation, other Python lanes, OS packages and interpreter/bootstrap pip, native builds, release artifacts and updater handover remain distinct and not covered by this candidate. No scientific or public-release qualification is implied.

## Independently verified initial 90-wheel execution

Initial candidate head `7bad5ac1146098fdfe7588ea9c7c7fe036a00518`, tested merge `efc7d25dbd1ca6ee35afc60226459c2d06544da9`, [run 45491732153](https://github.com/edithatogo/standards_check/actions/runs/45491732153), [coverage artifact 14966042462](https://github.com/edithatogo/standards_check/actions/runs/45491732153/artifacts/14966042462). Downloaded archive SHA-256 `2479b2d6b1c65a5af2ed729c2b9bb54bcfd2d15acb6dadbe9209256e79a21f9e` matches API, exact commit and XML report hash verified. The native clean install report contains exactly 90 wheels with recorded SHA-256, no source builds, and the installed freeze contains exactly 90 pins. Independent name/version/hash set comparison to the source three profile install reports was identical. Native pip check and offline direct-profile dry run passed. The serial suite passed 638 tests with three optional skips and 7,741/8,521 combined opportunities (90.8461%), identical to previous main; elapsed 29.74 seconds is uncontrolled. Local synthetic offline negative probes on CPython 3.13.5/pip 25.1.1 demonstrated successful complete hash closure, rejection of an incorrect wheel hash, rejection of an unhashed transitive requirement and rejection of a stale input-profile digest. These validate the native mechanisms, not independent reproduction of the complete Linux CPython 3.12 installation. No protected gate or model scope changed.

## Production candidate: 92-wheel closure plus qualified test execution

The separate controlled [trial record](../../../docs/research/frontier-evaluation-20261125.md) passed the predeclared criteria with median 34.2338% faster regression execution; exact per-file coverage and JUnit sets conserved. Add only the two independently verified test-wheel pins, pytest-xdist 3.8.0 and execnet 2.1.2, to the portable tests manifest and Linux hash closure. The new expected lock SHA-256 is `6ed2fbe1d72966f987d1236b9d3b53706fbec8251cc0f24c07471e8457c133aa`. Recompute the source profile digest. Use exactly two workers, file scheduling, no worker restarts and hash seed zero on the ordinary regression step; keep the validator and full coverage floor unchanged. The 90-wheel isolated serial installation and the parallel trial retain separate exact receipts. The new 92-wheel production candidate requires its own clean installation, exact coverage, complete protected checks and receiving-main acceptance.

The recovered Scorecard [SARIF archive](https://github.com/edithatogo/standards_check/actions/runs/45490776234/artifacts/14966081581), SHA-256 `f2ca0c4d4a1b3dd4602d141f510f5c3e7379089d5c70523f2dd96c30b7d94cc5`, independently matched its API digest at main 00be7b1. The supplementary scan executed and reported 16 unhashed pip-command diagnostics, one historical SAST diagnostic and owner-review/badge diagnostics. Its success is not a clean score or guaranteed future availability. This bounded lock addresses one ordinary Python job, not all findings. Optional reference, other lanes, release and offline-security work remain open.

## PR #202 native regeneration — 2026-12-17

The updated declarations now have a coordinated 92-wheel native pip closure and
input manifest. The [execution receipt](python-ci-hash-closure-repair-20261217.json)
records input head `1e9f6ece75f9f9b32a5ee32a0da1b134a80a69e4`, CPython 3.12.16 and pip 26.3.
Resolution was limited to CPython 3.12 x86_64 manylinux tags compatible with
Ubuntu 24.04's glibc 2.39 or older.

Native pip resolved the combined declarations and three constrained profile
reports with identical normalized distribution/version/hash unions. Actual wheel
bytes and metadata matched the lock. A fresh environment passed binary-only
hash-checked installation, pip check and offline dry runs against all three
profiles. Stale input digests, a wrong wheel hash and a missing closure member each
failed as required. The Python component of `make quick` passed 67 tests with
three optional skips. Full `make quick` was not completed because the local Rust
toolchain was unavailable.

Lock SHA-256: `825253b8a875bb02444745940ce528998e9f24da7171da23d0a77a71967345ad`.
Manifest SHA-256: `23e6fdb5118f339d8dce82ef1e9ca6acf4a1a130b58195ca38cc9eda2d036aa0`.

The native installation host was Debian Linux with glibc 2.41. Ubuntu coverage,
protected/inventory checks and receiving-main acceptance remain required on the
actual committed head. Test settings, coverage floors, the frozen legacy
application and scientific acceptance boundaries were not changed.
