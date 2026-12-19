# 11 — Longitudinal threads and integration

**Status:** Proposed P2 blueprint, revision 0.3.0.

## 1. Why threads?

Grade-level cells ensure breadth. Longitudinal threads provide continuity. Neither is the competency graph: the precise prerequisite contracts live in the competency and dependency registries. A thread is an authoring and evaluation planning path indicating ideas to revisit, develop and eventually combine.

The core should contain many connected and partially independent threads, not a single arithmetic ladder and not isolated subject shelves. Some threads develop common infrastructure (language, number, logic); others provide meaningful factual context or discipline-specific operations. High-level tasks should combine them in ways not fully rehearsed.

The table below is an illustrative progression. Individual anchor terms are not competency IDs; P2 inventory work decides how many observable capabilities they represent.

## 2. Proposed core threads

| ID / thread | K–2 foundations | Grades 3–5 application | Grades 6–8 abstraction | Grades 9–10 analysis | Grades 11–12 synthesis |
|---|---|---|---|---|---|
| T01 Text and meaning | Words, statements, referents, events | Paragraphs, main ideas, context, summaries | Claims, source comparison, multi-source meaning | Literary/technical analysis and evidence | Research synthesis and critique |
| T02 Narrative, literature and cultural expression | Stories, dialogue, sequence | Narrative perspective, poems, themes, genres | Figurative meaning, contrasting accounts, rhetoric | Literary interpretation, comparative works | Creative/analytical synthesis for audiences |
| T03 Number and proportionality | Counting, equality, add/subtract, equal groups | Multiplication/division, fractions/decimals, ratios | Signed quantities, rates, percentages, equation contexts | Algebraic equivalence, nonlinear growth, conditional reasoning | Quantitative modeling, bounds, optimization |
| T04 Space, measurement and representation | Positions, shape properties, time/length | Units, area, volume, conversion, maps | Coordinates, scale, similarity, geometry | Geometric reasoning, representations and proof | Trig/vectors, spatial and engineering models |
| T05 Data, chance and uncertainty | Counted categories, simple tables | Comparisons, frequency, center | Distributions, sampling, elementary probability | Conditional probability, variability, bounds | Estimation, inference, sensitivity/robustness |
| T06 Matter, energy and mechanics | Materials, states and changes | Water cycle, forces and energy transfer | Particles, motion, transfers/conservation | Chemical/physical quantities and reaction models | Mechanics, waves, electricity, integrated models |
| T07 Life and ecological systems | Living things, traits, habitats | Life cycles, food chains, ecosystems | Cells, heredity, population interactions | Metabolism, genetics, natural selection | Coupled systems, ecological/engineering choices |
| T08 Earth, environment and space | Weather, day/night, Earth materials | Water, landforms, Earth systems, solar scale | Reservoirs, climate, linked Earth systems | Earth/material systems and evidence | Resource and climate-related models; limits and trade-offs |
| T09 Inquiry and evidence | Observation statements and basic distinctions | Description, comparison, source evidence | Experimental variables, hypotheses, model tests | Source evaluation, experiments, inference limits | Study design, reproducibility, alternative explanations |
| T10 Geography, history and culture | Places, routes, everyday roles, past/present | Regional geography, settlements, historical chronology, early societies | Human/environment relations, trade networks, institutions | Global contact, industrialization and modern change | Comparative systems, historical and cultural synthesis |
| T11 Resources, institutions and economics | Needs, wants, roles, rules | Resource use, goods, scarcity, exchange | Incentives, law, governance and allocation | Opportunity cost, markets, policies and labor | Robust choices with competing human objectives |
| T12 Logic and computation | Categories, sequences, conditionals | Procedures, repeated steps, data and state | Logic, variables, loops, collections, functions | Abstraction, structured programs, testing and inference | Verification, model integration and algorithmic decisions |
| T13 Systems, constraints and design | Simple choices and ordered actions | Processes, rule violations, contextual problems | Feasibility, linked systems and model prediction | Model evaluation, trade-offs and bounded uncertainty | Optimization, robustness, interdisciplinary capstones |

Threads are not mutually exclusive: e.g., conservation of mass in T06 and reservoir balance in T08 may reuse the same quantitative competency T03 rather than duplicating it.

## 3. Recurrence model

Each thread needs a progression plan at each anchor:
- **Introduce:** directly teach a new concept or capability.
- **Practice:** vary numbers, entities, contexts, formats and representations at the same performance scope.
- **Revisit:** use an established competency in subsequent units, especially after substantial instructional separation.
- **Extend:** introduce a new bounded competency whose contract differs meaningfully.
- **Converge:** combine capabilities from previously independent threads into a new scoped task.

These roles belong to planned units and approved documents. A competency remains the same when reviewed, and a new grade does not automatically justify a new node. Record intentional review of prior capabilities, incidental concept mentions, direct instruction and cross-domain application separately.

For any snapshot used for order-only experiments, planned repeated occurrences are fixed before assigning schedules. Curriculum-native unit order can guide an incremental schedule, but shuffle and reverse baselines reuse the same docs/occurrences. Do not count an extra exposition unique to one condition as a schedule advantage.

## 4. Representative convergence map

| Integration family | Independent threads that converge | What must be demonstrated | Example upper-stage application |
|---|---|---|---|
| I01 Water and resource systems | T01, T03–T06, T08–T09, T11, T13 | Track quantities and reservoirs; check uncertainty/limits; compare allocations; justify with evidence | Bounded community water allocation |
| I02 Living systems and food | T03, T05, T07–T09, T11, T13 | Explain a mechanism or food relation; interpret observations; compare constrained options | Evaluate a food supply/ecosystem model |
| I03 Energy, measurement and transport | T03–T06, T09, T11–T13 | Convert quantities; apply stated models; evaluate alternatives and reliability | Compare energy or transportation system designs |
| I04 Historical and civic inquiry | T01–T02, T05, T09–T11, T13 | Situate events and evidence; interpret source/data differences; reason about institutions and competing objectives | Analyze a bounded public decision from documents and data |
| I05 Algorithmic and simulated environments | T01, T03, T05, T09, T12–T13 | Define state/update rules; trace/test; compare algorithms and validate output | Implement or analyze a small inventory or routing simulation |

Each integration family must include tasks that use genuinely different combinations rather than binding all competencies exclusively to one fixed story. E.g., a unit rate should be introduced and practiced in unrelated contexts before a transport-design project, so that an assessment measuring recombination is meaningful.

## 5. Capstone contracts (planning level)

A Grade 12 capstone is not necessarily a long document. It is a bounded composition of earlier competencies with:
- Explicit inputs, objectives, constraints, assumptions and source/observation evidence.
- Clearly identified component capabilities and their allowed alternative routes.
- A verifiable target or set of acceptable outcomes; written justification with independent criteria.
- A fresh scenario, parameter configuration, source combination or topology for evaluation, not an answer supplied in earlier instructional material.
- Component scores and a joint success score. Do not credit a persuasive narrative that violates a mathematical constraint; distinguish correct computation with weak explanation from complete success.

Examples for later specification:
1. **Water system:** given reservoir topology, initial stock, bounds on flows, resource demands, options and a per-unit objective, choose and justify a robust feasible policy. Components: conservation/stock, feasibility, trade-offs and evidence.
2. **Energy comparison:** given candidate machines and stated physical relations, usage profiles, cost/energy bounds and reliability constraints, determine feasible options; compare objective and sensitivity. No unprovided engineering realities required for a simplified model.
3. **Historical/civic inquiry:** given primary and secondary excerpts, a chronology, geographic facts, and a small data table, explain plausible competing interpretations and qualify a conclusion. Rubrics must not enforce a particular unsupported ideological conclusion.
4. **Computational inventory/transport design:** given a small formal world and explicit update rules, trace or propose a bounded algorithm meeting constraints; show test cases and diagnose failure. Programmatic oracle can check formal output.
5. **Ecological or food resource model:** given simplified population/food interactions or food-production assumptions, compare outcomes under candidate interventions and identify inferential limits.

These descriptions are specifications of task *families*, not actual assessment prompts. Assessment generation, scoring and family isolation are P5 work.

## 6. Dependency and exposure audits

When a thread is instantiated, audit:
- Coverage by grade, domain, family and concept. A later use must have explicit or implicit educational precursors, or a rationale for being a new independent skill.
- Structural requirements with correct AND/OR semantics. A thread arrow or common topic is not a structural edge; a helpful earlier topic may be pedagogy support instead.
- The intended introduction grade of every required source and the feasibility of same-grade order.
- Alternative solutions and plausible shortcut cues, especially in capstones.
- Distributed contexts: do not teach every occurrence of a competence in a single fictional setting or by one wording template.
- Availability of independent direct-mastery and transfer tests, and evidence that test families were absent from training.
- Content chronology and recurrent exposure. Classify mentions vs direct instruction, and audit actual occurrences at schedule generation time.

Coverage does not imply mastery; track scope coverage, instructional material coverage, prior exposures, and measured performance separately.
