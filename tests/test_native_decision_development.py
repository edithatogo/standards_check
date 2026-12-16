"""Offline integration with the real shared native decision response contract."""

import copy
import hashlib
import json
import subprocess
import sys
from pathlib import Path

import pytest
from models_lang_decisions.contract import request_bytes, validate_bundle, validate_run
from models_lang_decisions.runner import run_bundle

from scripts import hosted_specialist_development as hosted
from scripts import native_decision_development as native

ROOT = Path(__file__).resolve().parents[1]
MODELS = list(hosted.DECISION_CHECKPOINTS)


def response_for(request, confidence=0.99):
    answers = {}
    for name, question in request["questions"].items():
        keys = list(question["criteria"])
        selected, probability = ("equivalent", 0.94) if name == "relation" else ("yes", 0.9)
        probabilities = {
            key: probability if key == selected else (1 - probability) / (len(keys) - 1)
            for key in keys
        }
        answers[name] = {
            "type": "choice", "choice": selected, "probabilities": probabilities,
            "confidence": confidence,
        }
    return {"model": request["model"], "answers": answers, "usage": {"input_tokens": 12, "output_tokens": 3}}


def sample_run(bundle, bundle_bytes):
    return {
        "schema_version": 1,
        "evidence_kind": "native_decision_run",
        **{key: bundle[key] for key in (
            "protocol_id", "protocol_sha256", "fixture_sha256", "candidate_id",
            "checkpoint_revision", "data_class",
        )},
        "execution_mode": "replay",
        "inference_executed": False,
        "qualification_status": "unqualified",
        "runtime": {"runtime_id": "unit-fixture-only"},
        "provenance": {"bundle_sha256": hashlib.sha256(bundle_bytes).hexdigest()},
        "records": [
            {
                "case_id": row["case_id"],
                "request_sha256": row["request_sha256"],
                "status": "response",
                "response": response_for(row["request"]),
                "error": None,
                "latency_ms": None,
            }
            for row in bundle["requests"]
        ],
    }


def prepared():
    bundle = native.build_bundle(ROOT, MODELS[0])
    raw = native.encode_json(bundle)
    return bundle, raw, sample_run(bundle, raw)


@pytest.mark.parametrize("model", MODELS)
def test_export_uses_same_36_blinded_native_requests_and_exact_identity(model):
    bundle = native.build_bundle(ROOT, model)
    plan = hosted.plan_decision_trial(ROOT, model)
    assert validate_bundle(bundle) == bundle
    assert len(bundle["requests"]) == 36
    assert bundle["data_class"] == "synthetic"
    assert bundle["checkpoint_revision"] == hosted.DECISION_CHECKPOINTS[model]["revision"]
    assert bundle["fixture_sha256"] == hosted.FIXTURE_HASH
    assert bundle["protocol_sha256"] == hashlib.sha256(
        (ROOT / native.PROTOCOL_PATH).read_bytes()
    ).hexdigest()
    serialized = json.loads(native.encode_json(bundle))
    for actual, prior, decoded in zip(
        bundle["requests"], plan["requests"], serialized["requests"], strict=True
    ):
        assert actual["case_id"] == prior["case_id"]
        assert request_bytes(actual["request"]) == request_bytes(prior["body"])
        assert request_bytes(decoded["request"]) == request_bytes(prior["body"])
        assert actual["request_sha256"] == hashlib.sha256(request_bytes(prior["body"])).hexdigest()
        assert "reference" not in actual["request"]
        assert "case_id" not in actual["request"]
    assert native.build_bundle(ROOT, model) == bundle


def test_request_order_changes_digest_and_cannot_change_frozen_trial():
    bundle, raw, run = prepared()
    changed = copy.deepcopy(bundle)
    row = changed["requests"][0]
    criteria = row["request"]["questions"]["relation"]["criteria"]
    row["request"]["questions"]["relation"]["criteria"] = dict(reversed(list(criteria.items())))
    row["request_sha256"] = hashlib.sha256(request_bytes(row["request"])).hexdigest()
    assert row["request_sha256"] != bundle["requests"][0]["request_sha256"]
    assert validate_bundle(changed) == changed
    with pytest.raises(ValueError, match="frozen"):
        native.evaluate_saved(ROOT, native.encode_json(changed), native.encode_json(run))


@pytest.mark.parametrize("normalization_present", [False, True])
def test_saved_evaluation_keeps_errors_and_never_uses_provider_confidence_as_correctness(normalization_present):
    bundle, raw, run = prepared()
    run["records"][0].update(
        status="error", response=None, normalized=None, error="transport_error",
    )
    if not normalization_present:
        del run["records"][0]["normalized"]
    result = native.evaluate_saved(ROOT, raw, native.encode_json(run))
    assert result["new_requests"] == 0
    assert result["inference_executed"] is False
    assert result["source_execution_mode"] == "replay"
    assert result["source_inference_executed"] is False
    assert result["scientific_qualification"] is False
    assert result["qualification_status"] == "unqualified"
    assert result["executed_checkpoint_revision"] is None
    assert result["canonical_packs_promoted"] == 0
    assert result["evaluated_records"] == 36
    assert result["error_records"] == 1
    assert result["summary"]["direct"]["n"] == result["summary"]["directional"]["n"] == 36
    assert result["summary"]["direct"]["abstained"] == 36
    assert result["summary"]["directional"]["abstained"] == 1
    assert result["records"][0]["error"] == "transport_error"
    answer = result["records"][1]["answers"]["relation"]
    assert answer["type"] == "choice"
    assert answer["probabilities"]["equivalent"] == 0.94
    assert answer["provider_confidence"] == 0.99
    assert result["records"][1]["direct"] == "abstain"
    assert result["records"][1]["usage"]["output_tokens"] == 3
    assert result["bundle_sha256"] == hashlib.sha256(raw).hexdigest()
    assert result["run_sha256"] == hashlib.sha256(native.encode_json(run)).hexdigest()
    for record in run["records"][1:]:
        for answer in record["response"]["answers"].values():
            answer["confidence"] = 0.01
    lower_confidence = native.evaluate_saved(ROOT, raw, native.encode_json(run))
    assert lower_confidence["summary"] == result["summary"]


@pytest.mark.parametrize("mutation", [
    "missing_record", "reordered_record", "wrong_checkpoint", "wrong_bundle_hash",
    "wrong_response_model", "forged_normalized", "wrong_type", "invalid_probability",
    "invalid_confidence", "preflight", "scientific_claim",
])
def test_saved_evaluation_rejects_incomplete_mismatched_or_malformed_evidence(mutation):
    bundle, raw, run = prepared()
    first = run["records"][0]
    if mutation == "missing_record":
        run["records"].pop()
    elif mutation == "reordered_record":
        run["records"][0], run["records"][1] = run["records"][1], run["records"][0]
    elif mutation == "wrong_checkpoint":
        run["checkpoint_revision"] = "0" * 40
    elif mutation == "wrong_bundle_hash":
        run["provenance"]["bundle_sha256"] = "0" * 64
    elif mutation == "wrong_response_model":
        first["response"]["model"] = "other/model"
    elif mutation == "forged_normalized":
        first["normalized"] = {"answers": {}}
    elif mutation == "wrong_type":
        first["response"]["answers"]["relation"]["type"] = "score"
    elif mutation == "invalid_probability":
        first["response"]["answers"]["relation"]["probabilities"]["equivalent"] = 1.5
    elif mutation == "invalid_confidence":
        first["response"]["answers"]["relation"]["confidence"] = 1.5
    elif mutation == "preflight":
        run["execution_mode"] = "preflight"
    elif mutation == "scientific_claim":
        run["qualification_status"] = "qualified"
    with pytest.raises(ValueError):
        native.evaluate_saved(ROOT, raw, native.encode_json(run))


def test_edited_bundle_and_changed_protocol_are_rejected(tmp_path):
    bundle, raw, run = prepared()
    bundle["requests"][0]["request"]["state"]["A"] = "changed"
    with pytest.raises(ValueError):
        native.evaluate_saved(ROOT, native.encode_json(bundle), native.encode_json(run))
    protocol = tmp_path / native.PROTOCOL_PATH
    protocol.parent.mkdir(parents=True)
    protocol.write_text("{}")
    with pytest.raises(ValueError, match="protocol"):
        native.build_bundle(tmp_path, MODELS[0])


def test_successful_record_may_omit_optional_error():
    _, raw, run = prepared()
    del run["records"][0]["error"]
    result = native.evaluate_saved(ROOT, raw, native.encode_json(run))
    assert result["records"][0]["error"] is None
    assert result["error_records"] == 0


def test_duplicate_json_fields_and_oversized_files_fail_closed(tmp_path, monkeypatch):
    _, raw, run = prepared()
    duplicate = raw.replace(b'"schema_version": 1,', b'"schema_version": 1,"schema_version":1,', 1)
    with pytest.raises(ValueError):
        native.evaluate_saved(ROOT, duplicate, native.encode_json(run))
    path = tmp_path / "large.json"
    path.write_bytes(b"x" * 21)
    monkeypatch.setattr(native, "MAX_FILE_BYTES", 20)
    with pytest.raises(ValueError, match="file limit"):
        native.read_bounded(path)


def test_offline_cli_exports_and_evaluates_without_credentials_or_transport(tmp_path, monkeypatch):
    monkeypatch.setenv("GITHUB_ACTIONS", "true")
    monkeypatch.setattr(hosted, "make_post", lambda *a, **kw: pytest.fail("no transport allowed"))
    bundle_path = tmp_path / "bundle.json"
    monkeypatch.setattr(sys, "argv", [
        "native", "--root", str(ROOT), "--export-model", MODELS[0], "--output", str(bundle_path),
    ])
    native.main()
    raw = bundle_path.read_bytes()
    with pytest.raises(FileExistsError):
        native.main()
    assert bundle_path.read_bytes() == raw
    bundle = json.loads(raw)
    run_path = tmp_path / "saved-run.json"
    run_path.write_bytes(native.encode_json(sample_run(bundle, raw)))
    result_path = tmp_path / "evaluation.json"
    monkeypatch.setattr(sys, "argv", [
        "native", "--root", str(ROOT), "--bundle", str(bundle_path),
        "--evaluate-run", str(run_path), "--output", str(result_path),
    ])
    native.main()
    assert json.loads(result_path.read_bytes())["evaluated_records"] == 36
    monkeypatch.setattr(sys, "argv", [
        "native", "--evaluate-run", str(run_path), "--output", str(result_path),
    ])
    with pytest.raises(SystemExit):
        native.main()


@pytest.mark.parametrize("delta", [-1, 1])
def test_export_rejects_changed_planner_denominator(monkeypatch, delta):
    plan = hosted.plan_decision_trial(ROOT, MODELS[0])
    if delta < 0:
        plan["requests"].pop()
    else:
        plan["requests"].append(copy.deepcopy(plan["requests"][0]))
    monkeypatch.setattr(hosted, "plan_decision_trial", lambda root, model: plan)
    with pytest.raises(ValueError, match="^frozen native development denominator mismatch$"):
        native.build_bundle(ROOT, MODELS[0])


@pytest.mark.parametrize("permutation", ["questions", "criteria"])
def test_export_rejects_planner_question_or_option_order_drift(monkeypatch, permutation):
    plan = hosted.plan_decision_trial(ROOT, MODELS[0])
    request = plan["requests"][0]["body"]
    questions = request["questions"]
    if permutation == "questions":
        request["questions"] = dict(reversed(list(questions.items())))
    else:
        criteria = questions["relation"]["criteria"]
        questions["relation"]["criteria"] = dict(reversed(list(criteria.items())))
    monkeypatch.setattr(hosted, "plan_decision_trial", lambda root, model: plan)
    with pytest.raises(ValueError, match="^frozen native development question order mismatch$"):
        native.build_bundle(ROOT, MODELS[0])


@pytest.mark.parametrize("request_size", [32_768, 32_769])
def test_export_enforces_exact_serialized_request_size_limit(monkeypatch, request_size):
    plan = hosted.plan_decision_trial(ROOT, MODELS[0])
    request = plan["requests"][0]["body"]
    padding = request_size - len(request_bytes(request))
    assert padding > 0
    request["state"]["A"] += "x" * padding
    assert len(request_bytes(request)) == request_size
    monkeypatch.setattr(hosted, "plan_decision_trial", lambda root, model: plan)
    if request_size == 32_768:
        bundle = native.build_bundle(ROOT, MODELS[0])
        assert len(request_bytes(bundle["requests"][0]["request"])) == request_size
    else:
        with pytest.raises(ValueError, match="^frozen native development request exceeds limit$"):
            native.build_bundle(ROOT, MODELS[0])


def test_valid_shared_preflight_is_not_counted_as_response_measurement():
    bundle, raw, _ = prepared()
    preflight = run_bundle(
        bundle,
        execution_mode="preflight",
        provenance={"bundle_sha256": hashlib.sha256(raw).hexdigest()},
    )
    assert validate_run(bundle, preflight)["execution_mode"] == "preflight"
    assert preflight["inference_executed"] is False
    assert all(record["status"] == "error" for record in preflight["records"])
    with pytest.raises(ValueError, match="^preflight is not a saved response measurement$"):
        native.evaluate_saved(ROOT, raw, native.encode_json(preflight))


def test_export_cli_rejects_evaluation_only_bundle_argument(tmp_path, monkeypatch, capsys):
    output = tmp_path / "unused-output.json"
    monkeypatch.setattr(sys, "argv", [
        "native", "--root", str(ROOT), "--export-model", MODELS[0],
        "--bundle", str(tmp_path / "not-read.json"), "--output", str(output),
    ])
    with pytest.raises(SystemExit) as error:
        native.main()
    assert error.value.code == 2
    assert "--bundle applies only to --evaluate-run" in capsys.readouterr().err
    assert not output.exists()


def test_module_entrypoint_exports_a_blinded_bundle_without_inference(tmp_path):
    output = tmp_path / "entrypoint-bundle.json"
    completed = subprocess.run(
        [sys.executable, "-m", "scripts.native_decision_development", "--root", str(ROOT),
         "--export-model", MODELS[0], "--output", str(output)],
        cwd=ROOT, check=True, capture_output=True, text=True, timeout=30,
    )
    assert completed.stdout == ""
    bundle = validate_bundle(json.loads(output.read_bytes()))
    assert bundle["candidate_id"] == MODELS[0]
    assert len(bundle["requests"]) == 36
    assert all("reference" not in row["request"] for row in bundle["requests"])


@pytest.mark.parametrize("payload", [b"", b"x" * 20])
def test_bounded_reader_rejects_empty_and_accepts_exact_limit(tmp_path, monkeypatch, payload):
    path = tmp_path / "boundary.json"
    path.write_bytes(payload)
    monkeypatch.setattr(native, "MAX_FILE_BYTES", 20)
    if payload:
        assert native.read_bounded(path) == payload
    else:
        with pytest.raises(ValueError, match="^saved native decision evidence exceeds file limit$"):
            native.read_bounded(path)
