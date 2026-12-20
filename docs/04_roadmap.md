# 04 — Roadmap and planning gates

**Status:** Draft 0.10.0 (P8 handoff; live gates remain unapproved)

The project is currently in specification planning. A gate is passed only when its required artifacts are present, coherent, validated, and reviewed. Gates may overlap in design; production may not bypass their dependencies.

## Phase P — Specification (current)

| Gate | Work package | Required outputs / acceptance evidence |
|---|---|---|
| P0 | Charter and architecture | Charter, architecture, experimental-control principles, glossary/decisions; project owner review |
| P1 | Competency framework | Objective and concept taxonomy; stable registry model; dependency and route semantics; representative vertical graph; schema and graph validator criteria; review of granularity and edge rationales |
| P2 | Curriculum blueprint | Detailed scope-and-sequence and K–12 competency inventory or bounded pilot subset and expansion rule; objective and prerequisite rationales; instructional-unit ledger; cross-strand threads; exposure policies |
| P3 | Source and rights policy | Reviewed candidate source catalog; source-pool definitions; per-item eligibility and rights evidence rules; acquisition recipes; target coverage and rejection criteria |
| P4 | Production/QA design | Schemas for sources/documents/generators/QA; generation contracts and templates; normalization, provenance, dedup, coverage and review specifications; pilot acceptance thresholds |
| P5 | Assessment design | Competency-to-assessment mapping; benchmark family and split specifications; answer verification and rubrics; held-out test protocol; contamination audit design |
| P6 | Experiment protocol | Fixed-exposure schedule algorithms and diagnostics; tokenizer/model/data pipeline design; metrics; reproducibility; resource plan; pilot vs confirmation criteria and preregistration template |
| P7 | Implementation handoff | Consolidated design review candidate; repo contract; prioritized issues, tasks, dependencies and acceptance tests; separate owner approval before implementation |
| P8 | Autonomous operations and kickoff | Persistent job/control-plane design, scope/budget authorization, QA and expansion policy, operational schemas and fixtures, first Codex assignment and acceptance report; no live work approved |

**Planning progress:** P1 defines ontology and dependency semantics; P2 includes the 65-cell broad scope and 13 threads plus a concrete proposed bounded registry (78 competencies), unit plan (50 units), explicit scope/traceability, 78 assessment-family descriptions and 411 material requirement rows. The planning linter checks shape, references, dependencies, prior-exposure witness, route diversity, later reviews and budget rollups; negative fixtures rejected. Semantic review and owner approval remain required. P3 design now specifies 15 candidate collection records, an empty item decision registry and schema, role-sensitive matching for all 411 requirements, acquisition/rights rules and a 12-unit feasibility proposal. Actual item approvals, feasibility, jurisdiction and release intent remain open; P4 now specifies deterministic empty slots, canonical document and generation contracts, private world and projection boundaries, independent QA and calibration, and coverage/freeze protocol. A fixture checks only structure and one explicit rendered calculation. P5 defines 2,328 proposed item slots, 788 family reservations, protected partition and scorer contracts, calibration, checkpoint metrics and synthetic audit checks. Actual private items, scorer validation, real split audits and rights approvals remain open. P6 specifies candidate small from-scratch models, train-only tokenizer, fixed document-isolated padded batches, six deterministic curriculum orders, completed-update exposure gating, equal inventory audits, checkpoint/statistics and staged capacity/pilot/confirmation. Synthetic fixture only; actual trainer, corpus/tokenization, real benchmarks, measured throughput/owner approval remain pending. P7 consolidated handoff is available in docs/35–38 for owner review. P8 defines autonomous operations in docs/39–42 and CODEX_KICKOFF.md, with default-zero live quotas and structural audits. The owner-submitted kickoff can authorize scoped offline engineering; later gates remain independent. No production or training gate is passed.

## Phase I — Implementation and validation

| Gate | Work package | Required evidence |
|---|---|---|
| I0 | Repository scaffold | Versioned schemas, configs, tooling skeleton, deterministic tests, documentation and tiny fixture |
| I1 | Graph and curriculum validator | Validates IDs, required edges, grade constraints, closure, target/test mapping; rejects injected defects |
| I2 | Source and provenance tooling | Eligibility review and quarantine, acquisition/import fixture, immutable manifests, lineage checks |
| I3 | Material production | One authentic import, one authored/generation example and one programmatic path per relevant pilot strand; validation logs |
| I4 | Assessment and splitting | Independent families, deterministic scorer fixtures, contamination checks and intentional leak rejection |
| I5 | Vertical-slice corpus | K–12 slice, several full threads, cross-strand units, coverage and rights audits, test manifest, frozen snapshot |
| I6 | Scheduler and trainer | Equal realized exposure checks, order diagnostics, tokenizer/trainer/evaluator smoke tests, checkpoint/resume determinism |
| I7 | Pilot training | Budget-approved paired runs, validated metrics, uncertainty and compute estimates, diagnostic failures recorded |

## Phase E — Full experiments

| Gate | Work package | Required evidence |
|---|---|---|
| E0 | Scale authorization | Pilot supports planned measurements; source/QA costs and compute budget reviewed; design frozen or revisions approved |
| E1 | Corpus expansion | Approved corpus snapshot, versioned dataset card, coverage and audit report; separate validation/test families |
| E2 | Development experiments | Condition algorithms verified, model capacity and evaluation calibrated; preregister confirmation without test-tuning |
| E3 | Confirmation | Matched training with predeclared seeds and final assessments; deviations documented |
| E4 | Mechanistic investigations | Targeted edge interventions, graph shuffle controls, representation tests, recency controls where indicated |
| E5 | Synthesis and release | Research report, reproducible instructions, manifests, limitations, rights-aware shareable artifacts and release approval |

## Provisional repository structure

```text
README.md
AGENTS.md
docs/
  00_research_charter.md
  01_curriculum_architecture.md
  02_corpus_architecture.md
  03_experimental_design.md
  04_roadmap.md
  05_decision_register.md
  ... future detailed specs ...
curriculum/
  blueprint/
  fixtures/
  pilot/
  registry/
  units/
  threads/
schemas/
configs/
src/
  curriculum/
  acquisition/
  generation/
  validation/
  assessments/
  scheduling/
  training/
tests/
  fixtures/
scripts/
notebooks/
manifests/
reports/
```

This is a suggested organization for implementation. Raw copyrighted/restricted assets, large corpora, model checkpoints, credentials and temporary outputs should not default into git. Store them in approved locations with checksums, reproducible acquisition instructions and access controls; never commit credentials. Small rights-approved fixtures, code, configs and manifests belong in source control.

## Planning method

For each planning round:
1. Identify open questions and affected documents.
2. Decide the general principle before detailed data entry.
3. Author representative examples and stress-test edge cases.
4. Specify verifiable deliverables and acceptance conditions.
5. Update decisions and log compatibility implications.
6. Mark unresolved items rather than filling unknowns by invention.

P7 design sign-off authorizes only explicitly approved implementation scope. The operational gates in docs/38 remain separate. No one should treat this initial planning snapshot as a finished production assignment.
