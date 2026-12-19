# 00 — Research charter

**Status:** Draft 0.1.0

## 1. Question and motivation

Human curricula are organized around accumulating knowledge and competence. Reading supports independent knowledge acquisition; arithmetic supports algebra; algebra supports quantitative modeling; and knowledge developed along different strands can converge in engineering, economics, or scientific investigation. The project asks whether an analogous instructional organization has measurable value for autoregressive language models.

The intervention is the organization of educational exposures, not a new model architecture or a claim of human-like cognition. The initial experiment trains decoder-only language models from scratch using next-token prediction. Later work may study instruction tuning or architecture interaction separately.

## 2. Research objectives

| ID | Objective | Primary evidence |
|---|---|---|
| RQ-01 | Does instructional order affect eventual learning? | Matched exposure comparisons at identical token budgets |
| RQ-02 | Does a prerequisite improve acquisition of a dependent competency beyond ordinary easy-to-hard ordering? | Dependency-aware vs difficulty-only comparison; targeted edge interventions |
| RQ-03 | Does spiral review mitigate forgetting or improve transfer? | Competency trajectories with equalized exposures |
| RQ-04 | Can learned skills compose in unseen combinations? | Held-out compositions, novel contexts, independently generated tests |
| RQ-05 | Does curriculum organization alter representations? | Pre-registered probes and interventions, with appropriate controls |
| RQ-06 | Can competencies emerge before direct instruction? | Assessments outside the training schedule, explicit and latent exposure audits |

The corpus must be an instrument for testing these questions, not a benchmark optimized to yield positive results.

## 3. Hypotheses and competing explanations

- H1: Prerequisite-aware schedules improve acquisition rate or final competency relative to shuffled exposure.
- H2: The effect of prerequisite order survives comparison with schedules matched for estimated difficulty.
- H3: Interleaved recurrence reduces forgetting relative to strictly blocked instruction when total exposures are matched.
- H4: Connected cross-strand instruction improves performance on unseen compositions.
- Null: After matching total exposure, architecture, compute, and difficulty, any differences are small, unstable, or absent.
- Adverse possibilities: early diversity restriction hurts general language learning; late-stage specialization causes forgetting; structured ordering overfits style or document families; delayed advanced text deprives models of useful signals; apparent benefits are explained by difficulty or recency.

## 4. Scope

Initial scope:
- English-language, text-only educational corpus.
- Thirteen organizational levels K–12. Grades are ordinal teaching stages, not literal human age or developmental equivalence.
- Five interconnected strands: language/communication; mathematics/quantitative reasoning; natural sciences; social sciences/human systems; logic/problem-solving/synthesis.
- Common real-world knowledge and a separately labeled controlled fictional/simulated knowledge environment.
- A diversity of exposition, stories, dialogue, instructions, worked examples, observations, exercises, and projects; not exclusively Q&A.
- Multiple independent skills and knowledge dependency chains.

Excluded from the initial experiment:
- Claims about general intelligence, human development, or school policy.
- Multimodal learning, agentic tool use, physical motor skills, or unbounded real-world knowledge.
- A commercial-grade foundation model; exhaustive national curriculum compliance.
- Student records, private educational data, or learner-identifiable data.

## 5. What a successful research program looks like

Success can be a credible positive, negative, mixed, or null result. At a minimum:
- Reproducible, validated curriculum and corpus snapshots with traceable provenance.
- Assessment families that measure direct mastery, transfer, retention, and composition without training leakage.
- Controlled fixed-exposure schedules whose differences are documented and verified.
- A run manifest sufficient for independent reproduction.
- Analysis reporting uncertainty, compute, actual exposures, limitations, and all planned conditions.
- A meaningful interpretation distinguishing ordering, difficulty, review, content, and other confounds.

## 6. Design philosophy

Collect material to satisfy curriculum targets; do not construct targets after indiscriminately collecting text. Separate claims about sequencing from claims about corpus quality or content. Prefer objective checks in formal domains and independent reference checks in factual domains. Favor a small complete vertical slice before production scale. Keep both authentic and controlled material: authentic language tests ecological validity, controlled worlds test mechanistic hypotheses.

This is a planning charter; no performance claim is made.
