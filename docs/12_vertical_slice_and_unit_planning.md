# 12 — Vertical-slice pilot and instructional unit planning

**Status:** Prior P2 planning rationale, revision 0.3.0. The concrete pilot registry and unit plan in docs/13–15 and `curriculum/pilot/` (revision 0.4.0) supersede the illustrative counts and open seed mapping of this document. This is not authorization to collect material, generate a corpus or train.

## 1. Two levels of completion

The complete common-core scope is defined at the planning-cell level in docs/09–10 and the longitudinal threads in docs/11. It is intentionally broader than the initial corpus pilot.

- **Broad blueprint:** 13 grades x 5 domains. Preserves a clear account of desired subject matter and observable outcomes.
- **Vertical slice:** select a connected, bounded subset of competencies that introduces and practices material across K–12, has multiple independent strands and downstream convergence, includes authentic reading and controlled counterparts, and exercises acquisition/QA/assessment tooling.

The scope cells are not a production competency registry. The 32-competency P1 water/resource fixture is a useful seed but not ready to be treated as a sufficient teaching inventory. Review and extend it before material production. In particular, do not claim that a corpus of 0.1–0.5M tokens constitutes comprehensive schooling or yields reliable ML effects. It is primarily a tooling, design and calibration pilot.

## 2. Pilot selection

Proposed primary longitudinal threads:
- Text and meaning / evidence communication (T01, portions of T09).
- Number, proportionality and representation (T03–T05).
- Water/material and environmental systems (T06, T08).
- Community resources and exchange (T11).
- Logic/computation and constrained decision-making (T12–T13).

Proposed integration families: I01 water/resource systems and I05 algorithmic/simulated systems (with a transport/inventory secondary narrative). I03 transport/energy can provide varied real-world practice. Enrichment reading introduces more general science, geography, narrative and culture where practical; it is labeled as such rather than claiming full instruction.

Choose one controlled world with at least two partly independent problem families, e.g. a fictional settlement's reservoirs and a transportation/inventory network. The names, quantities and causal/update rules are original, not replicas of an existing work. True world facts and allowable introductions are recorded in a separate world manifest. Real-world instruction and controlled-world instruction should test overlapping transferable capabilities without conflating their laws or geography.

Proposed scale remains 100k–500k training tokens after frozen tokenization, with separate assessments. Registry target is an initial *planning envelope* of roughly 60–100 well-defined competencies plus the concepts and unit definitions needed to support them; count is not an acceptance threshold. Retain only meaningful capability distinctions. Feasibility, coverage and quality remain more important than a target number, and full corpus scale will be determined after pilot costs and measurements.

## 3. Bounded pilot sequence

| Level | Primary teaching coverage | Independent secondary practice | Integrated use |
|---|---|---|---|
| K | Textual quantities, properties, grouping | Stories of roles and places | Count/classify supplies from a sentence |
| 1 | Add/remove, state/material descriptions | Apply simple rules to a list | Shared storage or materials story |
| 2 | Event order, resource needs, state changes | Route descriptions, labeled records | Sequence deliveries or changes |
| 3 | Equal groups, multiplication/division and compatible measurements | Paragraphs, procedural traces | Read/compare simple inventory records |
| 4 | Fractions/equivalence, water cycle | Named values, conversions and process writing | Water-cycle journal and represented portions |
| 5 | Ratio/rate foundations, scarcity and decimals | Bounded repeated system updates | Compare finite supply and demand |
| 6 | Variables, signed/quantitative rules, controls | Structured programs/traces, evidence | Describe/test a supplied simple rule |
| 7 | Rates, proportional reasoning, constraints | Loops/collections and test cases | Select feasible transport/resource alternatives |
| 8 | Stock/flow concepts, linked reservoirs, models | State transition and algorithm comparison | Simulated network prediction |
| 9 | Stock balance and evidence evaluation | Modular procedures and an independent contextual reading thread | Compare observations/model outputs |
| 10 | Bounded uncertainty, trade-offs | Tests/edge cases and independent factual evidence | Compare allocations in uncertain conditions |
| 11 | Robust option selection and justified recommendation | Verification and comparative program costs | Test a new inventory/transport policy |
| 12 | Integrated water allocation and separate inventory/transport composition | New scenarios and independently authored reports | Bounded capstone candidates with separate component/joint measures |

The illustrative sequence uses new as well as review concepts per grade. It need not introduce a new competency in every grade-domain cell. Within the pilot, all grades must have purposeful material and all domains meaningful development and reuse. Missing broad-scope cells must be explicitly deferred, not silently treated as covered.

## 4. Reconcile the P1 graph against this blueprint

The registry fixture in `curriculum/fixtures/water_resource_thread.graph.json` includes introductory representations, state changes, ratios, constraints, stock balance and robust choice, and a Grade 12 task. It exposes design issues to resolve during competency inventory work:

| Area | Fixture limitation | Needed decision/addition |
|---|---|---|
| Number operations | Counting, addition, subtraction present; multiplication/division not represented | Introduce meaningful operations/equal groups before ratio and rate practice, with scopes aligned to later numeric range |
| Fractions | Part-whole and equivalence at grade 4 | Grade 3 introduces unit fractions; distinguish initial equal partitions/unit fractions from broader grade 4 representation or revise existing placement without changing stable identity |
| Measurement | Compatible volumes only | Add unit meaning and conversion where needed; do not require conversion if task gives same units |
| Ratios/rates | Ratio expression and alternative comparison routes | Review conceptual support links, division/normalization and proportional methods; expose accepted strategies independently |
| Algebra/flows | Additive variables and stock balance | Add signed/inflow-outflow treatment and explicit stock update model; resolve whether earlier simple subtract scopes generalize to later quantities |
| Evidence and text | Basic factual description, evaluation and recommendation | Add source extraction, data table reading, quantitative claim and report criteria as needed |
| Computational thread | Sparse categories/order/feasibility only | Add bounded procedures, state updates, loops/collections, tests, constraint check and modular design where later tasks depend on them |
| Social/physical world | Resource needs and water properties represented | Add place/network descriptions and multiple community/economic contexts; knowledge entities and facts live in controlled truth/source layer |
| Final integration | One water-allocation composition | Add independent inventory/transport capstone family and cross-domain tasks not exact paraphrases of training examples |

A mechanical candidate placement of all 32 P1 fixture competencies is recorded in `curriculum/blueprint/pilot_seed_mapping.json`. Based on existing grade and primary domain, 29 of 65 cells have at least one seed candidate; 36 are unmapped. This is not a coverage score or an approved competency-to-outcome mapping. Some unmapped cells may be represented by review or intentionally deferred in the pilot. Inspect each candidate's specific scope before approval.

No new structural prerequisites are asserted by this reconciliation table; complete task contracts and direct requirement alternatives must first be specified. For example, fraction instruction can support ratio understanding without being logically necessary. A competency restricted to subtraction within 20 is not proof of mastery of larger signed quantities.

## 5. Instructional unit requirements

An instructional unit is a design/coverage contract, not necessarily a single document or indivisible training block. It may introduce several related competencies, practice another, and revisit earlier material. The later delivery schedule controls order over actual occurrences.

An approved unit plan should include:
- Stable ID, curriculum/registry versions, grade, primary and participating domains.
- Introduced and reinforced competency IDs and concept IDs; reference exact performance contracts.
- Expected prior exposure and co-introduction; direct structural requirement links live in the graph rather than duplicate manual entries.
- Factual knowledge coverage; real vs controlled-world context; source/generator needs and constraints.
- Instructional roles/format coverage (explanations, examples, authentic reading, worked exercises, unsolved practice contexts where appropriate, review, integration).
- Diversity criteria (representations, contexts, parameters, source families, valid methods).
- Independent assessment-family plans (IDs when catalogued; no actual final test prompts in unit authoring material).
- Budget and coverage targets, with proposed vs approved status.
- Material IDs, QA and provenance status later attached through coverage ledger.

A unit may contain a short lesson followed by examples at varying complexity, but the model is trained on approved documents, not necessarily on a single clearly labeled lesson format. A dataset that is mostly scripted questions will not meet the authentic language requirement.

## 6. Illustrative unit ledger — Grade 4 fractions

The counts below are design examples for a bounded unit, not the final corpus allocation or minimum effectiveness requirement. Units that reuse competencies across grade boundaries should not regenerate identical material unnecessarily.

| Requirement | Role | Provisional pilot instances | Validation |
|---|---|---:|---|
| Explain equal partitions and numerator/denominator in distinct contexts | Direct instruction | 3 | Concepts accurate; positive denominators and equal partitions defined |
| Explain equivalence by two valid representations/routes | Direct instruction | 2 | Mathematical soundness; no arbitrary method restriction |
| Varied worked equivalence and nonequivalence examples | Application | 12 | Programmatic exact answer and justification check |
| Short stories involving accurately represented portions | Contextual reading | 4 | Natural language, context diversity, correct quantities |
| Earlier multiplication/division or counting in appropriate examples | Reinforcement | 8 | Verified exposures and arithmetic; no hidden new operation |
| Later measurement/resource examples using taught fractions | Planned review | 6 | Curriculum IDs and fixed occurrence inventory across schedules |
| Independent new-pair and context assessment family | Assessment only | To be set at P5 | Held-out family/parameters, balanced labels, rubric and leakage check |

Prioritize educational substance not raw item counts. Define examples that genuinely vary representations rather than changing names alone. Revisions/variants are linked by family. For order-only experiments the complete approved occurrence inventory (including planned repetitions) is frozen and reused across conditions; separate authored later review documents can also occur in any schedule.

Equivalent fractions P1 fixture IDs: `competency.math.fraction_part_whole` and `competency.math.fraction_equivalence`. Additional prerequisites must be reviewed in the expanded inventory, including correct competency scope for multiplication/division.

## 7. Illustrative unit ledger — Grade 8 network model

| Requirement | Role | Provisional pilot instances | Validation |
|---|---|---:|---|
| Explain simple state, source/destination and transfer | Direct instruction | 3 | No unprovided sources/sinks; concepts and units consistent |
| Trace lossless transfers in real and fictional settings | Worked/application | 10 | Programmatic conservation oracle |
| Compare routes or feasible options using stated rate/constraint | Application | 10 | Independently verified feasibility/objective |
| Explain model assumptions and observations in composed text | Explanatory/dialogue | 4 | No invented evidence; diverse contexts |
| Revisit compatible measurement, earlier arithmetic, rates or constraints | Reinforcement | 8 | Actual constituent scope audited |
| Independent novel topology/parameter family | Assessment only | To be set at P5 | Held-out combinations, oracle, family isolation |

The water and transport variants must avoid making all examples one single scenario template. This unit can develop separate constituent capabilities and later compose them. Do not declare competency acquisition simply because a model predicts a repeated template.

## 8. Coverage ledger statuses

For every scope cell and targeted outcome, record one of:
- planned (not yet implemented);
- mapped (competency/unit contract exists);
- materialized (approved content exists);
- assessed (assessment family exists, not necessarily mastered);
- partial (specific gaps remain);
- deferred (explicit exclusion from this snapshot with rationale);
- rejected (reason recorded).

These are design/production states. Empirical mastery, retention and transfer are independent measured states. A scope cell can map to multiple competency IDs and a competency can cover several scope cells; report both relationships, not a forced one-to-one mapping.

A pilot may deliberately omit many common-core topics. Its data card MUST describe the selected scope, omitted scope, planned and actual coverage, and whether gaps prevent a planned dependency sequence.

## 9. Acceptance for the next P2 subgate

Before P2 can be frozen for production:
- Review all 65 scope cells for educational coherence and omissions; settle common-core vs extension policy.
- Author a complete bounded pilot competency registry (P1 schema), required concept entries, direct/alternative routes with rationale and review relationships. Reconcile graph/schema drafts against actual inventory needs.
- Map pilot competencies to explicit scope cells, threads and unit plans; mark unselected areas deferred rather than falsely covered.
- Validate cross-grade and same-grade sequence feasibility, and include several independent paths and convergence tasks.
- Create real unit ledgers (like examples above, but complete for selected pilot) and independent assessment plans.
- Estimate material requirements, format diversity and verification burden before locking token budgets or scaling.
- Obtain owner review; source eligibility and acquisition procedure remain P3 work.

This revision advances educational scope and bounded slice design. It does not complete the full competency registry, unit mapping, source catalog, actual world truth store, assessment bank or production corpus.
