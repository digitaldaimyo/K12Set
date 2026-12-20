# P7 — Consolidated specification and authority map

**P7 baseline 0.9.0; P8 supplement 0.10.0 — design review candidate, not owner-approved implementation or production.**

## 1. Research contract

K12Set studies how ordering an otherwise identical text corpus changes the learning trajectory of a newly initialized causal language model. The educational analogy motivates explicit prerequisites, progression, reinforcement and integration; neither chronological grade nor observed performance establishes a cognitive developmental stage. The core experiment isolates the effect of the **specified ordering policy**, not the existence or causal necessity of an individual prerequisite or superiority of curated curricular content to an ordinary corpus. Independent benchmark families, retained competence, transfer and computational efficiency matter alongside final accuracy. Negative, null and inconclusive results are valid outcomes.

A K–12 scope blueprint is the long-term authoring atlas; the bounded pilot is deliberately not a comprehensive school curriculum. Text-only tasks are not evidence of sensory, motor or social competence. The project will grow from validated vertical slices, not fill 65 cells indiscriminately.

## 2. Authority and versioning

Read this document and [gates](38_owner_decisions_and_release_gates.md) first. These define the P7 authority boundary; P8 docs/39–42 add operational governance and automation within those gates, without overriding scientific, rights or QA requirements. Earlier docs retain design history. Within the current revision, the most specific applicable contract below governs; machine-readable records are the normative instance of a design, not certification of validity. Any conflict that changes scientific meaning, permissions or acceptance requires a logged decision and migration; do not silently choose one. Draft schema version strings remain the phase-specific versions that bind existing records; this revision strengthens their scope/status constraints, so pin the **schema bytes** as well as the version string.

| Contract | Design reference | Machine-readable authority |
|---|---|---|
| Charter, intended inference | 00–05, 35, 36, 38 | decision and issue registers |
| Competency ontology, OR-of-AND routes, support, co-introduction | 06–08; actual exposure refined by 31 | pilot/competency_registry.json; pilot schema; P1 fixture illustrative only |
| Broad scope and selected pilot | 09–15 | blueprint/k12_scope_sequence.json; pilot scope coverage, traceability, unit plan and budget |
| Rights and source matching | 16–19 | acquisition eligibility policy, candidate catalog, exact-item registry and match plan |
| Document production and independent QA | 20–24 | production slot plan, QA policy, per-record schemas and isolated fixture |
| Holdouts, contamination and scoring | 25–29; cadence superseded by P6 | assessment policy and reservation plan; protected item, answer, split and evaluation schemas |
| Training and experiments | 30–34 | experiment policy; schedule reference, inventory, schedule, run, update and preregistration schemas |
| Handoff, release and evidence | 35–38 | handoff audit_registry.json, implementation_plan.json; aggregate linter |
| Autonomous operation and bounded authority | 39–42, CODEX_KICKOFF.md | operations/operations_policy.json; operation job and grant schemas; isolated fixture and P8 linter |

All machine-readable paths above are relative to curriculum/ except schemas and scripts. Public policy values are proposed until their specific approval gate. A fixture never becomes a live record by editing a classification string. A schema-valid record is not provenance, independent review, or authorization.

## 3. Consolidated corpus and evaluation design

| Planned design inventory | Count |
|---|---:|
| K–12 grades / domains / broad scope cells | 13 / 5 / 65 |
| Selected partial / cross-domain application only / deferred cells | 49 / 6 / 10 |
| Pilot competencies / units / requirement rows | 78 / 50 / 411 |
| Structural requirements (target rows / expanded links); support edges | 58 / 106; 32 |
| Direct / worked / controlled / contextual / reinforcement / integration slots | 172 / 440 / 156 / 200 / 224 / 51 |
| Total slots / alternative-route reservations | 1,243 / 12 |
| Estimated single-pass text tokens (min / target / max) | 132,470 / 233,305 / 374,230 |
| Collection candidates / approved exact items | 15 / 0 |
| Dev / final proposed prompt counts | 776 / 1,552 |
| Dev / final family reservations | 394 / 394 |
| Dense sentinel | 128 dev probes over 16 competencies |

A reservation is not a real document, family, permission or item; there is no material coverage yet. Authentic contextual readings may not be silently replaced by synthetic text. An eligible item is reviewed for the exact edition and intended actions. Generator and scorer contexts are disjoint from withheld items and answers. Controlled worlds have independently defined truths, verified calculations and permissible projections; training gets only revealed text. A document carries immutable revision, provenance and semantic family identifiers, reviewer decisions, exposure spans, actual task demands and route witnesses. Tokenization fits the approved train partition only. A frozen selection is a complete one-document-per-slot manifest unless a new, explicitly versioned pilot definition is approved.

## 4. Dataflow, invariant boundaries

1. Contract -> unit -> requirement -> stable slot -> eligible pathway/rights decision.
2. Candidate extraction or original/controlled authoring -> canonical document -> independent QA and family assignment -> selected revision.
3. Independently drafted dev/final assessments + candidate training family fingerprints -> protected component audit -> independently calibrated scores -> disjoint freeze; quarantine conflicts and re-audit. The train loader never reads evaluator files.
4. Exact approved text -> train-only tokenizer -> document-isolated tensors (BOS input, text/EOS labels, right padding) -> full occurrence inventory -> six schedule manifests. Preserve text-only inputs; metadata is scheduling/audit-only.
5. Fixed initialization paired across A–F, fixed optimizer/config/occurrences, actual audited update events -> checkpoints -> isolated evaluator -> paired statistics.
6. Release only the subset allowed by item rights, security policy, owner authorization and disclosure review; publish negative outcomes too.

Freeze order: versioned curriculum and scope, rights and reviewed materials (with candidate family identities), private assessments and all split audits, approved corpus/assessment manifests, tokenizer and exact occurrence inventory, schedules and execution/environment configuration. Development may choose capacity and refine protocol; confirmatory plan and seeds are frozen before opening final. Every change invalidates dependent digest references, requires regeneration/re-audit, and is logged. No silent retries, split substitutions, schedule exceptions or post-hoc selection.

## 5. Experimental contract

A shuffled; B ascending grade; C spiral; D reverse grade; E independent reviewed difficulty; F graph readiness. All use identical document/copy multiset, initialization per paired seed, tokenizer, context length, optimizer updates and padding shape. F credit requires one complete verified direct-owner occurrence in a prior successful optimizer update; OR alternatives are AND within each route and each required group must be satisfied. Same-batch credit is forbidden; reserved routes are mandatory for designated docs; reject unavailable ready batches. Never relax the graph to make F finish. Grade and difficulty are comparisons, not evidence of structural necessity. No schedule learns from assessment outputs.

Proposed capacity: conventional small decoders (about 1.15M, 3.20M, 7.02M parameters), byte BPE vocabulary 2,048, context 768, R=16 and batch 16. On the target estimate: 19,888 occurrences, 1,243 updates, 3,752,768 labels with EOS, 15,273,984 padded positions. Actual text/tokenizer and measured compute will govern; same final inventory does not imply equal labels at intermediate updates or equal elapsed time.

Primary planned endpoint is final direct full-credit accuracy, families averaged within competency, then equally weighted competencies. Paired F–A and F–E with multiplicity correction; proposed practical effect 5 points, confirmation 8–16 new paired seeds subject to predeclared feasibility/power. No final peeking or test-set-driven tuning. Learning rates, checkpoint cadence, capacity, seeds, budgets and thresholds remain provisional; see 30–34. Report learning curves by updates and realized labels, retained achievement, secondary construct scores, label-normalized loss and negative results; distinguish direct mechanism claims from order effects.

## 6. Evidence and handoff

Current evidence: deterministic public plan builds, schema/graph/count and synthetic fixture tests, no production material, real family identities, model training, GPU throughput, or evaluation scores. The design is review-ready, not research-ready. [Critical audit](36_critical_audit_and_risk_register.md) records unresolved flaws; [work packages](37_implementation_work_packages.md) give ordered acceptance tasks. [Owner gates](38_owner_decisions_and_release_gates.md) require affirmative approval at each boundary. Approval to publish planning docs is not approval to acquire, generate, disclose or train.
