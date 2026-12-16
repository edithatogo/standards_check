"""Export and evaluate the frozen synthetic trial through the shared native contract."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from models_lang_decisions.contract import (
    decode_object,
    request_bytes,
    validate_bundle,
    validate_run,
)

from . import hosted_specialist_development as hosted
from . import lfm_development as lfm

PROTOCOL_PATH = "contracts/examples/native-decision-development-v1.protocol.json"
PROTOCOL_SHA256 = "d56791d2c6a7b48cde0972625ab6c6247998152c3c43b439c4786b614bf5ee98"
MAX_FILE_BYTES = 40 * 1024 * 1024


def encode_json(value):
    """Preserve question and criteria order in every request."""
    return (json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n").encode("utf-8")


def build_bundle(root, model):
    """Bind the existing blinded requests to immutable task and checkpoint identities."""
    protocol_bytes = (root / PROTOCOL_PATH).read_bytes()
    if hashlib.sha256(protocol_bytes).hexdigest() != PROTOCOL_SHA256:
        raise ValueError("unqualified native development protocol")
    protocol = decode_object(protocol_bytes, 65_536)
    plan = hosted.plan_decision_trial(root, model)
    if len(plan["requests"]) != protocol["planned_requests"]:
        raise ValueError("frozen native development denominator mismatch")
    expected_questions = request_bytes({"questions": protocol["questions"]})
    requests = []
    for row in plan["requests"]:
        request = row["body"]
        if request_bytes({"questions": request["questions"]}) != expected_questions:
            raise ValueError("frozen native development question order mismatch")
        raw = request_bytes(request)
        if len(raw) > 32_768:
            raise ValueError("frozen native development request exceeds limit")
        requests.append(
            {
                "case_id": row["case_id"],
                "request_sha256": hashlib.sha256(raw).hexdigest(),
                "request": request,
            }
        )
    return validate_bundle(
        {
            "schema_version": 1,
            "evidence_kind": "native_decision_request_bundle",
            "protocol_id": protocol["protocol_id"],
            "protocol_sha256": PROTOCOL_SHA256,
            "fixture_sha256": hosted.FIXTURE_HASH,
            "candidate_id": model,
            "checkpoint_revision": hosted.DECISION_CHECKPOINTS[model]["revision"],
            "data_class": "synthetic",
            "requests": requests,
        }
    )


def evaluate_saved(root, bundle_bytes, run_bytes):
    """Evaluate complete saved evidence; perform no model call or runtime admission."""
    bundle = validate_bundle(decode_object(bundle_bytes, MAX_FILE_BYTES))
    expected = build_bundle(root, bundle["candidate_id"])
    # validate_bundle checks each order-sensitive request digest before equality.
    if bundle != expected:
        raise ValueError("saved bundle differs from the frozen native development trial")
    run = validate_run(bundle, decode_object(run_bytes, MAX_FILE_BYTES))
    bundle_sha256 = hashlib.sha256(bundle_bytes).hexdigest()
    if run["provenance"].get("bundle_sha256") != bundle_sha256:
        raise ValueError("saved run bundle file hash mismatch")
    if run["execution_mode"] == "preflight":
        raise ValueError("preflight is not a saved response measurement")
    _, references = hosted.frozen_decision_cases(root)
    direct, directional, records = {}, {}, []
    errors = 0
    for record in run["records"]:
        case_id = record["case_id"]
        if record["status"] == "error":
            errors += 1
            direct[case_id] = directional[case_id] = "abstain"
            answers, usage = None, {}
        else:
            normalized = record["normalized"]
            direct[case_id], directional[case_id], _ = lfm.decision_vote(normalized)
            answers, usage = normalized["answers"], normalized["usage"]
        records.append(
            {
                "case_id": case_id,
                "request_sha256": record["request_sha256"],
                "status": record["status"],
                "error": record.get("error"),
                "direct": direct[case_id],
                "directional": directional[case_id],
                "answers": answers,
                "usage": usage,
            }
        )
    return {
        "schema_version": 1,
        "evidence_kind": "native_decision_development_evaluation",
        "status": "evaluated_saved_responses",
        "protocol_id": bundle["protocol_id"],
        "protocol_sha256": bundle["protocol_sha256"],
        "fixture_sha256": bundle["fixture_sha256"],
        "candidate_id": bundle["candidate_id"],
        "checkpoint_revision": bundle["checkpoint_revision"],
        "executed_checkpoint_revision": None,
        "bundle_sha256": bundle_sha256,
        "run_sha256": hashlib.sha256(run_bytes).hexdigest(),
        "source_execution_mode": run["execution_mode"],
        "source_inference_executed": run["inference_executed"],
        "inference_executed": False,
        "new_requests": 0,
        "evaluated_records": len(records),
        "error_records": errors,
        "reference_status": "consumed_synthetic_development",
        "relation_orientation": "legacy-B-relative-to-A",
        "qualification_status": "unqualified",
        "scientific_qualification": False,
        "canonical_packs_promoted": 0,
        "summary": {
            "direct": lfm.metrics(references, direct),
            "directional": lfm.metrics(references, directional),
        },
        "records": records,
    }


def read_bounded(path):
    with path.open("rb") as stream:
        raw = stream.read(MAX_FILE_BYTES + 1)
    if not raw or len(raw) > MAX_FILE_BYTES:
        raise ValueError("saved native decision evidence exceeds file limit")
    return raw


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--output", type=Path, required=True)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--export-model", choices=list(hosted.DECISION_CHECKPOINTS))
    mode.add_argument("--evaluate-run", type=Path)
    parser.add_argument("--bundle", type=Path)
    args = parser.parse_args()
    if args.export_model:
        if args.bundle is not None:
            parser.error("--bundle applies only to --evaluate-run")
        result = build_bundle(args.root, args.export_model)
    else:
        if args.bundle is None:
            parser.error("--evaluate-run requires the original --bundle")
        result = evaluate_saved(
            args.root, read_bounded(args.bundle), read_bounded(args.evaluate_run)
        )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("xb") as stream:
        stream.write(encode_json(result))


if __name__ == "__main__":
    main()
