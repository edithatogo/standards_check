# Model challenger expansion — 26 November 2026

Track 01 and Track 05; issues #111 and #158; PR #155.
Owner requested K2-Horizon-3.7B, MiniCPM5-2B, d1.2-ultra, Jev 1.13 and a
broader reranker panel. This is a dated development amendment to the existing
[specialist protocol](specialist-pipeline-protocol.v0.1.0.md), not a new frozen
study or revision of its hash-bound E9–E14 contract. Preserve all earlier failures.

## Observed retrieval baseline

[Run 45757790945, artifact 15088716936](https://github.com/edithatogo/standards_check/actions/runs/45757790945/artifacts/15088716936)
completed at tested merge e74554fa4ba8ae0c7d5335626da1e0902c7bcb03.
Downloaded ZIP SHA-256
3df9b23127cf07cc67c55ccd18ce942895d70a62769015699cd2af1c95cdb20e;
paired.json SHA-256
09ba04a03e5942f71b3d18e6c6c2f0f3050298ad120d0b6d56ea209b29660bad.
Ten focused regressions passed. All 106 queries, 31 domain definitions, 125 positive
editorial associations, 3,286 pairs. No independent relevance or equivalence claim.

| Method | Macro query R@1 | R@3 | R@5 | R@10 | MRR | nDCG@5 | Scoring seconds |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Word/bigram TF-IDF | 25.47% | 37.74% | 38.21% | 39.62% | .3425 | .3354 | .0093 |
| Char trigram TF-IDF | 28.77% | 46.70% | 52.36% | 68.40% | .4492 | .4295 | .0149 |
| BGE-small | 34.43% | 58.96% | 72.01% | 80.03% | .5501 | .5597 | .5113 |
| BGE then MiniLM top 10 | 40.09% | 62.74% | 68.24% | 80.03% | .5770 | .5714 | 1.5545 |

Timing is single-run CPU observation, not controlled efficiency evidence.
Full paired process 2.73 s; peak RSS 257152 KiB. BGE and MiniLM graph, tokenizer,
config and model-card hashes retained in assets.json. Earlier checkout failures
45757312821 and 45757693829 remain infrastructure failures, not model results.
Assurance 45757763656 passed Python at 92.56% combined coverage; Ruff identified
two exact changes in the research artifact's format.diff. Apply that diff, not a waiver.

## Local reproducible challengers and stage mapping

| Candidate | Licence / access | Stage and action |
| --- | --- | --- |
| [IFM/K2-Horizon-3.7B-GGUF](https://huggingface.co/IFM/K2-Horizon-3.7B-GGUF) | Apache-2.0; publisher GGUF | E12 generative adjudicator and long-context evidence escalation. Official Q4_K_M about 3.16 GB; model name describes core size, total GGUF parameter count differs. Requires llama.cpp b11454 or later; existing pinned b11960 is a candidate. Preserve high-effort/large-budget provider configuration as a separate resource arm; the bounded 256/512-token development arm is not the publisher benchmark. Acquire immutable source/model/weight metadata first. |
| [openbmb/MiniCPM5-2B-GGUF](https://huggingface.co/openbmb/MiniCPM5-2B-GGUF) | Apache-2.0; publisher GGUF | E12 compact generative challenger. Actual model card reports 2.52B total, 1.98B nonembedding parameters, standard Llama architecture. Q4_K_M publisher artifact ~1.56 GB. Verify exact revision and SHA-256 before inference; no remote code. |
| [BAAI/bge-reranker-base](https://huggingface.co/BAAI/bge-reranker-base/blob/711afb1eff814a80f5363996cd76e1b5f39cc7d7/onnx/model.onnx) | MIT, publisher ONNX | E11 pointwise cross-encoder; full precision 1.11 GB, scalar logit; compare exact 1,060 query-candidate pairs. |
| [mixedbread-ai/mxbai-rerank-xsmall-v1](https://huggingface.co/mixedbread-ai/mxbai-rerank-xsmall-v1) | Apache-2.0, publisher-hosted ONNX | E11 xsmall quantized model (~87 MB); official ONNX PR SHA verified, resolve immutable prefix d8e18fd before acquisition. |
| [jinaai/jina-reranker-v1-tiny-en](https://huggingface.co/jinaai/jina-reranker-v1-tiny-en) | Apache-2.0, 33M, publisher ONNX | E11 tiny pointwise alternative; use ONNX graph without remote model code. |
| [Qwen/Qwen3-Reranker-0.6B](https://huggingface.co/Qwen/Qwen3-Reranker-0.6B) | Apache-2.0; publisher safetensors | E11 instruction-aware relevance; use official template and softmax of final yes/no token logits, not scalar classifier graph. Freeze exact weights, tokenizer, library runtime and parity test before execution. |
| BAAI bge-reranker-v2-m3; Mixedbread rerank-v2 | Open-weight candidates | Subsequent scale/architecture ablation, only after first panel; verify checkpoint licence and native format. Do not assume v2-m3 external-data ONNX graph has the same boundary as base. |

Local panel reuses LocalRanker and the existing lexical, BGE and scoring
implementations. The exact ordered top-ten BGE pool is hashed
a86fcf8063efc642eb1295ca0a40e82791a739ca144c0d71904324c7c94e29f1
(canonical UTF-8 JSON list [instrument_id, item_id, ordered_candidate_ids],
sorted by query ID, compact separators). Pin source input digests as well
(costing registry dba42197db8a317e07e18b32f718e38ccdc648a40370240d804423e3940f5378,
mappings 757606b5f703f18eca0474a3a4f6ebf1ed5270e5b867a305c6df67869c2819f1).
Recompute the same pool and abort on drift. Do not change top-ten candidate
budget or label assignments after results. Paired changes in hits, query-level
benefit/harm, recall@1/3/5/10, MRR, nDCG, CPU/RSS and latency. Reranking cannot
recover targets missing from the BGE candidate set.

## Hosted decision and reranking comparisons

| Provider and pinned requested model | Stage | Access boundary |
| --- | --- | --- |
| [Liquid AI d1.2-ultra](https://www.liquid.ai/blog/d1-2), d1.2 | E10/E12 typed decisions and source-offset extraction | Liquid API only in current release; no verified public weights for these exact models. The observed open d1-2B is a different checkpoint. Same historical text-only choice rubric and probability diagnostics first, then separate spans/value and multimodal challenge. |
| [TypeSafe Jev 1.13](https://docs.typesafe.ai/), model jev-1.13.0 | E12 System One typed decision comparator | Hosted; preserve explicit requested version and response identity, never use jev-latest. No public weight verified. |
| [Voyage/MongoDB](https://docs.voyageai.com/docs/reranker) rerank-2.5, rerank-2.5-lite, rerank-3, rerank-3-lite | E11 pointwise ranking | Hosted API; retain requested 2.5 rather than silently replacing it, compare newer 3 family separately. Same text candidates, truncation disabled. |
| [Cohere](https://docs.cohere.com/docs/rerank) rerank-v5.0-pro, rerank-v5.0-fast | E11 hosted ranking | Current named v5 tiers; record response version when available, no comparison with provider leaderboard as domain evidence. |
| [Jina/Elastic](https://jina.ai/reranker) jina-reranker-v3.5, jina-reranker-v2-base-multilingual | E11 listwise versus pointwise | Hosted service comparison, or separately qualified noncommercial local weights. Current v2/v3/v3.5 weight licences are CC-BY-NC-4.0; legacy v1 tiny is Apache-2.0. |
| [Mixedbread](https://www.mixedbread.com/docs/legacy-models) | E11 | Prefer open v1/v2 artifacts; legacy direct reranking API no longer documented; managed stores change retrieval and are not equal-budget reranking. |

Hosted models need separately authorised accounts, costs, data processing terms,
retention/region and confidentiality controls. Do not send unpublished manuscripts,
third-party source wording, patient or institutional data. Only public synthetic
controls and original short costing metadata are eligible for the exploratory
provider arm. No credential access, purchases, secret-dependent PR runs, or
live remote model execution in this increment. Use explicit model IDs, capture
service response identity if supplied, usage, latency, date, input/output hashes,
complete index mapping, failure counts and cost. Hosted model ID is not an
immutable weight revision. Never claim a provider test completed without a receipt.

## Next gate

Run the local BAAI, Mixedbread and Jina panel on identical BGE inputs; check
provider file metadata before acquiring K2, MiniCPM and Qwen. Keep the larger
generative and hosted decision tasks on the original synthetic controls only,
without reclassifying the original holdout as new evidence. d1.2-ultra and Jev
are suitable orthogonal typed-decision challengers, not independent reference
oracles. Provider choice probabilities must be complete, finite, normalized,
and matched to the original question; returned spans must equal the original
source substring. No automatic majority vote, threshold tuning on evaluation
data, canonical admission, scientific freeze, or merge waiver. Extend the
preprint evidence table with all negative and access/transport failures.

## Completed three-arm local reranking panel

[45761224407](https://github.com/edithatogo/standards_check/actions/runs/45761224407), tested merge
cb27e1fd5a466df8f03976cefa014a2b21f5cc44. Downloaded all three ZIPs and independently
matched their SHA-256 against the artifact API. Every arm recovered exactly the original
ordered BGE top-ten pool (hash above); all 106 queries and 125 editorial associations
retained. No model selected for production.

| Arm | R@1 | R@3 | R@5 | R@10 | MRR | nDCG@5 | Rerank seconds | Peak RSS KiB | Gains/losses at 5 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Mixedbread xsmall | 29.25% | 58.96% | 68.71% | 80.03% | .5019 | .5215 | 8.41 | 573924 | 5/11 |
| Jina v1 tiny | 27.83% | 51.42% | 63.21% | 80.03% | .4755 | .4776 | 2.24 | 453816 | 3/15 |
| BAAI base | 24.53% | 53.30% | 67.77% | 80.03% | .4505 | .4810 | 26.14 | 2336664 | 6/11 |

- [Mixedbread artifact 15089023958](https://github.com/edithatogo/standards_check/actions/runs/45761224407/artifacts/15089023958),
  ZIP 01216758bd60eb11e307120e6e36ae13995c4a5cf3c1ff7190bf9117f60f8f99,
  paired JSON b6dfc88232b3135f36b61a27ab4185fcb71513e46e5267e7e2d368a628c5033c.
  Exact resolved revision d8e18fdfcfc8b37c036c5c23e9fa9bda8d738cc9.
- [Jina artifact 15089918476](https://github.com/edithatogo/standards_check/actions/runs/45761224407/artifacts/15089918476),
  ZIP e50244529acd5cd8b177f4d78733c5a00d87812d9ce930a2dd5150f408907659,
  paired JSON d643b8ea906131b34c9e09d4184b6e19078f6a620222cdf5b9c73f40fd0b5d42.
- [BAAI artifact 15090166662](https://github.com/edithatogo/standards_check/actions/runs/45761224407/artifacts/15090166662),
  ZIP f334ca3f2683c347855e58b5f8401f69bf0349832b135fff768b54b7e1fdbbf0,
  paired JSON 4414ce34fed30d972e913602f49f267e958483eba34f7fd76df32bedc801febd.

BGE-only retains the best observed R@5. The new rerankers all lose more known
associations than they gain at five, although each makes unique catches. Prefer
the original BGE candidate pool and compare incremental evidence at fixed budget;
do not choose a ranking by historical outcomes and declare it confirmed.
No claims about unlisted relevant domains, family independence or broad generalization.

## Execution boundary and next pinned candidates

Native Qwen reranking can reuse the same already pinned llama.cpp b11960 runtime:
[ggml-org Qwen3-Reranker-0.6B-Q8_0-GGUF](https://huggingface.co/ggml-org/Qwen3-Reranker-0.6B-Q8_0-GGUF)
contains the explicit classification projection required by the native rank endpoint
(see [llama.cpp server reference](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)).
Do not treat an arbitrary causal-LM GGUF as a reranker. Run a positive/negative
relevance smoke and exact candidate-index validation before scoring the panel.

The opt-in `run-specialist-model-pins` job records fixed publisher metadata for
K2, MiniCPM5, and the ggml-org Qwen reranker. The K2 mutable ref is discovery
only, never used for inference; freeze complete revision and LFS digest after
inspection. Pin MiniCPM and Qwen to their known publisher revisions.
The job cannot download weights or promote a model.

Manual hosted comparator script reuses existing direct/directional decision
rubric and exact BGE ranking receipt. Run only on the exact public 36-case
synthetic fixture or verified 106-query editorial source bytes. No external
requests from GitHub Actions. Example (credentials supplied locally, not committed):

```sh
python -m scripts.hosted_specialist_development --model d1.2-ultra \
  --allow-hosted-public-development --max-requests 36 --output /tmp/d1-ultra.json

python -m scripts.hosted_specialist_development --model jev-1.13.0 \
  --allow-hosted-public-development --max-requests 36 --output /tmp/jev.json

python -m scripts.hosted_specialist_development --model rerank-2.5 \
  --baseline /path/to/verified/paired.json --allow-hosted-public-development \
  --max-requests 106 --output /tmp/voyage.json
```

Use LIQUID_API_KEY, TYPESAFE_API_KEY, VOYAGE_API_KEY, CO_API_KEY or JINA_API_KEY
in the local environment as appropriate. Verify service terms, allowed data and
actual costs before running. Explicit full-cohort request budgets, bounded response
size, no redirects, no retries, no proxy credential forwarding, no source labels
or private content in request. Preserve the provider-model identity and returned
numeric usage where available; model version may be unavailable for hosted rerank.
The implementation is not a provider service qualification. No live calls,
account purchases or credential access occurred here. Mixedbread legacy API is
held; open-weight experiment above is complete.

## Verified metadata and native follow-up

[Pin survey 45761669794](https://github.com/edithatogo/standards_check/actions/runs/45761669794),
[artifact 15089154238](https://github.com/edithatogo/standards_check/actions/runs/45761669794/artifacts/15089154238)
was downloaded and matched ZIP SHA-256
3fdb902a05c0a1736f2029088a37d5032866118898898d0ac08285c9995ed37d.
Publisher metadata confirms Apache-2.0 model cards and these exact assets:

- MiniCPM5 Q4_K_M, revision `2079a22f3beaa4e306449978533478fe0522f4b3`,
  weight SHA-256 `ec2d5801640099e97d8d7e8003ad4d81f336e757811f03a26173dddf386602fd`,
  1,561,318,368 bytes. Native compact arm uses 512 output tokens, the unchanged
  blinded 36-case synthetic controls and existing NLI comparators.
- ggml-org Qwen3-Reranker-0.6B Q8_0, revision `a02f48bb4f057028298c21fa033da2b30d7742d5`,
  weight SHA-256 `22c9979ce4fbcdc5acdc310c6641c32797eff1aa980b8f7a2db8a8ea23429a48`,
  639,153,184 bytes. Native rank endpoint must pass fixed relevance smoke before
  using the exact retained BGE receipt, 106 queries and 1,060 candidates.
- K2 held: initial publisher filename did not match uniquely. Retry publisher
  metadata for the 3.7B/4B naming variants; retain observed filenames and exact
  metadata bytes even on hold. Never infer against mutable main or silently
  substitute a third-party quantization.

Trigger labels `run-compact-model-panel`, `run-native-qwen-reranker`,
`run-k2-pin-review` are isolated explicit development/metadata lanes. No hosted
credentials, no inference on private data, no scientific qualification. The
bounded 512-token MiniCPM arm is not a reproduction of publisher benchmark settings.

### K2 publisher naming resolved

[Metadata retry 45761900423](https://github.com/edithatogo/standards_check/actions/runs/45761900423/artifacts/15089119538),
ZIP SHA-256 d4e378da09d9e18d80a14d43d39887ccd4f78386b4e7966fac683607270723c2,
confirms the unique official Q4_K_M artifact is named
`K2-Horizon-4B-Q4_K_M.gguf` in IFM/K2-Horizon-3.7B-GGUF. Pin revision
`839b82cdd4e8b7c824b509172ae0cd1fab56576e`, weights SHA-256
`07773aed93890d4f5d08b421430000d5c8d73cefc74fbdc32e67d820f23207b2`,
3,156,598,144 bytes, Apache-2.0 model card. This supersedes only the filename
hold, not any scientific gate. The `run-k2-development` arm uses the same
36 historical synthetic controls, native b11960 CPU runtime, seed 724,
1024 output tokens and low reasoning effort. The publisher recommends high
reasoning effort and a much larger generation budget, so this is explicitly a
bounded CPU feasibility diagnostic, not a replication of publisher scores;
length exhaustion stays an abstention. No mutable revision, remote code or
third-party quantization. Weight acquisition and inference must succeed before
reporting metrics.

## Scale, orthogonal alternatives and receiving-base reconciliation

The receiving main 6632782f51f126c82bbbddc2fe66d931e6d42382 introduces
the [orthogonal assurance design](orthogonal-assurance-20261126.md) and the
existing conformal rank oracle. Reconcile both Conductor histories, retain
T01.060–062 and T05.060–062, and do not fit thresholds on historical evaluation
controls. Confirmatory reference and source-family gates remain open.

[Assurance 45762031866](https://github.com/edithatogo/standards_check/actions/runs/45762031866)
on the previous head d2f609d passed all 13 jobs, including policy, Python,
API and Rust, cross-platform and Codecov. Python: 786 passed, 92.21% combined
coverage, above 90.50%. The reconciled head requires a new pass.

### Completed K2 and Qwen 0.6B observations

[ K2 artifact 15089979448 ](https://github.com/edithatogo/standards_check/actions/runs/45762032725/artifacts/15089979448)
ZIP SHA-256 61d302283af1d62951323cfe7b153e45b0466d3f7e732f99250da5b778d4b817,
report b35ff0185eb794147f4c4f3a559d04b140967855967fcc55d3271d4064f9155a.
K2 native low-effort 1024-token Q4_K_M: 29/36, zero abstentions, five false
equivalences. Versus each NLI incumbent: 22 both correct, 6 incumbent-only,
7 challenger-only, 1 both wrong, 14 disagreements; all 36 finish normally,
69.451 s, peak 6184240 KiB. Never promote as replacement or infer publisher
high-effort benchmark parity.

[Qwen 0.6B artifact 15090675906](https://github.com/edithatogo/standards_check/actions/runs/45761895728/artifacts/15090675906)
ZIP SHA-256 87e6a5262fa06f54a9efb45af0d8b00c09193d48e8f8f74867daf344b22ae45b,
report caef03d6b61e71b125d349cefae8c728fe40b19b3eb63dcc375018886b809668.
Native Q8_0 rank smoke relevant .993536 vs irrelevant .000049469. All 106
requests and exact original top-ten pool retained. R@1 38.68%, R@3 61.32%,
R@5 68.40%, R@10 80.03%, MRR .56703, nDCG@5 .56524. At five +5/-11
associations relative to BGE, no improvement over its 72.01% macro query recall.
232.677 s loopback scoring, peak 1437492 KiB; not controlled repeated timing.
Both ZIPs downloaded and independently checksum-verified. Development only.

### Predeclared next arms

Use Qwen3-Reranker-4B Q8_0 first, matching the prior quantization class;
reserve 8B rather than assume scale monotonicity. Qwen's own top-100 MTEB-R
English evaluation: 0.6B 65.80, 4B 69.76, 8B 69.02; FollowIR 5.41/14.84/8.05.
See https://huggingface.co/Qwen/Qwen3-Reranker-4B and
https://huggingface.co/Qwen/Qwen3-Reranker-8B .
No claim about the costing domain from that external benchmark.

A documented candidate is https://huggingface.co/gorse-io/Qwen3-Reranker-4B-GGUF
(Apache-2.0 metadata, upstream Qwen3-Reranker-4B, rank pooling and cls.output.weight
described in conversion notes). This is a third-party GGUF conversion, not a
publisher checkpoint. Inspect fixed LFS metadata and freeze SHA/revision before
executing; verify original upstream identity and licence, native rank smoke and
exact candidate pool. Full upstream numerical parity remains unqualified.
Do not execute an arbitrary causal model or mutable main. The metadata-only
label `run-qwen-scale-pins` performs no model execution.

GTE ModernBERT base 149M, Apache-2.0, is a compact encoder contrast. Pin
publisher ONNX file at immutable upload commit prefix 1299fb8, SHA-256
ecc6a0ae67cee3d898167802383112d9185ca9250e07bd5d1fa65019b050179d.
See https://huggingface.co/Alibaba-NLP/gte-reranker-modernbert-base/blob/main/onnx/model_quantized.onnx .
Use the existing scalar ONNX adapter and equal frozen pool; fail closed if
the input/output signature differs. Label `run-modernbert-reranker`.

In Jina's published unified top-100 comparison (model card at
https://huggingface.co/jinaai/jina-reranker-v3.5), Qwen3 4B leads their RTEB
and Struct-IR arms at 77.68/55.6, while Jina v3.5 (0.6B) leads BEIR at 63.20.
Mixedbread large v2 (1.5B, Apache-2.0) is a worthwhile additional distinct
architecture (BEIR 62.45 vs Qwen4B 62.28, RTEB 70.81); its native decoder
scoring differs from xsmall v1 and needs a pinned parity check. Jina v3.5
is noncommercial weights or authorized hosted service. No universal performance
ordering, no remote credentials or charges, no unverified model promotion.
If reranking alone cannot recover missed relevant domains, test an independent
dense first-stage retrieval model (Qwen3-Embedding-0.6B or gte-modernbert-base)
and lexical+dense fusion on separately declared development pools; keep the
original 1,060-pair comparison unchanged. This is a separate retrieval ablation,
not a retuning of prior controls.

### Exact Qwen4B and source-layout gate

[Model pin survey 45762792595](https://github.com/edithatogo/standards_check/actions/runs/45762792595/artifacts/15090706355)
ZIP SHA-256 d942f79d8337f537152a3d938484e42c63b3bf11860aabe8c9eebfb37888455b
downloaded and verified. Qwen4B third-party rank conversion metadata: repo
gorse-io/Qwen3-Reranker-4B-GGUF, revision b22e6e5e27598ecc2a9b38439357034f3815d8cb,
Qwen3-Reranker-4B-Q8_0.gguf, SHA-256
2cf26934b45414d51cb1e1fc68378da02f8a1ae2893b70ccb13c381ec1ec9398,
4,279,678,944 bytes, Apache-2.0, Qwen3 architecture, rank pooling metadata.
Require exact model card names original reranker; conversion parity remains
unqualified. Native existing b11960 rank endpoint, same Q8 class and original
1,060 candidate pool, same positive/negative smoke plus exact alias. Separate
label `run-qwen4b-reranker`, no effect on routine inference or hosted services.
The GTE publisher upload resolves to 1299fb80afdf8c1ef9957056add3bc1db3b70a4e;
weight digest unchanged. 8B held pending marginal utility.

Source-side: inspected both rendered pages of the official
[ARRIVE author checklist](https://arriveguidelines.org/sites/arrive/files/documents/Author%20Checklist%20-%20Full.pdf)
and [STROBE combined checklist](https://www.strobe-statement.org/download/strobe-checklist-cohort-case-control-and-cross-sectional-studies-combined).
The generic ruled-grid reader cannot bind the missing interior vertical rules.
Freeze the visual main-ID denominators (ARRIVE 1–10 then 11–21, STROBE 1–12
then 13–22, with printed stars on 8, 13–15) and edition-specific page-relative
ID-column bounds before extraction. These are source-bound structural observations,
not an independent semantic reference or validated full-row transcription.
Use the existing native and Poppler geometry word helpers and retain only
main identifier anchors and discrepancy counts. Exact bytes required; no
unverified OCR or guessed items. Lettered subitems, study-design branches,
footnote meanings, exact requirement spans and source rights remain separate
holds. The ARRIVE primary PLOS article declares CC0 (DOI 10.1371/journal.pbio.3000410);
do not propagate article rights to the issuer form. STARD alternate
EQUATOR article PDF has CC-BY-NC-4.0 notice, not unrestricted redistribution.
The `run-issuer-column-probe` job also attempts fixed primary ARRIVE XML
and the EQUATOR-hosted STARD manifestation; retain metadata and fingerprint
receipts only. Two pure source-identifier RED/GREEN regressions passed in
isolation; full hosted verification and actual source receipts remain required.

### Completed ModernBERT result and source prerequisite repair

[ModernBERT run 45762797430](https://github.com/edithatogo/standards_check/actions/runs/45762797430/artifacts/15089539766), ZIP SHA-256 12cd4c4353020aae30147fe44cab193cb92e1da585df108938def7953d54452c,
paired JSON SHA-256 a1f6679b7d7e48973526c4ec140dbcdfdac83f5aeec2c614911e403965599df5.
Exact source and candidate pool hash conserved; all 106 queries retained.
Macro recall@1/3/5/10 21.70%/43.40%/58.02%/80.03%, MRR .405533,
nDCG@5 .408362, 2 gained and 20 lost associations at 5, 10.102 s reranking,
456732 KiB full-process peak RSS. No evidence to replace BGE. Preserve this
negative result; model-card performance is not domain qualification.

[Issuer column run 45763128861](https://github.com/edithatogo/standards_check/actions/runs/45763128861)
ran all four focused tests successfully, then failed with exit 127 at pdftotext
version check. Reuse the existing Assurance Poppler package installation;
rerun the exact source-only lane. No real-source structural observation yet
from this job; earlier candidate PDF acquisition evidence retained.

The [orthogonal task-framing record](orthogonal-task-framing-20261126.md) supersedes the pending MiniCPM and issuer-probe status: actual MiniCPM7/36 with 29 length abstentions and the two-reader main-ID/JATS receipts are recorded there, plus a fixed RRF diagnostic and new framing arms. Preserve historical reports and independent qualification holds.

## 5 December 2026 — Liquid d1.3-ultra and Bison 31B paired development

Tracks 01/05, #111/#158; shared maintenance qualification is separately owned
by [repository-standards #297](https://github.com/edithatogo/repository-standards/pull/297).
OpenRouter documents both exact requested identifiers on its Decisions API:
[liquid/d1.3-ultra](https://openrouter.ai/liquid/d1.3-ultra) and
[baseten/bison-1](https://openrouter.ai/baseten/bison-1), USD 0.042 and 0.10 per
million input tokens respectively. Neither is a free route. Direct Baseten
advertises a mutable latest alias, not an immutable release; do not substitute
it. Bison also has [open weights](https://huggingface.co/baselabs/bison-1)
with MIT modifications and Apache-2.0 base terms; separate local rights,
runtime and resource qualification required. No exact Liquid downloadable
checkpoint verified.

The existing hosted specialist development CLI registers both named IDs on
the same fixed endpoint, preserving local explicit opt-in, exact fixture
hash, 36-request budget per arm, identity check, probability validation,
no redirects/retries and no GitHub Actions hosted execution. Tests inject
responses only. No credential accessed and no hosted call performed.
Run only after separate spend/egress/terms authorization and endpoint
compatibility canary. Bind exact requested/returned identity, actual
provider and usage to a dated receipt; model ID is not an immutable
checkpoint. Keep the current d1.2-ultra and d1-2B controls and both direct
and directional framing. The historical 36 cases are consumed synthetic
development, not an independent holdout. Compare paired gains/losses,
false equivalence, abstention coverage, full probability distributions,
Brier/calibration, latency and verified total costs, including failures;
freeze a family-disjoint independent reference before any qualification.
No routine inference, private source upload or canonical admission.

The isolated local registry-excerpt regression failed for both absent
model IDs then passed with both exact mappings (Python 3.13.5); this is
not full module or repository testing. Exact-head fixture, integration,
coverage, security, independent review and receiving-main gates pending.

Review follow-up (5 December): correct top-level test spacing. The hosted
OpenRouter path is explicitly alpha, not a stable contract. Before any
paid synthetic experiment, verify current provider documentation, archive
schema/contract digest, exact requested and returned identity, provider,
price and data terms. Prefer a versioned stable endpoint if available;
otherwise require explicit alpha-risk acceptance and a bounded compatibility
canary. A changed or unknown response schema/identity holds execution and
invalidates comparative qualification. No live calls in routine CI; no
scientific claim from a stub. Earlier Repository health run 47490669324
failed during runner setup (repository access blocked), not a test result.

## 16 December 2026 — Mammoth, Elephant and Nemotron Decision trial bindings

T01.063–064 / #111/#158, Tracks 01/05. The existing specialist development
CLI now prepares the same 36 reference-blinded synthetic System One requests
for three pinned checkpoint candidates. Shared model and runtime qualification
remains owned by `models_lang` and `repository-standards`. Plans reference the
[shared trial catalogue at revision 6282148d545656a55f91b1c610e31f6bec6339fb](https://github.com/edithatogo/models_lang/blob/6282148d545656a55f91b1c610e31f6bec6339fb/catalog/decision-trials.json).
These are consumer bindings to the existing fixture, not another model
runtime or an admission. Its prospective independent evaluation conditions
remain distinct from this already-consumed 36-case development comparison.

| Candidate | Source revision | Publisher terms | Native requirement |
| --- | --- | --- | --- |
| [Base Labs Mammoth 27B](https://huggingface.co/baselabs/mammoth-1/tree/858aab610d4d124315ebf72d2f36c5e7341f758f) | `858aab610d4d124315ebf72d2f36c5e7341f758f` | MIT AND Apache-2.0 | OneJev qev and publisher `serve.patch`; CUDA; 16,384-token input |
| [Base Labs Elephant 9B](https://huggingface.co/baselabs/elephant-1/tree/2e80345f1e41b2c1eaff8ae2538c0ac657210c44) | `2e80345f1e41b2c1eaff8ae2538c0ac657210c44` | MIT AND Apache-2.0 | Same native decision runtime and input limit |
| [NVIDIA Nemotron 3.5 Decision 8B BF16](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16/tree/23d5cfcfa6df559b92b1d4be81c7d980055f829e) | `23d5cfcfa6df559b92b1d4be81c7d980055f829e` | OpenMDW-1.1 | Native Decision System One server; CUDA BF16; 131,072-token model limit |

The checkpoint paths use `--plan-only` and never open a transport, load code
or weights, or claim that inference ran. Plans retain the fixture hash,
source revision, request budget and native `/v1/systemone` path, with
`executed_checkpoint_revision: null`. A qualified server must bind its
served model name and actual checkpoint/runtime before those requests can be
executed and compared. There is no chat-completions or generative fallback.
NVIDIA's plan explicitly requests `state_sees_own_question`; the different
attention layout needs a separately labelled arm. Resource limits, pinned
runtime review, response parity and independent calibration remain open.
The published context limit is metadata, not a qualified serving allocation.

Prepare each plan offline, substituting any one of the three exact model IDs:

```sh
python -m scripts.hosted_specialist_development \
  --model baselabs/mammoth-1 --plan-only --max-requests 36 \
  --output /tmp/mammoth-decision-plan.json
```

The initial trial binding made the separately named, mutable Baseten aliases
available through the explicitly opted-in hosted diagnostic lane:
`decision-models/baseten-mammoth-27b-latest` and
`decision-models/baseten-elephant-9b-latest`. Their fixed endpoint is
`https://inference.baseten.co/v1/systemone`, using `BASETEN_API_KEY` with the
publisher's `Api-Key` authorization scheme. See the current
[Mammoth](https://www.baseten.co/library/mammoth-1/) and
[Elephant](https://www.baseten.co/library/elephant-1/) API examples.
These aliases are not evidence that the pinned downloadable checkpoint ran.
Receipts mark the alias mutable and leave executed checkpoint revision null.
The existing explicit hosted flag, 36-request budget, public synthetic input,
strict identity and probability checks, no redirects/retries, and no hosted
execution in GitHub Actions all applied. No live call or credential access was
performed for that change. The [free-public-only restriction below](#free-public-runners-only--16-december-2026)
now holds these two hosted aliases before credential or transport access,
including when the earlier hosted opt-in flag is supplied.

The source cases remain consumed development data. Existing direct and
directional thresholds are fixed diagnostics, not independently calibrated
correctness probabilities. Invalid distributions continue to abstain.
Compare paired gains/losses, false equivalences, abstention, distributions,
latency, failures and actual cost under matched inputs before considering
independent evaluation. Canonical packs promoted: zero.

Validation: nine new regression cases failed on the prior PR head; all
19 hosted specialist tests pass with the consumer bindings, including
unchanged OpenRouter controls. On Python 3.12.16 with the hash-verified CI
dependency lock, the full offline Python suite passed: 993 passed, three
skipped. Markdown/index, foundation, pack, artifact and Conductor link
validation passed, as did scoped Ruff formatting/lint and Bandit. The quick
profile's Python portion passed before changes; its Rust format step could
not run because Cargo was unavailable. Hosted full CI and native Rust checks
remain receiving gates. Independent source/protocol review found no material
issue; native runtime execution and scientific reference gates remain open.
Rollback is the scoped trial-binding commit; prior providers and controls
remain in the same harness.

## Free public runners only — 16 December 2026

The owner's current instruction limits these requested decision trials to
free public runners with a total spending ceiling of USD 0. The earlier paid
A100 proposal is cancelled. The shared
[execution policy](https://github.com/edithatogo/models_lang/blob/main/docs/free-public-decision-runners.md)
and `runner_policy` in its trial catalogue govern eligible routes: standard
GitHub-hosted runners in public repositories for offline checks, and anonymous
public ZeroGPU only within the actual available free quota. Quota exhaustion
is a hold; it does not authorize a paid fallback, account upgrade or credential use.

`scripts.hosted_specialist_development` rejects the two requested Baseten aliases
before reading the environment or creating a session. Their earlier hosted flag
cannot override this restriction. Historical alias metadata and synthetic
contract tests remain available, with no claim that a pinned checkpoint ran.
The three pinned `--plan-only` routes, native bundle export and saved-response
evaluation remain offline operations.

The [standard public GitHub hardware](https://docs.github.com/en/actions/reference/runners/github-hosted-runners)
provides no CUDA GPU and is insufficient for these exact BF16 serving runtimes.
[Larger and GPU runners are billed even for public repositories](https://docs.github.com/en/billing/concepts/product-billing/github-actions)
and are excluded. Any eligible free execution still needs the existing exact
checkpoint, native response, runtime and quota evidence. An unverified model
echo, a mutable hosted alias or a quantized substitute cannot close those gates.
The frozen protocol, fixture, parser source pin, calibration and scientific
qualification requirements remain unchanged.

## Native request bundles and saved-response evaluation — 16 December 2026

T01.063–064 / #111/#158. The native development companion connects the same
36 consumed synthetic cases to the shared `models_lang_decisions` contract.
It exports a request bundle for each pinned Mammoth, Elephant or Nemotron
checkpoint and evaluates a complete saved run from the shared runner. Neither
operation opens transport, reads credentials, downloads weights or performs
inference. Runtime admission and independent scientific qualification remain open.

The protocol is
[native-decision-development-v1.protocol.json](../../contracts/examples/native-decision-development-v1.protocol.json),
with raw SHA-256 `d56791d2c6a7b48cde0972625ab6c6247998152c3c43b439c4786b614bf5ee98`.
It freezes the existing four native **choice** questions and their option order,
the fixture hash, 36-case denominator, legacy B-relative-to-A orientation and
existing diagnostic thresholds. The shared contract also supports native `noul`
and `score`; this experiment does not replace its frozen choice tasks with those
primitives. A response with the wrong primitive is rejected.

Request hashes preserve question and criteria insertion order. Reversing the
criteria changes the request digest, and rehashing such a request cannot admit it
into this frozen trial. The earlier `--plan-only` export also retains that
order. Each saved-run evaluation verifies the actual bundle-file hash, protocol,
fixture, checkpoint and complete ordered case/request inventory before scoring.
The shared validator rechecks the raw responses and any supplied normalization;
consumer code does not duplicate the provider parser or transport.

Every error remains an abstention in the 36-case denominator. Valid answers
retain the full probability vector and separate `provider_confidence`. A high
provider confidence cannot override the existing equivalence or directional
thresholds. Native runtime output-token counters remain nonnegative measurements;
they are not assumed to mean generated prose or required to be zero.
These values are diagnostic model outputs, without calibrated
probability-of-correctness or independent reference claims. Preflight results
cannot be evaluated as response measurements. Output records the saved source's
execution mode separately from this evaluator's `inference_executed: false` and
`new_requests: 0`; `executed_checkpoint_revision` remains null because a saved
ledger alone does not attest the weights that ran.

### Reproduce offline

Python 3.12 is the existing consumer CI profile. CI checks out the shared adapter
at immutable source revision `ae72bcc2c39e2ea91319af5b11e29d69547ec987` and adds its `src` directory
to the test import path. The existing hash-closed Python wheel environment
remains unchanged. To use a local checkout of that exact source:

```bash
git clone https://github.com/edithatogo/models_lang.git ../models_lang-decisions
git -C ../models_lang-decisions checkout --detach ae72bcc2c39e2ea91319af5b11e29d69547ec987
export PYTHONPATH="$(cd ../models_lang-decisions/src && pwd)"
python -m scripts.native_decision_development \
  --export-model baselabs/mammoth-1 --output target/mammoth.bundle.json
```

Use `baselabs/elephant-1` or
`nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16` for the other frozen candidate.
The shared runner owns replay, preflight and explicitly authorized execution.
Once it has produced a complete saved ledger for these exact bundle bytes:

```bash
python -m scripts.native_decision_development \
  --bundle target/mammoth.bundle.json \
  --evaluate-run target/mammoth.saved-run.json \
  --output target/mammoth.evaluation.json
```

Output paths must be new; bundle and evaluation files are never overwritten.
The evaluator fails closed on modified or partial evidence. Its report binds
the exact source file hashes, retains failures and preserves all existing
scientific and canonical-pack holds. This software increment includes synthetic
response fixtures for contract regressions; those fixtures are not observed
model results. No actual Mammoth, Elephant or Nemotron inference was performed
for this change. The initial environment interruption prevented local execution.
After recovery, 44 focused native, hosted and bootstrap regressions passed on
Python 3.12.16 using the pinned shared source. The independent review's omitted
error-normalization case first failed, then passed after correction. Optional
successful-record error fields and exclusive output creation also have observed
failure-first regressions. Ruff lint,
format and diff checks passed; the full suite remains a hosted receiving gate.
