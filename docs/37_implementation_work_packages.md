# P7 — Implementation handoff and work packages

Read 35, 36 and 38, then the referenced detailed phases. Use the [machine-readable work plan](../curriculum/handoff/implementation_plan.json) for dependencies, outputs and acceptance. All tasks remain not started; completed planning fixtures are not production implementations.

| WP | Scope | Artifact and acceptance |
|---|---|---|
| I00 | Offline repository engineering | Typed package, tests, reproducible environment lock, CLI validation, manifest/canonical digest adapters, exact public planning rebuild. No acquisition or LLM calls. |
| I01 | Educational validation | Reviewer worksheet for all 78 contracts and routes, blind boundary-case/alternative-route audit; explicit revisions and sign-off. |
| I02 | Rights and authentic material feasibility | Owner-approved metadata-only stratified 12-unit preflight per 19, activity rights evidence, gaps/yield/independent source families; proposed revisions rather than synthetic fallback. |
| I03 | Protected infrastructure | Local test-only ACL, train/eval store partition, deny-by-default readers; audit canaries, stable ID/revision/digest binding and safe export. |
| I04 | End-to-end engineering slice | Use invented, isolated fixture data across roles; independent calculation and review, document-to-token adapter, partition and scorer tests, all A–F schedules, actual CPU optimizer/log smoke; no fixture score or artifact considered scientific. |
| I05 | Reviewer and scorer calibration | Authorized non-final calibration examples, reference answers independently verified, blind rubric review, adjudication, measured cost and agreement. |
| I06 | Bounded production preflight | Approved small slice spanning grades, roles, route alternatives, authentic and controlled cases. Measured actual yield, quality, cost, role distribution, demands, no unauthorized data; explicit go/no-go. |
| I07 | Full pilot corpus | Complete approved 1,243-slot (or versioned revised target) corpus and real QA, immutable selection manifest, source action audit, closure of semantic and budget gaps. |
| I08 | Protected assessment and split freeze | Real disjoint families, scorer validation and reviewer attestation, partition checks against corpus, sealed final, separately approved manifests; no final scores. |
| I09 | Real tensor/schedule dry run | Train-only tokenizer, exact counts, all conditions and seeds preflight, logged observed input/label/mask and schedule invariants; verify failed/resumed updates on a non-confirmatory smoke run. |
| I10 | Capacity and pilot development | Authorized measured GPU profiling in small candidate models, common protocol, 3-pair development pilot, workload and dispersion estimates; no final access. |
| I11 | Confirmatory preregistration | Frozen endpoint, seeds, model/checkpoints, failure handling, analysis code and budget; owner approval, independent split attestation. |
| I12 | Confirmation and analysis | Fresh paired runs, sealed final evaluator, paired effects/uncertainty and correction, deviations/exclusions with paired accounting; report outcomes without cherry-picking. |
| I13 | Mechanistic and release review | Follow-up sham/role/spacing controls and targeted edge interventions (new holdout as needed), documentation and rights/security release review; review only before G6, then separate approvals for additional runs and each public artifact. |

## Implementation details

Start with I00 only if explicitly authorized: create a conventional Python package (`src/k12set/`, modules contracts, curriculum, sources, production, partition, evaluation, scheduling, training; tests/ and command entry points). Keep public plan scripts deterministic and backward-compatible; separate engineering fixtures from real material using an independent namespace. No data glob, no implicit downloads, no external queries, no GPU spending. Unit, integration and adversarial tests must include impossible routes, duplicate IDs, empty batches, invalid revisions/digests, missing EOS/masks, label truncation, stale review records, fixture promotion, family merge leakage, permissions denial and failed/restarted updates. A small CPU simulation with invented data may be proposed for I04; it is not a capacity probe or actual dataset.

Hash contracts: retain existing canonical JSON object digest convention (UTF-8, sorted keys, compact separators, ensure_ascii=False) and exact file-byte SHA-256 for file references; avoid conflating these; reject nonfinite numeric values and ambiguous Unicode normalization at ingestion, document original/raw hash versus normalized text hash. Pin serializer Python/library versions and cross-platform fixture vectors; hash tensor bytes with explicit dtype/shape/endian and mask semantics. A change requires migration and recomputing dependent hashes. Never retag a fixture to use it in a real manifest.

Acceptance evidence for each task comprises versioned artifacts, independent test commands/results, unresolved issue IDs, reviewer/owner decisions where applicable and a reproducible runbook; evidence of an earlier task does not imply later approval. If an acceptance threshold cannot be met, stop, document the issue, propose alternatives and obtain approval rather than bypass controls.

There is no implementation authorization in this release. The next productive assignment is I00, after design review and explicit approval, concurrent planning for independent curriculum review and rights decisions without acquiring materials.
