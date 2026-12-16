"""Bounded model-relative service diagnostics on previously public development data only."""

from __future__ import annotations

import argparse
import json
import os
import time
from datetime import UTC, datetime
from pathlib import Path

from . import costing_retrieval as cost
from . import lfm_development as lfm

FIXTURE_PATH = "contracts/examples/semantic-reconciliation-synthetic-v1.json"
FIXTURE_HASH = "55d1dd465c413a4d64890974de42a9719c63b7a711f8172eb70b35160b28c3d0"
BASELINE_HASH = "09ba04a03e5942f71b3d18e6c6c2f0f3050298ad120d0b6d56ea209b29660bad"
TRIAL_CATALOGUE = (
    "https://github.com/edithatogo/models_lang/blob/"
    "6282148d545656a55f91b1c610e31f6bec6339fb/catalog/decision-trials.json"
)
# Consumer bindings for the frozen synthetic trial, not runtime admission. Shared
# model qualification remains owned by models_lang and repository-standards.
DECISION_CHECKPOINTS = {
    "baselabs/mammoth-1": {
        "revision": "858aab610d4d124315ebf72d2f36c5e7341f758f",
        "runtime": "OneJev qev with publisher serve.patch; CUDA",
        "license_expression": "MIT AND Apache-2.0",
        "max_input_tokens": 16_384,
        "hosted_model": "decision-models/baseten-mammoth-27b-latest",
    },
    "baselabs/elephant-1": {
        "revision": "2e80345f1e41b2c1eaff8ae2538c0ac657210c44",
        "runtime": "OneJev qev with publisher serve.patch; CUDA",
        "license_expression": "MIT AND Apache-2.0",
        "max_input_tokens": 16_384,
        "hosted_model": "decision-models/baseten-elephant-9b-latest",
    },
    "nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16": {
        "revision": "23d5cfcfa6df559b92b1d4be81c7d980055f829e",
        "runtime": "native Nemotron Decision System One server; CUDA BF16",
        "license_expression": "OpenMDW-1.1",
        "max_input_tokens": 131_072,
        "decision_attention_layout": "state_sees_own_question",
    },
}
BASETEN_DECISION_MODELS = {
    entry["hosted_model"] for entry in DECISION_CHECKPOINTS.values() if "hosted_model" in entry
}
DECISION_MODELS = {
    "liquid/d1.3-ultra": ("https://openrouter.ai/api/alpha/decisions", "OPENROUTER_API_KEY"),
    "baseten/bison-1": ("https://openrouter.ai/api/alpha/decisions", "OPENROUTER_API_KEY"),
    "d1.2-ultra": ("https://api.liquid.ai/decisions/v1/systemone", "LIQUID_API_KEY"),
    "d1.2": ("https://api.liquid.ai/decisions/v1/systemone", "LIQUID_API_KEY"),
    "jev-1.13.0": ("https://api.typesafe.ai/v1/systemone", "TYPESAFE_API_KEY"),
    **{
        model: ("https://inference.baseten.co/v1/systemone", "BASETEN_API_KEY")
        for model in sorted(BASETEN_DECISION_MODELS)
    },
}
RERANK_MODELS = {
    **{
        model: ("https://api.voyageai.com/v1/rerank", "VOYAGE_API_KEY")
        for model in ("rerank-2.5", "rerank-2.5-lite", "rerank-3", "rerank-3-lite")
    },
    **{
        model: ("https://api.cohere.com/v2/rerank", "CO_API_KEY")
        for model in ("rerank-v5.0-pro", "rerank-v5.0-fast")
    },
    **{
        model: ("https://api.jina.ai/v1/rerank", "JINA_API_KEY")
        for model in ("jina-reranker-v3.5", "jina-reranker-v2-base-multilingual")
    },
}
LOCAL_QWEN = "qwen3-reranker-0.6b-q8"
LOCAL_QWEN_4B = "qwen3-reranker-4b-q8"
LOCAL_QWEN_MODELS = (LOCAL_QWEN, LOCAL_QWEN_4B)


def frozen_costing(root, baseline):
    _, _, queries, targets, references, paths = cost.load_inputs(root)
    if {path.name: cost.file_hash(path) for path in paths} != cost.FROZEN_INPUT_SHA256:
        raise ValueError("frozen costing source mismatch")
    if cost.file_hash(baseline) != BASELINE_HASH:
        raise ValueError("unqualified baseline receipt")
    prior = json.loads(baseline.read_text(encoding="utf-8"))
    rows = prior["results"]["bge"]["rows"]
    rankings = {(row["instrument_id"], row["item_id"]): row["ranking"] for row in rows}
    if len(rows) != len(rankings) or set(rankings) != set(queries):
        raise ValueError("frozen query mismatch")
    if any(len(order) != len(targets) or set(order) != set(targets) for order in rankings.values()):
        raise ValueError("frozen target mismatch")
    if cost.pool_sha256(rankings, 10) != cost.FROZEN_POOL_SHA256:
        raise ValueError("frozen BGE candidate pool mismatch")
    return queries, targets, references, rankings


def rerank_payload(model, query, documents):
    payload = {"model": model, "query": query, "documents": documents}
    if model in ("rerank-2.5", "rerank-2.5-lite", "rerank-3", "rerank-3-lite"):
        payload.update(top_k=len(documents), truncation=False)
    else:
        payload["top_n"] = len(documents)
    if model.startswith("jina-"):
        payload["return_documents"] = False
    if model.startswith("rerank-v5."):
        payload["max_tokens_per_doc"] = 512
    return payload


def evaluate_rerank(queries, targets, references, rankings, model, post, *, query_frame="raw"):
    """No labels, stable IDs or baseline scores are sent to the inference endpoint."""
    from .task_framing import frame_query, payload_hash

    ranked, rows = {}, []
    started = time.perf_counter()
    for key, order in sorted(rankings.items()):
        candidates = order[:10]
        query = frame_query(queries[key], query_frame)
        payload = rerank_payload(model, query, [targets[c] for c in candidates])
        response = post(payload)
        returned = response.get("model")
        if returned is not None and returned != model:
            raise ValueError("provider model identity mismatch")
        scores = cost.parse_reranker_results(candidates, response["results"])
        ranked[key] = cost.rank(scores)
        rows.append(
            {
                "instrument_id": key[0],
                "item_id": key[1],
                "returned_model": returned,
                "payload_sha256": payload_hash(payload),
                "scores": scores,
                "usage": usage(response),
            }
        )
    result = cost.evaluate(references, set(targets), ranked)
    result["paired_vs_bge"] = cost.paired_retrieval(references, rankings, ranked)
    return {
        "protocol": "frozen-costing-rerank-development-v1",
        "requested_model": model,
        "query_frame": query_frame,
        "reference_status": "research_seed_review_required",
        "scientific_qualification": False,
        "semantic_merges": 0,
        "top10_pool_sha256": cost.pool_sha256(rankings, 10),
        "seconds": time.perf_counter() - started,
        "requests": len(rows),
        "result": result,
        "provider_rows": rows,
    }


def usage(response):
    data = response.get("usage", {})
    if not isinstance(data, dict):
        return {}
    return {
        key: data[key]
        for key in ("input_tokens", "output_tokens", "total_tokens", "prompt_tokens")
        if type(data.get(key)) is int and data[key] >= 0
    }


def frozen_decision_cases(root):
    """Use the same previously public, reference-blinded cases for every arm."""
    from .blind_adjudication import blinded_cases

    fixture = root / FIXTURE_PATH
    if cost.file_hash(fixture) != FIXTURE_HASH:
        raise ValueError("unqualified synthetic fixture")
    ledger = lfm.prepare_fixture(json.loads(fixture.read_text(encoding="utf-8")))
    pairs = blinded_cases(ledger["cases"])
    references = {row["id"]: row["reference"] for row in ledger["cases"]}
    return pairs, references


def plan_decision_trial(root, model):
    """Prepare native requests without opening transport or loading model code."""
    if model not in DECISION_CHECKPOINTS:
        raise ValueError("unsupported native decision candidate")
    checkpoint = DECISION_CHECKPOINTS[model]
    pairs, _ = frozen_decision_cases(root)
    requests = []
    for pair in pairs:
        body = {"model": model, **lfm.decision_payload(pair)}
        if "decision_attention_layout" in checkpoint:
            body["read_kwargs"] = {
                "decision_attention_layout": checkpoint["decision_attention_layout"]
            }
        requests.append({"case_id": pair["id"], "body": body})
    return {
        "protocol": "native-typed-decision-development-plan-v1",
        "status": "planned_runtime_qualification_required",
        "access": "offline-plan",
        "requested_model": model,
        "checkpoint_revision": checkpoint["revision"],
        "qualification_catalogue": TRIAL_CATALOGUE,
        "executed_checkpoint_revision": None,
        "runtime_requirement": checkpoint["runtime"],
        "license_expression": checkpoint["license_expression"],
        "max_input_tokens": checkpoint["max_input_tokens"],
        "request_path": "/v1/systemone",
        "fixture_sha256": FIXTURE_HASH,
        "relation_orientation": "legacy-B-relative-to-A",
        "inference_executed": False,
        "scientific_qualification": False,
        "canonical_packs_promoted": 0,
        "planned_requests": len(requests),
        "requests": requests,
    }


def evaluate_decision(root, model, post):
    pairs, references = frozen_decision_cases(root)
    direct, directional, rows = {}, {}, []
    started = time.perf_counter()
    for pair in pairs:
        response = post({"model": model, **lfm.decision_payload(pair)})
        if response.get("model") != model:
            raise ValueError("provider model identity mismatch")
        invalid = False
        try:
            direct[pair["id"]], directional[pair["id"]], probabilities = lfm.decision_vote(response)
        except (ValueError, TypeError, KeyError):
            direct[pair["id"]] = directional[pair["id"]] = "abstain"
            probabilities = None
            invalid = True
        rows.append(
            {
                "id": pair["id"],
                "invalid": invalid,
                "probabilities": probabilities,
                "usage": usage(response),
            }
        )
    return {
        "protocol": "hosted-typed-decision-development-v1",
        "requested_model": model,
        "executed_checkpoint_revision": None,
        **({"hosted_alias_mutable": True} if model in BASETEN_DECISION_MODELS else {}),
        "fixture_sha256": FIXTURE_HASH,
        "relation_orientation": "legacy-B-relative-to-A",
        "scientific_qualification": False,
        "canonical_packs_promoted": 0,
        "requests": len(rows),
        "seconds": time.perf_counter() - started,
        "summary": {
            "direct": lfm.metrics(references, direct),
            "directional": lfm.metrics(references, directional),
        },
        "records": rows,
    }


def make_post(session, endpoint, key, budget, *, auth_scheme="Bearer"):
    """Fixed endpoint, no redirects or retries; never retain credentials or response text."""
    if auth_scheme not in ("Bearer", "Api-Key"):
        raise ValueError("unsupported authorization scheme")
    count = 0

    def post(payload):
        nonlocal count
        count += 1
        if count > budget or len(json.dumps(payload).encode("utf-8")) > 32_768:
            raise ValueError("request budget exceeded")
        headers = {"Authorization": f"{auth_scheme} {key}"} if key else {}
        with session.post(
            endpoint,
            headers=headers,
            json=payload,
            timeout=(5, 120),
            allow_redirects=False,
            stream=True,
        ) as response:
            if response.status_code != 200:
                raise ValueError(f"provider HTTP {response.status_code}")
            raw = response.raw.read(1_000_001, decode_content=True)
        if len(raw) > 1_000_000:
            raise ValueError("provider response exceeds limit")
        result = json.loads(raw)
        if not isinstance(result, dict):
            raise ValueError("provider response is not an object")
        return result

    return post


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--model",
        required=True,
        choices=[*DECISION_CHECKPOINTS, *DECISION_MODELS, *RERANK_MODELS, *LOCAL_QWEN_MODELS],
    )
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--baseline", type=Path)
    parser.add_argument("--query-frame", choices=("raw", "domain-index"), default="raw")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--allow-hosted-public-development", action="store_true")
    parser.add_argument(
        "--plan-only", action="store_true", help="prepare native trial requests offline"
    )
    parser.add_argument("--max-requests", type=int, required=True)
    args = parser.parse_args()
    if args.model in BASETEN_DECISION_MODELS:
        raise SystemExit(
            "requested decision trials require free public runners only; "
            "Baseten hosted execution is held"
        )
    if args.model in DECISION_CHECKPOINTS:
        if not args.plan_only:
            raise SystemExit("native candidate requires runtime qualification; use --plan-only")
        if args.query_frame != "raw":
            raise SystemExit("query framing applies only to reranking")
        if args.max_requests != 36:
            raise SystemExit("declare exactly 36 maximum requests")
        result = plan_decision_trial(args.root, args.model)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(
            json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False) + "\n",
            encoding="utf-8",
        )
        return
    if args.plan_only:
        raise SystemExit("--plan-only requires a pinned native decision candidate")
    if args.model in LOCAL_QWEN_MODELS:
        endpoint, key = "http://127.0.0.1:18883/v1/rerank", None
    else:
        if not args.allow_hosted_public_development or os.environ.get("GITHUB_ACTIONS") == "true":
            raise SystemExit("hosted execution requires explicit local authorization; not PR CI")
        endpoint, env = (DECISION_MODELS | RERANK_MODELS)[args.model]
        key = os.environ.get(env)
        if not key:
            raise SystemExit(f"missing local credential {env}")
    decision = args.model in DECISION_MODELS
    if decision and args.query_frame != "raw":
        raise SystemExit("query framing applies only to reranking")
    expected_requests = 36 if decision else 106
    if args.max_requests != expected_requests:
        raise SystemExit(f"declare exactly {expected_requests} maximum requests")
    if not decision and args.baseline is None:
        raise SystemExit("exact verified baseline receipt required")
    import requests

    started_at = datetime.now(UTC).isoformat()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    try:
        with requests.Session() as session:
            session.trust_env = False
            auth_scheme = "Api-Key" if args.model in BASETEN_DECISION_MODELS else "Bearer"
            post = make_post(session, endpoint, key, args.max_requests, auth_scheme=auth_scheme)
            if decision:
                result = evaluate_decision(args.root, args.model, post)
            else:
                frozen = frozen_costing(args.root, args.baseline)
                result = evaluate_rerank(*frozen, args.model, post, query_frame=args.query_frame)
    except (OSError, ValueError, KeyError, TypeError, requests.RequestException) as exc:
        result = {
            "requested_model": args.model,
            "status": "failed",
            "error_type": type(exc).__name__,
            "scientific_qualification": False,
        }
        args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
        raise SystemExit("experiment failed closed; sanitized failure receipt retained") from None
    result["status"] = "completed"
    result["access"] = "local-loopback" if args.model in LOCAL_QWEN_MODELS else "hosted-service"
    result["started_at"] = started_at
    args.output.write_text(
        json.dumps(result, indent=2, sort_keys=True, allow_nan=False) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
