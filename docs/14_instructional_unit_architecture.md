# 14 — Instructional unit architecture and material contracts

**Status:** P2 proposed concrete plan, revision 0.4.0. This is the requirements layer for acquisition and generation. It contains no training documents, final test items, source approvals or realized token counts.

## 1. Separation of records

```text
scope cell / longitudinal thread
    -> competency contracts and requirement graph
           -> instructional unit (one primary introduction owner per competency)
                 -> ordered introduction-step plan
                 -> material requirement rows (roles, target counts, briefs, validation)
                       -> later: material slots / candidate documents / approved documents
                             -> frozen serialized/tokenized occurrence inventory
                                   -> matched alternative training schedules
           -> separate assessment-family plans
```

The unit is a coverage and acquisition contract. It is not an indivisible training batch or a schedule. A single competency may be reinforced by many later units; it has exactly one primary introduction owner in this pilot so that the coverage ledger can define direct-instruction obligations unambiguously.

Each unit contains one or more competency-specific introduction steps. Each step identifies its own required direct-instruction row. For fixture-level feasibility we use a conservative grade-stable topological order over all structural routes. A same-grade source may precede its target in the same or another unit. Units can interleave their steps. Do not interpret an array of unit IDs as final order or require the entire unit to be consumed before the next eligible competency.

The witness orders direct-teaching obligations as if they can be independently materialized. P4 must ensure mixed-objective documents do not make that order infeasible, and P6 must verify the realized occurrence order and fixed token budget. A planned row, a concept mention and a mastered capability are distinct states.

## 2. Concrete unit plan

`curriculum/pilot/instructional_unit_plan.json` contains 50 units with 78 primary introduction steps and 78 distinct assessment-family plans (descriptions only). The plan is validated against `schemas/instructional_unit_plan.schema.json`.

A unit record includes stable ID/revision, grade/domain(s), primary scope cell, introduced IDs, earlier competencies selected for deliberate review, concept IDs, textual context targets and knowledge scope, introduction steps, assessment-plan IDs, material requirement rows, and derived document/token estimate. Full competency task definitions and prerequisite groups remain in the registry (no divergent duplicated graph).

Every non-capstone competency has at least one later explicit review obligation; the two Grade 12 capstones have no later grade in the pilot. Practice within grade and later indirect use are additional potential exposures but must be verified in actual documents. Revisit timing in the native curriculum is not the delivered timing under shuffled or reverse conditions.

## 3. Material requirement row

A row reserves a quantity of independently countable document slots. Each slot is a procurement or authoring target, not yet a file, exercise item, flat text fragment, training occurrence or approved source. A worked document may contain multiple problems; count the document once. Prefer one primary row per document for token accountability; secondary instructional/use tags are allowed when verified.

Fields:
- stable row ID namespaced by unit;
- role and target competency IDs or explicit earlier reinforcement IDs;
- number of document slots;
- estimated per-slot token envelope (minimum/planning target/maximum);
- candidate acquisition pathway(s), not approved sources;
- role-specific material brief grounded in the exact competency performance contract;
- requested context/representation variation;
- validation profile;
- minimum slot counts demonstrating each valid alternative route, when required;
- planned/materialization status.

Targeted rows assign one primary competency so coverage can be audited. Contextual reading rows deliberately have no primary competency: relevance to the unit is planned, actual direct/indirect exposure is classified after review. Reinforcement rows specify one earlier competency. A particular text may support multiple rows pedagogically, but cannot be credited as multiple document slots or counted twice in the token budget unless a revised allocation explicitly defines the sharing.

## 4. Instructional roles

| Role | Acquisition/authoring contract | Expected evidence |
|---|---|---|
| Direct instruction | 2 documents per introductory competency through grade 8; 3 at grades 9–12; use distinct explanations/contexts | Introduces the bounded target and needed concepts, with correct explanatory material |
| Worked application | Generally 4–6 documents per competency by task type; varied examples and instructional answers | Correct target behavior, verifiable outputs or rubric criteria, documented solution-route variation |
| Controlled application | 2 fictional/simulated documents per competency | Truth/reveal-consistent contexts and checked examples; no unreleased world fact required |
| Contextual reading | 4 authentic documents per unit, at least two substantively distinct source families where possible | Eligible and natural reading; classify actual conceptual exposure after inspection |
| Reinforcement | 2 documents per selected earlier competency per unit | Later native-grade applications of earlier capability using fresh context |
| Integration | 3 documents per compositional competency; 6 for each separate capstone | Correct constituent use and joint outcome; verifiable bounded composition |

Counts are provisional workload targets, not evidence-based mastery thresholds. They may change after source feasibility, material quality and pilot measurements are understood; revised plans need explicit review. Exercise-bearing documents include worked or explanatory instructional completions and varied surrounding prose. A dataset that simply presents answer keys or repetitive templates is insufficient.

Authentic reading currently reserves 200 document slots. Direct and worked rows may also use eligible educational texts, but their actual sourcing outcome is unknown. Do not silently substitute generated text for authentic reading if eligible content is scarce. Flag gaps and agree on revised source/slot policy before production.

The controlled-application target for every competency is a design choice to test comparable original situations. Some factual declarative or expressive tasks require extra care to avoid teaching invented false real-world claims. Clearly label fictional settings, give the needed rules/facts at allowed stages, and never infer knowledge of explicitly withheld world entities. The controlled truth/reveal store and its source/generator contracts are still to be designed in P4; controlled rows cannot materialize before that.

## 5. Route diversity

For a worked requirement whose target has an alternative group, the plan reserves at least two document slots demonstrating each named valid route for that group, with a defensible case or explanation of the method. The requested variety refers to route strategy, not merely words or variable names. A single worked example cannot satisfy all route counts by listing method names without demonstrating them. Count a primary demonstrated route per group per worked document; if using multiple groups at once, tag each actually demonstrated path.

These rows guarantee design capacity for alternative instructional methods; they do not force the later graph-aware scheduler to present all methods before first target exposure. A narrower schedule can use one valid predeclared route if consistent with its experimental policy and matched fixed inventory.

## 6. Validation profiles

- **formal_oracle:** exact calculations, outputs or traces checked against an independently specified formal evaluator. Include method reasoning when required.
- **reference_check:** approved evidence, text records, terminology, facts, association of labels and stated units; review ambiguous cases.
- **bounded_rubric:** score required textual performance with independent rubric and factual check, not stylistic similarity alone.
- **hybrid_composition:** independently verify numerical/procedural constraints and component correctness; assess justification and joint satisfaction.
- **authentic_reading_review:** rights/provenance, extraction, language naturalness, actual concept exposure and stage suitability.

Draft schema and planning linter cannot implement these substantive checks. P3 approves source eligibility; P4 specifies factual and programmatic validation, review strategy, document-family grouping and production acceptance. Reserve assessment items and solutions in a separate namespace/channel; assessment-plan metadata (capability contract and family-design description) need not be hidden from the corpus author, but actual held-out sets must be inaccessible.

## 7. Example: Grade 7 ratio and rate unit

`unit.pilot.g07.math` groups ratio comparison, solving a one-variable linear relation, and comparing unit rates. Its step order puts ratio comparison before unit-rate comparison (linear equation work is a separate step). Earlier review includes signs, variable expressions, ratio representation, fraction ordering/equivalence and decimals.

| Material role | Planning slots |
|---|---:|
| Direct instruction (3 × 2) | 6 |
| Worked application (3 × 6) | 18 |
| Controlled application (3 × 2) | 6 |
| Authentic contextual reading | 4 |
| Reinforcement (6 prior competencies × 2) | 12 |
| Total | 46 |

Estimated target: 9,250 tokens (range 5,500–14,640). Ratio-comparison worked examples reserve at least two documents each for the fraction-order and valid cross-product routes. The assessment plans measure novel positive comparisons and exact unit-rate cases without confining the learner to one acceptable strategy.

The document briefs include input ranges, evidence and exclusions from the actual registry. Acquisition should not create worksheets that require hidden or advanced outside information, nor should it treat a computed numeric answer without required justification as full proficiency.

## 8. Document-to-unit fulfillment contract (future P3/P4)

When material production begins, create real slot IDs derived from requirement ID and stable slot ordinal. Maintain candidate/rejected/approved states; fill approved slot with canonical document ID, source/generator provenance and actual tokenized length when frozen tokenizer exists. Record actual introduces/reinforces/mentions and validated routes separately from the planned row. Mixed-objective documents require explicit alignment and a feasibility check rather than assuming all target competencies were previously taught.

Coverage accounting should report planned versus approved distinct documents, actual document length, role and source pool, diversity, gaps, and both primary and secondary competency exposures. Multiple training occurrences of an approved document are tracked independently from its authored document ID. Repeated review can rest on unique contextual material and/or planned recurrence; do not add repetitions only in the spiral condition.

P4 should define stable schemas and statuses for material slots, candidates and approved documents, and P6 should freeze the complete occurrence multiset, route policy and exposure criterion. The current plan does not commit to how many times an approved document will occur in training.

## 9. Release gate

Before authoring/acquiring at scale:
- review the bounded competency contracts, direct and support relationships, unit coverage, route diversity and omissions;
- verify source feasibility and rights for authentic rows (P3);
- approve generation/reference/truth-store specifications, material quality, validation sampling and split policy (P4/P5);
- re-estimate material and generator costs, budget, diversity and exact tokenizer counts;
- obtain authorization for production.

No grade is passed by the model, no document is approved and no evaluation score is claimed by this unit plan.
