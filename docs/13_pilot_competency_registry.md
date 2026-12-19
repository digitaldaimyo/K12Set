# 13 — Bounded pilot competency registry

**Status:** P2 proposed concrete registry, revision 0.4.0. The pilot design is machine-readable and linted, but not yet an approved full curriculum or a validated educational intervention.

## 1. Authoritative pilot records

- `curriculum/pilot/competency_registry.json`: 78 bounded competencies, 51 concepts, 12 families, 5 domains, structural/alternative requirement groups, pedagogical support, and co-introduction annotations.
- `schemas/pilot_competency_registry.schema.json`: shape validation; retains the P1 record conventions while identifying this version as a proposed bounded pilot instead of the original fixture.
- `curriculum/pilot/competency_traceability.json`: unit owner, scope-anchor reference, thread memberships, capstone family where applicable, and assessment-plan ID for each competency.
- `curriculum/pilot/scope_coverage.json`: status for all 65 broad-scope cells. Selection is partial by definition and does not claim mastery.
- `curriculum/fixtures/water_resource_thread.graph.json`: unchanged v0.2 illustrative seed, retained for migration reference, not the current pilot registry.

All 32 seed competency IDs are retained. Forty-six new competencies fill numerical foundations, literacy/evidence, rule/state tracing, resource networks, procedure verification and the second capstone. Twelve retained tasks receive revision 2 for bounded arithmetic/representation clarifications; their intended abilities are preserved. Dependency records are revised against their task contracts. Major future changes that alter competency identity require a new ID and explicit migration mapping.

## 2. What is now concrete?

Every competency has a bounded performance contract with task conditions, observable outcome, evidence criteria, exclusions and independent assessment-family plan description. There is a named primary family and one grade of planned introduction, plus cross-domain tags when warranted. The selected domain/grade scope cell and thread anchors are explicit.

A competency does not claim broad mastery from one example. The P2 scope outcomes often exceed the pilot's bounded contract. The traceability ledger identifies a related versioned outcome (68 records) or topic-level anchor (10 records), not full outcome completion. Templates, example documents, world facts, benchmark questions and scored assessments are not populated.

## 3. Numerical and representation boundaries

Most pilot arithmetic is deliberately small and exact: early counting and joining/removal, whole-number arithmetic through 999 where specified, exact division, bounded decimal/signed operations, explicitly compatible units and stated conversion factors, exact fraction or ratio comparison, and later additive stock/flow models with supplied bounds. Individual competency contracts are normative for their own ranges. Do not use a generic global 999 rule to override a more specific condition.

Some warm-up foundations are pedagogical supports rather than structural gates: e.g. small-count operations and base-ten place value may support multi-digit computation; whole-number arithmetic may support signed and decimal extensions; equivalent-fraction work may support ratio comparison. We do not define prior isolated mastery as logically required. Structural groups should represent meaningful constituent usage within the stated task, and alternate solution routes remain available. The static graph must not be interpreted as a complete theory of how a neural network learns.

For graph-aware delivery, the protocol will later specify prior *instructional exposure* and route selection. The conservative witness in the unit plan orders all structural-route sources first, but does not assert that a later experimental scheduler is required to teach every alternative before the target. An adaptive mastery gate is a different condition.

## 4. Two capstone families

- `competency.reasoning.water_allocation_project` (I01): interpret cycle-linked reservoirs and transfers, compute bounded stock/flow and robust feasible options, identify a concrete resource trade-off, and justify a recommendation with given evidence.
- `competency.reasoning.inventory_transport_project` (I05): choose a feasible low-cost transport plan under explicit network constraints, specify and verify a bounded stock-update procedure, and justify the resource decision.

They have distinct introduction units, worked/controlled and integration slots, and reserved assessment-family plans. They share reusable mathematics, evidence, resource and constraint capabilities while retaining independent disciplinary/computational branches. Training content and final test families may not simply replay one capstone's answer with names or numbers changed.

The second capstone's verification is bounded to supplied finite cases or explicit traces: do not claim general program correctness from passing tests. The controlled-world reveal manifest must define what facts are given or taught, what is derivable, and what is held out.

## 5. Grade progression and traceability

The following is a generated overview of the selected registry, not all scope outcomes. For exact contracts and prerequisites consult the JSON registry. A unit grouping is a content-planning container, not an obligation to train its documents as a contiguous block.

### Grade K

- **Language and communication** — Identify a described property.
- **Mathematics and quantitative reasoning** — Count textual objects; Compare small counts.
- **Logic, problem-solving and synthesis** — Group by a named property.
- **Social sciences and human systems** — Recognize familiar community roles.

### Grade 1

- **Language and communication** — Identify actor and action.
- **Mathematics and quantitative reasoning** — Add small counts; Subtract small counts.
- **Logic, problem-solving and synthesis** — Apply a stated conditional rule.
- **Natural sciences** — Classify material states.
- **Social sciences and human systems** — Interpret a shared community rule.

### Grade 2

- **Language and communication** — Order explicitly linked events; Read a labeled text table.
- **Mathematics and quantitative reasoning** — Add whole-number quantities; Identify quantity in equal groups; Interpret base-ten place value; Subtract whole-number quantities.
- **Logic, problem-solving and synthesis** — Trace ordered steps.
- **Natural sciences** — Describe water state transitions.
- **Social sciences and human systems** — Identify resource use; Interpret a textual route.

### Grade 3

- **Language and communication** — Write a supported description.
- **Mathematics and quantitative reasoning** — Combine compatible volume measurements; Multiply whole quantities; Recognize one equal part; Divide whole quantities exactly.
- **Logic, problem-solving and synthesis** — Trace bounded repeated instructions.
- **Natural sciences** — Compare recorded observations.

### Grade 4

- **Language and communication** — Explain a process in sequence; Summarize a short informative passage.
- **Mathematics and quantitative reasoning** — Convert compatible units; Represent equal parts as fractions; Compare nonnegative fractional values; Recognize and justify equivalent fractions.
- **Logic, problem-solving and synthesis** — Trace named value updates.
- **Natural sciences** — Explain a water-cycle sequence.
- **Social sciences and human systems** — Interpret a resource record.

### Grade 5

- **Language and communication** — Cross-check prose against a data table.
- **Mathematics and quantitative reasoning** — Add and subtract decimals; Express a ratio of quantities.
- **Logic, problem-solving and synthesis** — Trace repeated inventory updates.
- **Social sciences and human systems** — Compare goods exchanged; Recognize scarcity from described needs.

### Grade 6

- **Language and communication** — Distinguish claim and evidence.
- **Mathematics and quantitative reasoning** — Apply signed quantitative changes; Represent quantity relations using variables.
- **Logic, problem-solving and synthesis** — Trace conditional state updates.
- **Natural sciences** — Identify controlled experimental comparisons; Interpret measured data and units.

### Grade 7

- **Mathematics and quantitative reasoning** — Compare multiplicative ratios; Solve a one-variable linear relation; Compare options using unit rates.
- **Logic, problem-solving and synthesis** — Check an option against resource constraints; Check a procedure against a test case; Trace a loop over a list.
- **Social sciences and human systems** — Compare stated transport cost rates.

### Grade 8

- **Language and communication** — Compare claims across sources.
- **Logic, problem-solving and synthesis** — Compare bounded procedures; Select a feasible efficient option; Trace transfers through a stated network.
- **Natural sciences** — Interpret linked water reservoirs.
- **Social sciences and human systems** — Interpret a community resource network.

### Grade 9

- **Language and communication** — Evaluate evidence for a claim.
- **Mathematics and quantitative reasoning** — Compute a stock balance.
- **Logic, problem-solving and synthesis** — Trace subprocedure calls; Specify a bounded inventory procedure.
- **Natural sciences** — Compare model predictions with observations.

### Grade 10

- **Language and communication** — Qualify a quantitative claim.
- **Mathematics and quantitative reasoning** — Bound stock under uncertain inflows.
- **Logic, problem-solving and synthesis** — Design boundary and invalid-input tests.
- **Social sciences and human systems** — Explain a resource allocation trade-off; Compare stated community allocation policies.

### Grade 11

- **Language and communication** — Write an evidence-grounded recommendation.
- **Logic, problem-solving and synthesis** — Select feasible transport plan with stated costs; Choose an option robust to bounded uncertainty; Verify inventory procedure on bounded evidence.

### Grade 12

- **Logic, problem-solving and synthesis** — Design and justify a bounded inventory transport solution.
- **Logic, problem-solving and synthesis** — Develop a justified water allocation plan.

## 6. Coverage boundary

The initial common-core scope spans 65 grade-domain cells. This pilot selects primary contracts in 49 cells, has cross-domain applications only in another 6, and explicitly defers 10. Even the selected primary cells are only partially represented. Every grade and all five domains are represented over the progression; later domain participation may occur through review and interdisciplinary application instead of new domain-specific introductions.

Broader literature, culture, science, history, geometry, probability and other topics have much larger intended coverage in the blueprint than in the pilot. Contextual authentic reading can supply linguistic and world-knowledge breadth without pretending those omitted skills are directly taught. P3 acquisition planning should preserve this distinction.

## 7. Validation and review

The schema, references, grading, preservation of seed IDs/revisions, alternative-route group shape, structural union DAG, support separation and exposure witness have been checked by `scripts/validate_pilot_plan.py`. There are 106 unique structural source-target links (union over all alternatives) and 32 support links. Structural link count is not the number of mandatory simultaneous requirements.

Review all task contracts and edge rationales before freezing the registry. A passing schema cannot establish scientific correctness, pedagogical sufficiency, valid actual source material or measured learning. In particular, audit later arithmetic ranges and world assumptions, accepted comparison strategies, and ambiguity or shortcuts in proposed assessment designs.
