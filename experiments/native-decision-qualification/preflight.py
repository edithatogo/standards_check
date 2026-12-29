"""Read-only qualification lookup for the frozen synthetic standards comparison."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import subprocess


SELECTOR_REVISION = "f07555443d26459ffb6412c210e59b44034e4f63"
SELECTOR_TREE = "e7389f6a13556aac6cf8d5bbd8e2aac60ca608d0"
SELECTOR_VERSION = "0.6.0"
SELECTOR_FILES = {
    "src/models_lang_decisions/__init__.py": "e48397fb47d37d32a8bd82ba80865d7551d51dccecbbedcdb559a4780c2259ac",
    "src/models_lang_decisions/qualification.py": "905b80bfdc889749beb2b03c38e0660340b269198d243c2fb190d9a94fb4aab6",
    "src/models_lang_decisions/contract.py": "6c609bbb03a8cd9c11990f2f3f495d6c84760a7b428a0c5c1326f7d01502ca89",
    "contracts/qualification-registry.schema.json": "1180b2d050637969f3e8001adfd03f6bd498cecbe1605667cd85b192eb484f48",
    "contracts/qualification-result-v2.schema.json": "ad8bc0785ad230caa106a72166455deda564f7682151d34bb584de9eb9509a92",
}
PROTOCOL_PATH = "contracts/examples/native-decision-development-v1.protocol.json"
PROTOCOL_SHA256 = "d56791d2c6a7b48cde0972625ab6c6247998152c3c43b439c4786b614bf5ee98"
FIXTURE_PATH = "contracts/examples/semantic-reconciliation-synthetic-v1.json"
FIXTURE_SHA256 = "55d1dd465c413a4d64890974de42a9719c63b7a711f8172eb70b35160b28c3d0"
TASK_ID = "standardflow-native-decision-development-v1"
RIGHTS_SCOPE = "standardflow_synthetic_standards_comparison_development"
MAX_JSON_BYTES = 4 * 1024 * 1024


class PreflightError(ValueError):
    """A source, input or evidence problem, distinct from a valid no-match result."""


def read_bounded(path, limit=MAX_JSON_BYTES):
    with path.open("rb") as source:
        raw = source.read(limit + 1)
    if len(raw) > limit:
        raise ValueError("input_too_large")
    return raw


def verified_selector():
    """Bind the existing shared implementation and schemas to received source."""
    try:
        import models_lang_decisions
        from models_lang_decisions import contract, qualification
    except ImportError:
        raise PreflightError("selector_unavailable") from None
    root = Path(qualification.__file__).resolve().parents[2]
    try:
        identity = subprocess.run(
            ["git", "-C", str(root), "rev-parse", "HEAD", "HEAD^{tree}"],
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
        )
        valid = (
            identity.returncode == 0
            and identity.stdout.splitlines() == [SELECTOR_REVISION, SELECTOR_TREE]
            and models_lang_decisions.__version__ == SELECTOR_VERSION
            and Path(contract.__file__).resolve() == root / "src/models_lang_decisions/contract.py"
            and Path(models_lang_decisions.__file__).resolve() == root / "src/models_lang_decisions/__init__.py"
            and all(hashlib.sha256(read_bounded(root / path)).hexdigest() == digest
                    for path, digest in SELECTOR_FILES.items())
        )
    except (OSError, ValueError, subprocess.SubprocessError):
        raise PreflightError("selector_identity_unavailable") from None
    if not valid:
        raise PreflightError("selector_identity_mismatch")
    return qualification, contract, root


def preflight(*, root, registry_root, hardware_id, runtime_id, as_of):
    """Validate local evidence and delegate all matching to models_lang."""
    if not all(isinstance(value, str) and value.strip() for value in (hardware_id, runtime_id, as_of)):
        raise PreflightError("query_invalid")
    qualification, contract, _ = verified_selector()
    root, registry_root = Path(root), Path(registry_root)
    try:
        original = read_bounded(root / PROTOCOL_PATH)
        fixture = read_bounded(root / FIXTURE_PATH)
    except OSError:
        raise PreflightError("consumer_identity_missing") from None
    except ValueError:
        raise PreflightError("consumer_identity_mismatch") from None
    if (hashlib.sha256(original).hexdigest() != PROTOCOL_SHA256
            or hashlib.sha256(fixture).hexdigest() != FIXTURE_SHA256):
        raise PreflightError("consumer_identity_mismatch")
    protocol = contract.decode_object(original)
    try:
        raw_registry = read_bounded(registry_root / "catalog/qualifications.json")
    except FileNotFoundError:
        raise PreflightError("registry_missing") from None
    except OSError:
        raise PreflightError("registry_unavailable") from None
    except ValueError:
        raise PreflightError("registry_invalid") from None
    try:
        registry = qualification.validate_registry(
            contract.decode_object(raw_registry, MAX_JSON_BYTES), registry_root
        )
    except (ValueError, OSError):
        # Includes the decoder's bounded decimal-integer rejection.
        raise PreflightError("registry_invalid") from None
    query = {
        "task_id": TASK_ID,
        "hardware_id": hardware_id,
        "runtime_id": runtime_id,
        "data_class": "synthetic",
        "rights_scope": RIGHTS_SCOPE,
        "as_of": as_of,
    }
    try:
        selection = qualification.select_qualified(registry, root=registry_root, **query)
    except contract.ContractError as error:
        query_errors = {"qualification_date", "qualification_snapshot_date_mismatch"}
        raise PreflightError("query_invalid" if str(error) in query_errors else "registry_invalid") from None
    except OSError:
        raise PreflightError("registry_unavailable") from None
    return {
        "schema_version": 1,
        "evidence_kind": "standardflow_qualification_registry_preflight",
        "profile": "standardflow-native-decision-qualification-v1",
        "status": "completed",
        "scope": "synthetic_development",
        "selector": {"repository": "edithatogo/models_lang", "revision": SELECTOR_REVISION,
                     "tree": SELECTOR_TREE, "version": SELECTOR_VERSION,
                     "source_files_sha256": dict(SELECTOR_FILES)},
        "protocol": {"protocol_id": protocol["protocol_id"], "sha256": PROTOCOL_SHA256,
                     "fixture_sha256": FIXTURE_SHA256, "planned_requests": protocol["planned_requests"],
                     "reference_status": protocol["reference_status"]},
        "registry_sha256": hashlib.sha256(raw_registry).hexdigest(),
        "query": query,
        "selection": selection,
        "inference_executed": False,
        "new_requests": 0,
        "scientific_qualification": False,
        "deployment_authorised": False,
        "canonical_packs_promoted": 0,
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--registry-root", type=Path, required=True)
    for name in ("hardware-id", "runtime-id", "as-of"):
        parser.add_argument("--" + name, required=True)
    args = parser.parse_args(argv)
    try:
        result = preflight(**vars(args))
    except PreflightError as error:
        reason = str(error)
        unavailable = reason.endswith(("_missing", "_unavailable"))
        print(json.dumps({"status": "unavailable" if unavailable else "invalid", "reason": reason}))
        return 2
    print(json.dumps(result, indent=2, sort_keys=True, allow_nan=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
