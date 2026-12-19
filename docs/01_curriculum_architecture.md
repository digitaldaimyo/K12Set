# 01 — Curriculum architecture

**Status:** Draft 0.3.0. High-level framework; P1 ontology and graph semantics are detailed in documents 06–08. Documents 09–12 and the machine-readable blueprint now describe P2 scope and sequence; the bounded pilot inventory remains to be completed.

## 1. Curriculum layers

The curriculum comprises four distinct layers.

1. **Educational map:** grade bands and subject strands provide pedagogical organization.
2. **Competency graph:** machine-readable knowledge and skill nodes plus explicit relations.
3. **Instructional units:** groups of objectives, examples, review material, and prerequisite expectations.
4. **Delivery schedule:** ordering and recurrence of already-approved document IDs. This is an experimental variable, not embedded in the content.

A document's grade assignment does not alone specify its prerequisites, difficulty, or identity.

## 2. Provisional grade progression

| Grade | Emphasis | Language | Mathematics | Natural sciences | Social systems | Reasoning |
|---|---|---|---|---|---|---|
| K | Recognition | Everyday words; short statements | Counting, shapes | Objects, living things | Household and community | Same/different, grouping |
| 1 | Description | Sentences, simple stories | Addition/subtraction | Observable properties | Roles, directions | Order and comparison |
| 2 | Relationships | Sequences, explanations | Place value, time | Changes, habitats | Maps, shared rules | Basic cause/effect |
| 3 | Structure | Paragraphs, narrative | Multiplication, measurement | Life cycles, materials | Settlements, resources | Multi-step tasks |
| 4 | Composition | Summaries, instructions | Fractions, geometry | Cycles, energy | Regions, exchange | Process explanation |
| 5 | Systems | Longer informational texts | Decimals, ratios | Ecosystems, matter | Trade, institutions | Comparing systems |
| 6 | Abstraction | Evidence and hypotheses | Variables, signed numbers | Experimental variables | Historical interpretation | Generalization |
| 7 | Formal reasoning | Argument, counterexample | Equations, proportionality | Forces and interactions | Governance, population | Constraints and inference |
| 8 | Modeling | Comparative analysis | Functions, geometry | Interacting systems | Economic models | Predictive models |
| 9 | Specialization | Analytical essays | Algebra, statistics | Biology | Evidence in history | Formal logic |
| 10 | Integration | Technical explanation | Probability, geometry | Chemistry | Economics | Model evaluation |
| 11 | Advanced reasoning | Source synthesis | Trigonometry, statistics | Physics | Complex institutions | Multi-variable inference |
| 12 | Synthesis | Research and reports | Advanced modeling | Engineering synthesis | Interdisciplinary systems | Design under constraints |

This is an initial summary, not a complete standards-aligned curriculum. The finer scope in [10 — Grade-by-grade sequence](10_grade_by_grade_sequence.md) and the common-core policy in [09 — Educational scope](09_educational_scope.md) supersede this illustrative summary when they differ. Particular placements, coverage and sequencing still require competency-level review. Language learning and factual exposure are ongoing rather than isolated grade-specific courses.

## 3. Competency model

Competencies are observable, context-bounded capabilities that can be independently instructed, assessed and reused in dependencies. Domain/family classification, subject matter concepts, measurable competencies, instructional units, documents and assessment families are distinct record types.

The proposed P1 ontology defines stable grade-independent competency IDs, concept references, primary family and cross-domain tags, observable task contracts, outcome types and granularity criteria. See [06 — Competency ontology](06_competency_ontology.md). Registry IDs and graph relationships are not injected into training text.

## 4. Dependency graph

A structural requirement describes a capability used by a target task contract; it does not assert that isolated prior mastery of the source is necessary for a model. Pedagogical support is a distinct, testable instructional hypothesis. A target can require multiple constituent capabilities, accept alternate solution routes, or have no structural prerequisites at the chosen granularity.

Structural requirements are encoded as an AND of groups, with OR alternatives inside each group and ANDed competencies within each route. The proposed pilot requires the union graph to be acyclic and source introduction grades no later than target grade. Support links, co-introduction membership, and reinforcement/application metadata do not become hard structural edges. Cross-domain integration is identifiable from a target's constituent requirements. Schedule eligibility is a separate protocol applying a predeclared **exposure**, not mastery, criterion.

See [07 — Dependency semantics](07_dependency_semantics.md) for precise semantics, constraints and schedule diagnostics; see [08 — Pilot graph](08_pilot_graph_walkthrough.md) for a representative fixture.

## 5. Instructional units and educational threads

A unit must have a coherent educational purpose and explicitly declare introduced, reinforced and incidentally mentioned competencies. Its requirements specify a mix or minimum count of exposure types, not merely token volume. Each objective receives direct instruction, contextual application, adequate variation, and assessment.

Threads are longitudinal paths or subgraphs, for example:
- counting -> arithmetic -> fractions -> ratios -> algebra -> physics;
- observation -> classification -> measurement -> experimental design -> evidence evaluation;
- vocabulary -> sentences -> narrative -> explanations -> sourcing and argument -> technical writing;
- resources -> exchange -> trade -> economic constraints -> policy modeling.

Choose threads that genuinely converge. For example, a water allocation project can require physical processes, ratios, map interpretation, resource constraints and written justification. The early material must not simply contain the answers to final assessment items in different words.

## 6. Spiral learning and exposure

The graph is content metadata. Spiral recurrence is delivery policy. Later units may embed earlier skills; explicit review may also repeat or vary earlier units according to a schedule. Track at least three kinds of exposure:
- direct teaching;
- intentional reinforcement/application;
- incidental mention or indirect evidence.

Earlier grades may naturally mention advanced concepts. Do not enforce artificial vocabulary bans or assume that mentioning a term equals instruction. Audit substantive teaching that occurs ahead of its intended stage. Natural language authenticity and clean intervention separation are both important.

For order-only comparisons, spiral schedules must be represented as an ordering of the same planned document occurrence multiset, not more practice tokens. If dynamically altering exposures is scientifically useful, treat it as a separate content/schedule intervention.

## 7. Difficulty is multidimensional

Record separate estimates for linguistic complexity, conceptual novelty, prerequisite depth, number of reasoning steps, numerical complexity, abstraction, document length, and context dependence. Grade and difficulty must not be used as synonyms. A familiar concept can be described in sophisticated language; an advanced concept can be introduced simply.

A later difficulty-only baseline requires a frozen difficulty estimator that does not know the explicit graph edges. Otherwise differences cannot distinguish graph sequencing from difficulty sequencing.

## 8. Controlled environment

Design at least one coherent artificial world with a versioned truth store (entities, laws, geography, history, rules). It must contain cross-grade learning chains and independently verifiable deductions. Do not include the full world specification in early instruction. Track when facts become explicit, inferable, or used in examples. Evaluation families may hold out entities, combinations, rules where instruction still enables inference, or novel scenarios; do not test unknowable facts as transfer.

## 9. Next specification gate

Review the proposed P1 ontology, dependency semantics, schema and fixture as the P2 inventory is expanded. P2 scope-and-sequence, additional threads and example unit ledgers are now available (09–12). Complete the bounded pilot competency inventory, prerequisite rationales, unit mapping and ledger before production. Freeze neither total competency count nor grade-level quotas until their educational purpose and QA burden are understood.
