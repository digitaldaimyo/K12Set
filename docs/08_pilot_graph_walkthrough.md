# 08 — Representative competency graph: water and resources

**Status:** Illustrative P1 design fixture, revision 0.2.0. Not intended as the entire curriculum or guaranteed correct placement of every competency.

Files:
- `schemas/competency_graph.schema.json`: draft JSON Schema 2020-12 for structural record shape.
- `curriculum/fixtures/water_resource_thread.graph.json`: representative graph. Contains no instructional text, assessment questions/answers, or empirical results.

## 1. Why this example?

Water and resource management connect several educational threads that begin independently. Quantitative competence, material properties, communication, experimental reasoning, community needs, and constraints can converge in a later decision. This is a better stress test of the ontology than a simple arithmetic chain.

## 2. Illustrative stage progression

| Grade | Selected introduction(s) in the fixture |
|---|---|
| K | Count short textual lists, identify described properties, form categories, recognize community roles |
| 1 | Add/subtract counts, classify physical states |
| 2 | Order events, describe phase changes, identify resource use |
| 3 | Add compatible volume measurements, write supported descriptions |
| 4 | Part-whole fractions/equivalence, explain water cycle, explain process sequence |
| 5 | Ratios and scarcity |
| 6 | Variable expressions and controlled comparisons |
| 7 | Compare ratios or unit rates; check simple constraints |
| 8 | Compare options under constraints; interpret linked water reservoirs |
| 9 | Stock balance; evaluate evidence |
| 10 | Interval bounds on stock; explain trade-offs |
| 11 | Robust choice under explicitly bounded uncertainty; write a supported recommendation |
| 12 | Water allocation project using multiple strands |

Coverage is intentionally sparse. Several broad curriculum areas are omitted. For example, the fixture is not a complete mathematics trajectory and its simplified stock- and flow-model tasks assume textually provided, compatible units and bounded arithmetic. P2 must properly supply other competencies and refine task contracts, including subtraction, multiplication, division, unit conversions, proportionality and inference where relevant. The fixture is an ontology stress test, not a training-ready K–12 course.

## 3. Structural convergence and alternatives

A simplified subgraph (not all links shown):

```mermaid
flowchart TD
    C[Count objects] --> A[Add counts]
    C --> S[Subtract counts]
    A --> M[Volume measurement]
    A --> V[Variable expressions]
    M --> B[Stock balance]
    V --> B
    S --> B
    B --> U[Interval balance]
    R[Express ratios] --> RC[Compare ratios]
    R --> UR[Compare unit rates]
    RC --> OR{Either comparison route}
    UR --> OR
    A --> F[Check constraints]
    OR --> T[Compare feasible options]
    F --> T
    T --> O[Robust choice]
    U --> O
    P[Material states] --> PC[Phase changes]
    PC --> W[Water cycle]
    E[Order events] --> W
    W --> WR[Water reservoirs]
    M --> WR
    I[Identify resources] --> SC[Scarcity]
    SC --> TR[Trade-offs]
    EV[Evaluate evidence] --> RE[Supported recommendation]
    WR --> X[Water allocation project]
    O --> X
    TR --> X
    RE --> X
```

The Grade 8 feasible-option target illustrates alternative valid methods. The Grade 12 task explicitly integrates system interpretation, robust choice and communication of trade-offs. Its requirements are not a claim that every path must be learned independently first. A model may acquire several abilities together, or perform the target without demonstrating all intermediate competencies on our probes.

The ordering of structural roots and support links is equally meaningful. Fractional representation can facilitate ratio acquisition, but a ratio need not describe a part of a whole; a support link preserves that instructional hypothesis without declaring it a hard logical gate.

## 4. Planned diagnostics

The graph provides representative examples of:
- direct constituent requirements;
- a single route requiring multiple capabilities;
- multiple conjunctive groups;
- an alternative-method group;
- same-grade ordered competencies (e.g., part-whole fractions before equivalence);
- co-introduction without mutual dependency (process writing and scientific water-cycle explanation);
- supportive relationships that should not become scheduling gates;
- cross-domain composition and stable IDs independent of grade placement.

A readiness check should accept the Grade 8 comparison when feasibility plus either ratio or unit-rate comparison has met the selected exposure criterion. It should reject readiness when only quantitative comparison is present, if feasibility is missing. It should not require both comparison approaches. The co-introduction group must not impose an artificial ordering.

The Grade 12 objective must specify whether option enumeration, conservation, stock calculations, bounds, communication, and trade-off reasoning are scored separately and jointly. Detailed prompts, scoring and item families are P5 work. P2 must fill curriculum gaps before the example becomes a fully realizable course.

## 5. Scope limitations

The example graph and schema were authored for planning and semantic review. Structural edge rationales are provisional claims about bounded exercises; reviewers should challenge any edge that really expresses helpful teaching history instead. No source material is collected, no scoring rubric is finalized, no corpus/exposure schedule exists, and no model was trained.

An ad hoc schema/graph check was performed for the saved fixture; a production validator including malformed test cases is a later implementation gate.
