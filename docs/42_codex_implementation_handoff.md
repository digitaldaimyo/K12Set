# P8 — Codex kickoff and autonomous execution contract

The kickoff prompt in [CODEX_KICKOFF.md](../CODEX_KICKOFF.md) is intended for the owner to submit to Codex. **Its presence in this repository does not authorize anything.** Submission by the owner explicitly grants a narrow G0 engineering assignment only. Do not claim G0 passed solely from reading this file; verify the actual instruction from owner and record scope in the work report. An authenticated G0 implementation authorization is not a G1–G6 grant. The planning state remains unapproved for real operations.

## First milestone: I00 (with optional bounded fixture engineering)

The agent should implement in a feature branch and submit a single reviewable PR, using the baseline planning commit; do not rewrite history or replace the science design. If tools only support local work, deliver a patch/report rather than claiming PR. Use existing schemas and validators rather than regenerate registries. Prioritize a small deterministic working CLI/pipeline over infrastructure for theoretical scale.

M0.0 baseline: read AGENTS.md, docs/35–42, P0–P6 relevant specs, run aggregate and P8 validators, record environment and initial test output. Identify contradictions or gaps; propose changes separately instead of silently editing science or scope.

M0.1 foundations: Python package (src/k12set/), pyproject, reproducible dependency/environment manifest, typed contracts, canonical object/file/tensor hashing interfaces and migration/digest pins, fixtures with isolated namespace. CLI plan/validate/status/dry-run; clear errors and deterministic outputs. No real adapters enabled. Build integration tests against existing public plan and all 1,243 slots without generating content.

M0.2 control plane: local durable SQLite/event/attempt/quota ledger, job identity and DAG compilation, fenced leases, dependency check/CAS, fail-closed typed approval port and test-only auth, quota reserve/settle/reconcile, unknown outcome stops, pause/cancel/revoke, dry-run isolation, idempotent restart and public report redaction. Use fake deterministic provider only. Include test vectors for P8 job and grant schemas; tests prove fixture grants cannot unlock live action. No credential use, external provider/discovery calls or paid GPU.

M0.3, only after M0.1/M0.2 checks pass: fixture-only I03/I04 slice (within kickoff G0 scope) using invented data distinct from real corpus. Verify store namespaces, channel/reveal/QA/partition allowlists, independent oracle, document-to-token adapter or explicit mock with limitations, A–F sample schedule audits. If feasible with installed local dependencies, CPU smoke with observed tensors/optimizer events; otherwise mark not completed and explain exact blocker. Do not treat P6 simulator traces as empirical observed training. The agent may stage educational-review worksheets for I01 and G1 metadata-only preflight proposal offline; no fabricated independent review, real source searches, item approval or acquisition. No protected real assessment creation.

## Required acceptance/report

- All prior planning validators and P8 validator succeed; new unit/integration/adversarial tests run with commands and exact evidence, no hidden network dependency during tests.
- Demonstrate job idempotence, revision/lineage failure, quota concurrent reservation/no overrun, crash/restart/fence, ambiguous effect holds, approval scope/expiry/revocation, forbidden fixture promotion, protected canary deny and redaction. If partial, report failures and follow-up.
- Include actual code/config/digest references, measured local test duration and limitations. A small fixture-only dry-run report with no live counts, no provider calls or paid training. Preserve phase/task status: only actual completed, verified work may be marked complete; leave I01 semantics and G1–G6 unapproved.
- One concise owner-facing report / PR summary: completed and remaining milestone criteria, critical issues with options, any changes to proposed implementation assumptions, exact tests, actual spend/requests/GPU (expected zero), progress status, and one recommended next grant (G1 scoped metadata inspection if prerequisites/evidence satisfied, otherwise concrete missing work). No implicit approval, no selecting real corpus or opening final evaluation.

Stop after this bounded kickoff scope even if additional gates look feasible. The coordinator should eventually support autonomous routine production under owner's finite grant, but initial task is infrastructure, not production. No special model/provider choice, recurring automation, cloud service, account or API credential assumed.
