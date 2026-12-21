# 05 — Decision register

**Status:** Draft 0.4.0. Maintained throughout planning.

Statuses:
- ALIGNED: reflects the user's discussion and agreed overall direction; subject to formal specification review.
- PROPOSED: recommended design decision, not yet formally approved.
- OPEN: unresolved; owner review or pilot evidence required.

## Decisions and requirements

| ID | Status | Decision | Rationale / effect |
|---|---|---|---|
| D01 | ALIGNED | Build a K–12-inspired training curriculum, then a matching dataset | The research concerns hierarchical, cumulative skill and knowledge acquisition |
| D02 | ALIGNED | Define material collection and curriculum jointly | A corpus must fulfill educational requirements rather than merely be sorted after collection |
| D03 | ALIGNED | Use real and controlled material; diverse instructional formats | Supports authentic language and precise hypothesis tests |
| D04 | PROPOSED | Represent competencies and dependencies separately from grade and schedules | Enables causal comparison and reassignment |
| D05 | PROPOSED | Initial text-only, English, autoregressive training from scratch | Limits ambiguity and isolates learning order |
| D06 | PROPOSED | Primary fixed-exposure comparisons A–F before adaptive work | Controls token quantity and repetition |
| D07 | PROPOSED | Include explicit and implicit exposure annotations | Reduces false claims that advanced concepts are unseen |
| D08 | PROPOSED | Maintain provenance and rights-separated pools | Auditability and potential release flexibility |
| D09 | PROPOSED | Split assessments by families and build independent verification | Reduces test contamination and shortcut risks |
| D10 | PROPOSED | Validate a complete vertical slice before full-scale corpus | Early defect discovery and resource estimation |
| D11 | PROPOSED | Pilot approx. 0.1–0.5M tokens, first substantial corpus approx. 15M | Workload hypothesis, not a fixed budget or minimum useful scale |
| D12 | PROPOSED | Track exposure inventories and schedule manifests independently | Ensures ordering is the manipulated variable |
| D13 | PROPOSED | Preserve grade assignments as revisable metadata, use stable competency IDs | Avoids unnecessary identity churn |
| D14 | PROPOSED | Success includes negative or null findings | Scientific integrity |
| D15 | PROPOSED | Distinct domain/family, concept and measurable competency registry types | Prevents conflating subject classification, exposure, and ability |
| D16 | PROPOSED | Define competencies by bounded observable task contracts; choose coarsest independently teachable, assessable, reusable granularity | Avoids broad untestable topics and per-example fragmentation |
| D17 | PROPOSED | Encode structural requirements as conjunctive groups with alternative conjunctive routes | Preserves alternative valid methods and integrative requirements |
| D18 | PROPOSED | Keep structural task requirements separate from pedagogical support, co-introduction, and reinforcement exposure | Avoids assuming instructional causality |
| D19 | PROPOSED | Require an acyclic structural union graph in pilot, source grades no later than target | Conservative interpretability and validation |
| D20 | PROPOSED | Fixed graph-aware eligibility based on predeclared prior exposure, not assessment mastery | Separates fixed sequencing from adaptive intervention |
| D21 | PROPOSED | Use a water/resource example crossing all grades/domains to stress-test ontology | Illustrative only; educational contracts require P2 review |
| D22 | PROPOSED | Stable human-readable namespaced IDs, grade integer metadata, independently versioned records | Reproducible lineage when classification changes |
| D23 | PROPOSED | Common five-domain core through all 13 grades with bounded extensions | Broad model education while preserving cumulative threads; no exclusive early specialization |
| D24 | PROPOSED | Scope separated into 65 planning cells and 13 longitudinal threads; actual competency contracts mapped afterward | Breadth and inter-grade coherence without conflating topics with competencies |
| D25 | PROPOSED | Explicit computing progression and substantial literature, cultural, historical and civic content | Avoid accidental restriction to mathematics/science or template tasks |
| D26 | PROPOSED | Use geographically diverse real world core, with US topics as one case; text-only capacities | Broad factual context without unsupported sensory or developmental claims |
| D27 | PROPOSED | Pilot water/resource plus independent inventory/transport computational and authentic reading contexts | Multiple paths and convergence, controlled-world transfer |
| D28 | PROPOSED | Planning envelope around 60–100 pilot competencies and 0.1–0.5M tokens | Feasibility hypothesis, never a sufficiency threshold or artificial node-count target |
| D29 | PROPOSED | Distinguish broad scope coverage, instructional material coverage and empirical mastery | Explicit omissions and honest dataset claims |
| D30 | PROPOSED | Concrete bounded pilot with 78 competencies preserving all P1 seed IDs and 50 primary-introduction units | Connected mathematical, informational and computational progression |
| D31 | PROPOSED | Exactly one primary introduction owner and separate later review requirements per pre-capstone competency | Enables countable coverage without conflating repeated exposure and ownership |
| D32 | PROPOSED | Slot-based material requirements separated from actual source documents and occurrence inventory | Unit/role/route accountability and budget traceability |
| D33 | PROPOSED | Distinct worked-document slots for accepted alternative routes; conservative all-route topological witness for design only | Validates feasibility while preserving route policies as experimental choices |
| D34 | PROPOSED | 4 authentic reading slots per unit and 2 controlled variants per competency | Explicit diversity and controlled transfer demand; source/QA feasibility pending |
| D35 | PROPOSED | At least one later explicit review obligation for each of 76 pre-capstone competencies | Native curriculum cumulative design, not added condition-specific exposure |
| D36 | PROPOSED | 1,243 prospective document slots, target 233,305 estimated tokens, assessments separate | Derived workload estimate, not actual corpus count, tokenizer length or effectiveness threshold |
| D37 | PROPOSED | Core screening priority: documented applicable PD, CC0, CC BY 4.0; quarantine unclear/ND, keep NC and SA pools separate | Simplify auditing without asserting legal conclusions or downstream model licensing |
| D38 | PROPOSED | Approve exact item/edition/part and intended actions, not source publisher | Access, retention, training, adaptation and release are distinct permissions |
| D39 | PROPOSED | 15 collection candidates, every ledger row mapped to ordered pathways, candidate matching offline | Discovery only; no approved sources or changed slot counts |
| D40 | PROPOSED | Contextual reading authentic-only, two independent families per unit targeted, no generated fallback | Preserve natural distribution and meaningful source variety |
| D41 | PROPOSED | Bounded search, role-based generation, no hidden adaptation | Efficient collection while retaining explicit gaps and provenance |
| D42 | PROPOSED | 12-unit feasibility batch before sourcing scale-up; distinct rights/content review and time measurement | Measure practical yield and cost rather than assume availability |
| D43 | PROPOSED | One immutable candidate revision selected per stable slot, content hash and append-only events | Provenance, resume and exact coverage accountability |
| D44 | PROPOSED | Evidence spans, actual prerequisite demands, direct teaching vs other exposure; no hidden curriculum labels in serializer | Prevent conflating presence, exposure and mastery |
| D45 | PROPOSED | Formal semantic intermediate + independent oracle of rendered task, claims/reference/rubric review as applicable | Correct internal answers do not guarantee correct learner text |
| D46 | PROPOSED | Separate truth store, authorized per-slot projection and channel/instance isolation; self-contained givens default | Controlled facts without evaluation leakage or schedule-dependent edits |
| D47 | PROPOSED | Mandatory quality gates, separate author/reviewer, anchored multi-axis rubric and difficulty, calibration and risk-based audits | Distinguish deterministic validation from semantic evidence |
| D48 | PROPOSED | Exact slot/route/family coverage, no unresolved hard gaps, immutable manifest after P3–P7 checks | No premature training-ready claims or silent substitutions |
| D49 | PROPOSED | K12Set repository holds cumulative design draft; raw/assessment/truth stores and unapproved content excluded | Explicit project destination; no implied data or model release |
| D50 | PROPOSED | 78 competency direct/near strata, supplemental composition, far, calibration and route diagnostics; 2,328 planned items / 788 family reservations | Bounded explicit coverage, no actual benchmarks or scientific adequacy claim |
| D51 | PROPOSED | Train/dev/final/fixture/quarantine separation; hard-family connected components split atomically, soft edges adjudicated | Prevent source/template/world lineage leakage without banning shared abstract skills |
| D52 | PROPOSED | Separate protected author/evaluator/auditor roles, no public real prompts/keys/fingerprints; sealed final, dev read-only for fixed schedules | Prevent direct and feedback leakage |
| D53 | PROPOSED | Full-credit all mandatory criteria, equal family then competency macro direct endpoint, other constructs separate | Account for competence without hiding disqualifiers or task-family imbalance |
| D54 | PROPOSED | Dense fixed 16-competency/128-item dev sentinel, broader dev milestones, matched token and exposure-aligned trajectories | Track progress, retention and anticipation without evaluation burden or adaptive feedback |
| D55 | PROPOSED | Blinded independent scoring, dev-only calibration and shortcuts, final freeze before confirmation | Avoid grader and selection confounds |
| D56 | PROPOSED | From-scratch 1.15M/3.20M/7.02M decoder candidates; deterministic train-only byte BPE shared across arms | Capacity fit to small corpus; vocabulary prepass shared and disclosed |
| D57 | PROPOSED | R16 equal copy inventory, one right-padded 768-position document sequence, 16 docs/update, constant global label-loss denominator | Exact final content/compute-shape parity and document context; intermediate real-label counts vary |
| D58 | PROPOSED | A–F concrete deterministic algorithms, F credit only after successful earlier update with verified owner-direct occurrence; no support preference or adaptive feedback | Isolate order and avoid same-update fake precedence |
| D59 | PROPOSED | Fixed update checkpoints, report actual label prefixes; optional precomputed label-aligned updates | No false claim of exact intermediate token/update parity |
| D60 | PROPOSED | Paired fresh initial states and independent RNG namespaces, full delivery/tensor and resume audits | Reproducibility and exact actual treatment fidelity |
| D61 | PROPOSED | Capacity dev, six-arm 3-pair pilot, 8–16 new confirmation pairs subject to prospective variability and budget | No final-peek tuning, no power guarantee |
| D62 | PROPOSED | F–A and F–E primary direct macro contrasts, paired seed inference Holm .05, δ=5 percentage points proposed | Explicit estimand and multiplicity, no item pseudoreplication |
| D63 | PROPOSED | B–C, recency/length/sham/local edge control follow-ups, adaptive G separate; report incomplete blocks/failed runs | Distinguish broad order from mechanism and avoid selective outcomes |

## Open questions by gate

### P1: Competency framework (proposal ready for review)
- Review the proposed distinct concept registry, competency granularity, task types, grade-independent IDs, AND/OR structural requirement semantics and supporting/co-introduction links (D15–D22).
- Review representative fixture task contracts and edge rationale; reclassify any purported structural edge which is merely useful teaching background.
- Decide whether additional record types, family nesting or alternative route semantics are justified before expanding.
- Confirm text-only interpretation of foundational competencies; do not claim perceptual or oral ability from a textual probe.

### P2: Curriculum blueprint (concrete pilot proposed; review pending)
- Review the 78 competency contracts, revised seed scopes and direct/alternative route vs pedagogical support rationales; the passing linter is not proof of validity.
- Review the 50 units, versioned scope/outcome/topic anchors, thread mappings, separate capstones, explicit later review obligations and proposed document counts. Confirm selected/secondary/deferred scope and text-only common core.
- Decide whether to revise any competency, scope placement, source demand, review requirements or token-estimate targets following educational and source feasibility review. Preserve revisions and rerun checks.
- Controlled-world fact/reveal store, actual source eligibility, production schema and QA, assessment items, exposure criterion and occurrence schedule are explicitly later gates.

### P3: Acquisition
- Candidate source catalog and sample plan are proposed in docs/16–19; item-level evidence, actual feasibility/yield, applicable jurisdictions, intended use/release and owner approval remain pending.
- Initial preference counts derived from requirement roles; actual original/acquired/programmatic balance, genre, source-family distribution and document length measured after authorized feasibility.
- How to handle outdated sources, conflicting factual references, diagrams and nontextual educational tasks?

### P4: Production and QA
- Proposed schemas and pipeline in docs/20–24; provider/model/version, output terms, actual cost caps, authentic feasibility and production adapters remain to be chosen.
- Review proposed gates, rubric, calibration sample and audit thresholds; recruit independent reviewers and test actual error detection and workload.
- World/projection contract and isolated fixture defined; actual water/inventory rule generators, full independent oracles, partition assignments and protected split audits pending.

### P5: Assessment
- P5 design in docs/25–29; actual private item/family allocation, authorization, scorer development and calibration, real split audits, holdout freeze and review remain pending.
- Final response formats, rubric anchors, actual far/near shift validation, budget and feasibility, shortcut audit sensitivity remain to be tested. Recall diagnostics and held-out language-model NLL corpus unresolved.

### P6: Experiments
- P6 candidate defaults and schedule simulator in docs/30–34; actual approved corpus/tokenizer, model capacity, GPU profiling, costs, seed count and final owner authorization pending.
- Document-isolated fixed right padding and mean-label normalization proposed; actual label prefix/length effects, model and grader feasibility, endpoint precision and cost need empirical preflight.
- Run matched A–F, diagnose realized order differences and preregister later recency/length/sham/local edge controls; causal mechanisms not inferred from F superiority alone.

### P7: Handoff
- K12Set repository selected. 0.9.0 is a consolidated review candidate, not owner-approved implementation. See docs/35–38 and handoff machine registries.
- Proposed governance: separate design and operational gates; require specific approval/evidence, independent review and protected access, not status labels alone. Fixture/status schema guards are implemented mechanical checks; actual provenance and authorization remain pending.
- Outstanding owner decisions: intended uses/release rights, reviewers and protected stores, sample/production/compute budgets, final experiment preregistration. No automatic authorization.

### P8: Autonomous operations
- Proposed local-first, replaceable, capability-limited workers behind a transactional coordinator; append-only evidence, fenced leases, deterministic idempotent intent, effect reconciliation, fail-closed quota and scope gates.
- Owner submits narrow G0 kickoff separately; live grants require trusted owner and verified gate attestations, bounded scopes, expiry/revocation and atomic reservations. All real resource limits remain zero; proposed fixture caps are test-only.
- Routine decisions operate under a verified grant; batch exceptions and strategic gates for owner. No QA, rights, holdout or scientific-control relaxation. Scaling bands illustrative, not committed. Actual orchestration, independent reviewer capacity, providers, budgets and private stores unresolved. See 39–42.

## Revision history

| Revision | Changes |
|---|---|
| 0.1.0 | Initial charter, architecture, data design, experiments, roadmap and open decisions established; no implementation or production approved. |
| 0.2.0 | Added P1 competency ontology, dependency semantics, draft schema, representative graph fixture/walkthrough and cross-document revisions. Schema and ad hoc graph checks passed; semantic review and full curriculum expansion remain pending. |
| 0.3.0 | Added P2 common-core scope, 65-cell grade sequence, 13 threads, 13 integration scenarios, pilot selection and example unit ledgers; machine-readable blueprint, schema and seed placement checked. Registry expansion, pedagogical review and production design remain pending. |
| 0.4.0 | Added concrete 78-competency pilot registry, 50 units, traceability, material slot ledger, assessment-family descriptions, schemas, budget estimates and runnable planning linter. All checks and seven negative fixtures pass. Owner/semantic review and P3–P6 production/assessment plans remain pending. |
| 0.5.0 | Added candidate catalog, per-item source registry schema, eligibility/action policy, all-row acquisition matching and authenticity decisions, feasibility/sample protocol, and offline linter with seven negative fixtures. No source items approved or acquired. |
| 0.6.0 | Added production architecture, deterministic 1,243-slot plan, generation/world/document/QA contracts, quality gates and difficulty calibration, isolated formal fixture, linter and 14 negative tests. No production material or human review completed. |
| 0.7.0 | Added assessment design, all-competency public reservations, private item/key/manifest/event schemas, split and protected contamination protocol, scoring and measurement plan, isolated fixture and 21 negative tests. No actual assessment data or model results. |
| 0.8.0 | Added candidate training config, six exact fixed schedules, earlier-update readiness, run/inventory/prereg schemas, paired analysis and resource gates, synthetic scheduling simulator and 19 negative tests. No real corpus, model training, actual benchmark, or measured throughput. |

| 0.9.0 | Consolidated authority map, critical audit, 16-issue registry, 14 work packages, operational gate/decision register and scope/status schema hardening. Added aggregate offline audit. No production approval. |

| 0.10.0 | P8 operational architecture, approval/quota/quality scaling design, 24-operation catalog, two schemas, invented fixture and adversarial contract tests, owner-submitted Codex kickoff. No actual dispatcher, authenticated live grant or production authorized. |

Future revisions should record resolved issues, alternatives considered, evidence, modified requirements, migration implications, and status. Do not silently convert PROPOSED into ALIGNED or approved.

### G0 engineering record against 0.10.0

The submitted owner instruction covers I00 and conditional fixture-only I03/I04.
The [engineering record](../engineering/G0.md) documents reversible local choices,
checks and deferred issues. No change to scientific decisions, operational gate
records or approval status. I01 review and the G1 proposal remain pending.
