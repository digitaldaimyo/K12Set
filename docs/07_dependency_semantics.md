# 07 — Dependency semantics and schedule interpretation

**Status:** Proposed P1 specification, revision 0.2.0. Refines the preliminary edge taxonomy in 01_curriculum_architecture.md.

## 1. Four kinds of relationship must not be confused

The project investigates whether learning prerequisite A facilitates subsequent learning of B. We cannot assume that relationship is already a law of model learning.

| Relationship | Definition | Encoding | Enforced for scheduling? |
|---|---|---|---|
| Structural requirement | B's stated task contract uses one or more capabilities, possibly via alternate valid solution routes | Target requirement groups and route sets | Only via an explicit selected-route scheduling policy |
| Pedagogical support | Prior exposure to A is hypothesized to facilitate learning B, but B need not require A in its task contract | Directed supporting relationship with rationale | Optional preference, not eligibility gate |
| Co-introduction | Competencies or concepts can be taught together with no meaningful independent prior-exposure order | Unit/group membership (design hint) | No direction implied; policy may make group an instructional package |
| Reinforcement/application | A later unit/document intentionally revisits an earlier capability | Unit and document exposure metadata | Recurrence belongs to scheduling, not structural graph |

Cross-strand integration is a property of a target that structurally combines capabilities across domains, not a fifth edge with ambiguous semantics. Classification, concept links, scenario similarity, and knowledge associations are separate from prerequisite relations.

Key distinction: **a structural requirement describes resources used by an assessed task, not proof that a model must first master isolated exercises in that resource.** For example, calculating an allocation under a budget may require comparing quantities, but that competence can potentially be acquired jointly, implicitly, or during the target lesson. Our schedule hypothesis must remain empirically testable.

Avoid making prior test success or actual computational pathway a requirement by definition. We cannot know the trained model's internal solution algorithm just by inspecting a correct answer.

## 2. Directionality and directness

Represent structural precedence in the direction source -> target. For B's contract, a source node represents an independently meaningful capability used by the target. The target record owns the requirement group, avoiding dual sources of truth (no separately maintained reverse adjacency).

Record direct edges at the intended granularity. If A is needed for B and B is needed for C, do not add A -> C solely because the graph implies reachability. Add it only if C independently uses A outside its reliance on B. Transitive reachability is useful for coverage or schedule diagnostics; it is NOT equivalent to the claim that a model's answer explicitly uses every ancestor.

A graph of dependencies is versioned. Editing a requirement after seeing test outcomes is exploratory revision; confirm new claims on fresh runs or holdouts.

## 3. Conjunctive and alternative requirements

Plain pairwise edges imply an AND relationship when they are interpreted as a set of mandatory predecessors. This would incorrectly deny valid alternative approaches.

Represent each target by an AND of requirement groups. Each group contains one or more alternative routes (OR), and each route is a nonempty set of source competency IDs (AND). A target with no requirement record is a structural root at the current granularity, not necessarily a learner's absolute first skill.

Let X be a set of competencies satisfying a declared condition (e.g. adequate prior instructional exposure, NOT implied mastery). For target b, a requirement group g is satisfied when at least one route r is contained in X. A target requirement record is satisfied when all groups are satisfied.

In mathematical notation, groups are ANDed, routes within each group are ORed, and source IDs within each route are ANDed:

```text
eligible(b, X) = AND over groups g of [OR over routes r in g of [AND over a in r of (a in X)]]
```

Example: a comparative allocation task uses one quantitative comparison approach and a constraint-checking capability. It may be solved by a ratio method OR by a compatible proportional unit-rate method; it also requires explicitly checking a stated resource constraint.

```text
(ratio_route OR unit_rate_route) AND constraints
```

Use alternatives only where the target contract genuinely accepts both. If a task specifically asks to solve by a designated method, that method may be a direct requirement and its alternatives would define a different target. Do not confuse concepts that are merely two names for the same capability with alternative nodes.

Example machine-readable shape (all IDs must resolve to competency records):

```json
{
  "target_id": "competency.reasoning.compare_options",
  "groups": [
    {
      "id": "quantitative_comparison",
      "rationale": "Either valid comparison strategy is accepted.",
      "routes": [
        {"id": "ratios", "all_of": ["competency.math.compare_ratios"]},
        {"id": "rates", "all_of": ["competency.math.compare_unit_rates"]}
      ]
    },
    {
      "id": "constraint",
      "rationale": "Every valid response checks the given constraint.",
      "routes": [
        {"id": "check", "all_of": ["competency.reasoning.check_feasibility"]}
      ]
    }
  ]
}
```

A group can express truly joint requirement: a single route with several source IDs. Multiple required groups are useful when they describe distinct functions and make diagnostic comparisons interpretable. Avoid redundant or subsumed alternatives unless a clear contract reason is recorded.

## 4. Structural graph and acyclicity

For the pilot, require the union graph of all declared structural routes to be acyclic. This conservative rule is stronger than necessary for existentially valid OR paths, but simplifies validation, lineage and route selection. Authoring a cycle usually indicates a confused unit of competence, mutual co-development, or alternatives at inconsistent granularity. Represent genuine co-introduction without forced direction. A later design may relax the union constraint explicitly, not implicitly.

An earlier introduction grade is expected for structural requirements; same-grade is permitted if within-grade ordering is explicit or route selection resolves it. The pilot forbids a structurally required source introduced later than its target, including alternative candidates, to keep the schedule interpretable. This is a curriculum design constraint, not a learning impossibility. Require no self-edge, resolved source/target IDs, unique group/route IDs within scope, nonempty routes/groups, and no duplicated requirement record for a target.

Support edges are separate, may form cycles (if a pair mutually supports learning), and do not affect structural cycle checks. Prefer clear directional hypotheses and a rationale. Support spanning later-to-earlier grades may express remediation or a reversed learning experiment; flag it for author review if marked as desired prior instruction. A support record duplicating a structural link is allowed only when the separate causal hypothesis is documented; avoid redundant edges in the fixture.

Co-introduction membership is not a structural requirement or an implicit cycle. A group must not force a target to be exposed at the identical moment as its own selected predecessor. Within a lesson, sequential presentation can support prerequisite then target; do not assume document co-membership implies prior competency exposure.

## 5. What is a prerequisite-aware schedule?

Define graph semantics independently of the algorithm. A schedule may use structural routes as eligibility constraints and support edges to prioritize ready content. It must never add, drop or rewrite approved exposures in an order-only experiment.

For fixed-data schedules F and related conditions:
1. Preselect or explicitly define a deterministic route policy before training, not based on post-hoc outcomes. If alternative routes are used, log which route satisfies each group and why.
2. Define an exposure criterion for a competency prior to first substantive target instruction (e.g., a frozen minimum number/type of earlier direct exposures). This criterion is a future protocol choice, not a claim of mastery.
3. Hold the approved occurrence inventory, tokenizer/serialization and effective training budget fixed. Incidental mentions do not automatically fulfill a direct-instruction requirement.
4. Preserve within-document order; treat jointly introduced competencies as same-document exposures unless a verified within-document position policy is specified. Do not fabricate precedence from a document's unordered metadata list.
5. For fixed F, determine eligible occurrences only from the graph, target metadata, planned exposure history and pre-declared tie-breaks. Do not use evaluation probe results to select data.
6. Record direct precedence violations, unsupported targets, alternative selections, exposure separation/lag, target/source counts, share of exposures before/after prerequisite, support preference fulfillment, stranded inventory and grade/difficulty distributions.
7. If strict graph constraints cannot be satisfied with the approved documents (e.g. mixed introductions), fail schedule feasibility or report and revise policy before running. Never silently regenerate material for F alone.

A schedule's satisfied prerequisites indicate eligible instruction according to a design rule, not performance. An adaptive condition may use competency assessments or change exposure counts but becomes a separate research intervention, with matched budgets, fresh assessment isolation and appropriate controls.

## 6. Distinguishing educational chronology from functional dependency

Grade sorting imposes a broad chronology even for unrelated skills; structural edges identify where order may be consequential. Difficulty-only schedules require independent difficulty judgments without direct graph or graph-derived depth access. Grade and graph depth may correlate with difficulty; diagnose and control that correlation.

Graph-aware schedules need not be strictly grade-blocked if they can advance whenever available eligible routes exist. For an interpretable ablation, compare graph-aware and grade-aware schedules with similar broad difficulty and strand distributions where practical. Also compare graph-aware schedules with a graph-scrambled control that preserves selected graph characteristics, without claiming the resulting scramble is a pedagogically valid graph.

## 7. Testing dependency claims

For each candidate structural or supporting relation A -> B selected for targeted investigation:
- Define independent tasks measuring A, B, and ideally a novel B composition/application.
- Keep all example exposures and budget fixed; swap or delay A relative to B, match time and other content as much as possible; avoid inadvertent direct A teaching inside B's lessons.
- Distinguish entry skill, acquisition of B, and final performance after both exposures. Intermediate performance can differ because available content differs; note that explicitly.
- Include unrelated control competencies and difficulty-matched alternatives where feasible.
- Compare acquisition curves aligned to both global training tokens and target exposures.
- Report equivalent final results, positive/negative acceleration, and interaction effects without assuming a structural dependency forces a positive curricular effect.

For alternative routes, a later experiment may selectively order one or another prior to B while preserving inventory. If B allows multiple methods, inspect evidence of strategy when justified, but avoid interpreting surface reasoning traces as definitive internal mechanisms. For conjunctions, factorial ordering interventions can test whether several prerequisites have complementary effects; plan resource costs before scaling.

Structural graph claims are design claims about desired task scope. Pedagogical support claims are hypotheses about acquisition acceleration or retention. The results may motivate ontology revision, but do not edit graph definitions retrospectively to create agreement with findings.

## 8. Validation contract for the implementing agent

Schema checks cover shape and local types. Semantic validation MUST additionally check:
- uniqueness and referential integrity of all IDs, domains, families, concepts and competencies;
- stable ID and revision rules;
- required direct-source existence and no deprecated references in a released graph;
- nonempty requirement records, groups and alternatives; route membership uniqueness, no self edge, no duplicate/subsumed alternative routes without rationale;
- union structural graph acyclicity, roots and reachability; introduction grades ordered, with same-grade ordering feasibility checked at unit/schedule gate;
- domain/family consistency and assessment plan presence;
- support and co-introduction links valid and distinct from structural rules;
- cross-strand integrations identifiable from primary family domains;
- warnings for unnecessary transitive edges, isolated nodes, ambiguous outcomes, unsupported concepts, or overloaded nodes (human review, not automatic rejection in every case).

At P2 additionally require instructional units for each released competency, direct and reinforcement metadata, assessment-family mapping, and a feasible graph-aware schedule against the planned document/occurrence representation. Negative fixtures should inject missing IDs, cycles, later-grade structural sources, empty groups, invalid alternatives, duplicate records, accidental mandatory support, premature co-introduction and invented exposure histories.

Schema validation alone cannot certify a pedagogical relationship. The fixture demonstrates design operations and limitations, not scientific evidence.

## 9. Open decisions before freeze

P6 proposes a resolved scheduling policy in docs/31: one verified full owner-direct occurrence in a strictly earlier completed optimizer update, deterministic OR route selection or actual designated route, all group and actual prior demands satisfied; no same-update or within-document credit and no support-edge preference in primary F. Feasibility and owner freeze remain pending. Earlier open questions below are design history and follow-up considerations.

- Whether a single route must be selected for the entire experiment or a deterministic rule can permit multiple routes per target/lesson.
- Exact exposure threshold and treatment of within-document chronology for F.
- Whether and how strongly to prioritize support edges; whether a pure structural or combined schedule is the primary graph intervention.
- How to match curriculum graph and difficulty-only schedules without eliminating meaningful differences.
- How far to draw concept mentions and implicit evidence into the formal exposure model.

These are deliberately deferred to P2, P4 and P6; no adaptive learner policy is authorized by this specification.
