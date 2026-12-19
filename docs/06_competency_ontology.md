# 06 — Competency ontology

**Status:** Proposed P1 specification, revision 0.2.0. Review required before expansion of the curriculum inventory. The companion fixture and schema are design instruments, not production data.

## 1. Purpose and separation of concerns

An educational classification system and a model-learning research instrument have different needs. A school topic can be quite broad; a research instrument must make sufficiently specific claims about what can be taught, observed and transferred. The ontology therefore separates placement, subject matter, measurable competence and material delivery.

| Layer | Meaning | Research role |
|---|---|---|
| Domain | Broad area of education | Reporting and coverage |
| Family | Coherent group of related competencies | Curriculum organization and coverage |
| Concept | Subject matter referred to, represented or manipulated | Semantic grounding and exposure metadata |
| Competency | An observable capability with a declared task boundary | Unit of instruction, assessment and dependency |
| Unit | Planned instructional package serving competencies | Material acquisition/production and coverage |
| Document | Actual text or other approved content | Training exposure |
| Assessment family | Set of distinct prompts/tasks measuring a capability | Evidence, splits, scoring |

These are separate record types, not successive stages of knowledge. A concept may support many competencies; a competency may use several concepts; a unit or document may teach or reinforce several competencies. Family membership is classification, not evidence that one skill depends on another. Units and assessment families are addressed separately in later planning.

Domestic activities, artistic, historical and cultural material may enrich the language and human-systems scope; the five domain labels are not an assertion that all school subjects must fit a single traditional category. Cross-domain tags are available without forcing duplication.

## 2. Domain and family organization

The initial domains are language/communication, mathematics/quantitative reasoning, natural sciences, social sciences/human systems, and logic/problem-solving/synthesis. Families group cohesive subject matter for coverage and authoring. Prefer one primary family per competency so counts and nominal ownership can be computed consistently, with additional domain tags where genuinely applicable.

A family is not itself a measured competency. It may have aggregate reporting criteria later but does not receive hard prerequisite edges. Do not create a parallel version of the same capability in two strands merely because it is used in both. If the context-specific task adds essential knowledge, representation or reasoning, it can warrant a distinct competency connected to the original.

Family/subject hierarchy is deliberately shallow in the pilot; authoring folders or optional subfamilies can be added later without modifying competency identities.

## 3. Concept registry

A concept identifies the referent or abstraction, e.g., fractions, phase changes, scarcity, measurement, evidence or causation. It may refer to an ordinary domain concept, a fictional-world concept, or a controlled-rule abstraction. Concepts are not assumed to be known merely because their name appears in text.

A concept entry has an immutable ID, title, brief definition distinguishing meaning and scope, and primary domain. A concept ID may be referenced by many competencies, including competencies in other domains. The registry is not intended to encode every historical fact or individual entity; structured reference facts and controlled world truth records are separate content/evidence layers. Introduce finer concepts only if the distinction matters for exposure, reasoning or instruction.

A text may introduce a word, state a fact, use an operation implicitly, or explain a conceptual relationship. Annotate the actual role rather than treating every concept mention as demonstrated competence.

## 4. What constitutes a competency?

A competency is a stable claim of an observable ability, not a school topic, document, term, internal mental state, or single question.

Use a common specification pattern:

> Given [allowed inputs/context], the model can [observable action] on [subject matter] within [scope/constraints], demonstrated by [criteria].

Example:

> Given two fractions with positive integer denominators and familiar notation, identify whether they have equal value and provide a valid justification (scaling, comparison of equivalent partitions, or another mathematically valid route), without requiring a particular algorithm unless that algorithm is itself the assessed skill.

This competency is more specific than "understands fractions" and more reusable than "knows 1/2 = 2/4." It separates the assessed outcome from a preferred solution strategy.

A competency record must identify the intended performance contract: what inputs are given, what answer or behavior is expected, bounds on task complexity, allowed representations/strategies where significant, what can be scored, and what constitutes an insufficient demonstration.

## 5. Outcome types

Assign a primary capability type for reporting, not as a rigid educational hierarchy. Mixed tasks can be marked compositional and connected to constituent skills.

| Type | Definition | Example evidence |
|---|---|---|
| declarative | Identify or state knowledge/facts/concept properties | Identify a solid, liquid or gas from a description |
| procedural | Execute a defined operation | Calculate total volume in compatible units |
| relational | Recognize or derive a relationship | Determine whether two fractions are equivalent |
| interpretive | Extract or explain meaning/evidence from material | Interpret a map legend |
| expressive | Communicate with specified constraints | State a conclusion with supporting evidence |
| compositional | Integrate independently meaningful competencies | Justify a resource allocation satisfying multiple constraints |

Cognitive action (recognize, recall, compare, calculate, infer, explain, evaluate, design, etc.) and task scope remain explicit in prose. No type is intrinsically a particular grade: a sophisticated declarative concept can be introduced late, while an early procedural competency can be simple.

Knowledge and skills share the competency record type. A fact may be individually assessed if important, but broad competence should not be replaced with a list of trivially distinct factoids. For recall, declare what information is expected to be learned rather than provided in the prompt; for reasoning, declare what information is intentionally supplied.

## 6. Granularity rule

Choose the coarsest competency that is independently teachable, assessable, reusable and meaningful for a dependency intervention.

Split a candidate when at least one criterion holds:
- Subskills can be acquired independently and are important separate prerequisites for later learning.
- Distinct failure modes require different instruction or scoring.
- New representations or problem scope add a genuinely new capability.
- A composite task conceals whether a learner acquired its constituent operations.

Merge or avoid creating new nodes when:
- Differences are only surface form, numeric operands, entities, phrasing, or scenario.
- Both variants share the same instructional contract and assessment criteria.
- An apparent distinction is merely increasing problem length or ordinary intra-unit practice.
- The node is a single example whose knowledge is already captured by a meaningful competency.

Borderline cases are expected. Record the granularity rationale in disputed cases and resolve it before committing a major inventory. Do not infer that finer nodes correspond to neurons/modules or that coarser nodes correspond to indivisible capabilities.

For example, fraction recognition, comparison and addition merit separate nodes because they serve different dependencies and assessments. Recognizing 1/2, 2/4 and 3/6 need not create distinct nodes. A substantially different task such as solving for an unknown ratio may merit its own competency.

## 7. Grade and developmental properties

A competency's introduction grade is an ordinal curriculum design choice (integer 0–12, where 0 is K). It is not its ID, difficulty, age, or point of mastery. Later units may practice, extend or integrate it. When a later outcome materially exceeds the original scope, represent it as a new competency with an explicit relationship; ordinary variation or review does not require a new node.

The model starts with tokenization and architectural inductive biases, not human perceptual or oral abilities. Kindergarten objectives must use meaningful observable text tasks, e.g., categorizing described objects, basic symbol/word use, quantities in lists, simple statements, order and relations. Do not claim competence in seeing colors, handwriting, motor activities, oral pronunciation or embodied tasks using a text-only assessment. If a capability relies on unmeasured language fluency common to all tasks, acknowledge that baseline rather than adding circular prerequisites for every word.

Language complexity and concept complexity remain separate. A stage-0 description may naturally use connecting words not formally taught as isolated lessons; pedagogical prerequisites should capture substantive capabilities, not exhaustive linguistic preconditions.

## 8. Stable identity and metadata

Proposed IDs are namespaced lowercase symbols: domain.math, family.math.number, concept.math.fractions, competency.math.fraction_equivalence. IDs use ASCII lowercase letters/digits/underscores and dots between segments, remain stable after changes to grade or preferred family, and are unique across record types. The descriptive namespace is historical after reassignment. IDs are not reused. Version/revision fields record evolution; substantive identity changes (scope no longer equivalent) receive a new ID with a deprecation mapping in a future migration manifest.

Required competency fields in the draft aggregate JSON schema:
- id, revision, title;
- primary_family_id, additional_domain_ids;
- introduction_grade;
- type, concept_ids;
- outcome (observable performance statement);
- conditions (supplied inputs and bounded context);
- evidence (acceptance criteria);
- exclusions (non-goals, insufficiencies or common confounds);
- assessment_plan (description of future assessment family; not actual eval prompts);
- status (draft, reviewed, deprecated).

The exact assessment rubrics, difficulty dimensions, instructional requirements, review policy and source rationale have separate registries or forthcoming schemas. Do not stuff unfinished fields with invented precision. Prioritization and educational rationale should accompany the expanded curriculum inventory at P2.

A future assessment family may map to more than one competency, but primary score attribution and whether the task is a direct mastery or composition probe MUST be explicit. Score observations are not part of the static ontology. Competency mastery is a protocol-dependent measured property, not a prerequisite requirement in fixed schedules.

## 9. Example record

```json
{
  "id": "competency.math.fraction_equivalence",
  "revision": 1,
  "title": "Recognize and justify equivalent fractions",
  "primary_family_id": "family.math.quantity",
  "additional_domain_ids": [],
  "introduction_grade": 4,
  "type": "relational",
  "concept_ids": ["concept.math.fraction"],
  "outcome": "Determine whether two fractions have equal value and justify the result.",
  "conditions": "Positive integer denominators, nonnegative numerators, familiar notation.",
  "evidence": ["Correct equivalence judgment", "Mathematically valid justification"],
  "exclusions": ["A correct guess without valid justification", "Requiring one specific algorithm"],
  "assessment_plan": "Novel equivalent and nonequivalent pairs, balanced judgments and reasoning criteria.",
  "status": "draft"
}
```

See the schema and fixture for machine-readable examples covering all grade levels. These records are representative, not exhaustive curriculum coverage.

## 10. Review questions for P1

- Does this representation preserve meaningful reusable capabilities without tracking every example?
- Can a curriculum author distinguish a concept from a competency and a competency from an assessment?
- Can an assessment designer identify the actual expected behavior and the relevant confounds?
- Can the same competency be reused across multiple grade-level units and subject contexts?
- Can an edge intervention compare order without assuming that measured mastery must occur before exposure to the dependent?
- Does a later edit to grade or family leave the underlying identity and experiment lineage intact?

Proceed to expansion only when these questions have satisfactory answers and the dependency semantics have been reviewed.
