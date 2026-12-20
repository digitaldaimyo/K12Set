# K12Set — K–12 Curriculum Learning Research

**Specification revision:** 0.10.0 (autonomous production design and Codex handoff)  
**Status:** P0–P7 planning drafted; P8 autonomous production design and kickoff ready for owner review. No real operational gate approved.  
**Project repository:** [digitaldaimyo/K12Set](https://github.com/digitaldaimyo/K12Set). Working project name: K12Set.

## Purpose

Design a reproducible K–12-inspired educational environment for training language models from scratch and investigating whether prerequisite-aware, cumulative knowledge construction changes learning efficiency, retention, transfer, compositional reasoning, and internal representations.

This is not a replacement for human education, a claim that model learning mirrors human development, or a quest to maximize performance by curriculum manipulation alone.

## Start here — consolidated handoff

**Agent kickoff:** [CODEX_KICKOFF.md](CODEX_KICKOFF.md) — submit this prompt to Codex to authorize the bounded G0 engineering assignment. Merely reading the file grants no authority.

**P8 autonomous production:** [Job architecture](docs/39_autonomous_production_architecture.md), [bounded authority and budgets](docs/40_operational_governance_and_approvals.md), [incremental scaling and QA](docs/41_incremental_scaling_and_quality_control.md), [Codex engineering acceptance](docs/42_codex_implementation_handoff.md). [Operation catalog and default-zero policy](curriculum/operations/operations_policy.json), [job intent schema](schemas/operation_job_intent.schema.json), [approval envelope schema](schemas/operation_approval_envelope.schema.json), [test-only contracts](curriculum/fixtures/operations/fixture.json). No queue engine, live source or provider call, training or live grants implemented by this revision.

[Master specification](docs/35_consolidated_specification.md) · [Critical audit](docs/36_critical_audit_and_risk_register.md) · [Implementation work packages](docs/37_implementation_work_packages.md) · [Owner decisions and gates](docs/38_owner_decisions_and_release_gates.md). These govern the transition to implementation; the earlier detailed documents remain necessary references. [Issue registry](curriculum/handoff/audit_registry.json) and [task/gate registry](curriculum/handoff/implementation_plan.json) are review candidates, not authorizations.

Offline aggregate audit: `python scripts/validate_consolidated_spec.py --self-test --rebuild`. P8 audit: `python scripts/validate_operations_spec.py --self-test`. Both perform only public design checks, not production validation.

## Read in order

1. [Research charter](docs/00_research_charter.md): objectives, hypotheses, scope, success and failure.
2. [Curriculum architecture](docs/01_curriculum_architecture.md): competencies, prerequisite graph, grades, spiral reinforcement, cross-subject integration.
3. [Corpus architecture](docs/02_corpus_architecture.md): acquisition, provenance, document model, validation, assessment separation.
4. [Experimental design](docs/03_experimental_design.md): controls, exposures, metrics, causal interpretation.
5. [Roadmap and planning gates](docs/04_roadmap.md): staged work packages, deliverables, acceptance criteria.
6. [Decision register](docs/05_decision_register.md): design commitments, provisional choices, unresolved decisions.
7. [Competency ontology](docs/06_competency_ontology.md): measurable competency contracts, classification, concept registry, grade, identity and granularity.
8. [Dependency semantics](docs/07_dependency_semantics.md): structural requirements, alternative routes, support, co-introduction, exposure and experimental interpretation.
9. [Representative graph](docs/08_pilot_graph_walkthrough.md): walkthrough of a K–12 water/resource thread involving all five domains.
10. [Educational scope](docs/09_educational_scope.md): five domains, common core, extensions, stages and educational breadth.
11. [Grade-by-grade sequence](docs/10_grade_by_grade_sequence.md): all 13 grades and 65 scope cells, with representative outcomes and integration scenarios.
12. [Longitudinal threads](docs/11_longitudinal_threads.md): 13 threads, recurrence, cross-strand convergence and capstone families.
13. [Pilot and unit planning](docs/12_vertical_slice_and_unit_planning.md): bounded pilot, reconciliation of the P1 graph, candidate unit ledgers and acceptance criteria.
14. [Bounded pilot registry](docs/13_pilot_competency_registry.md): 78 competency contracts, revised graph, traceability and grade overview.
15. [Unit architecture](docs/14_instructional_unit_architecture.md): 50 introduction units, roles, slot requirements, alternative routes and assessment plans.
16. [Material budget and validation](docs/15_pilot_material_budget_and_validation.md): computed estimates and structural validation.
17. [Source registry and eligibility](docs/16_source_registry_and_eligibility.md): per-item rights and action decisions, provenance and pools.
18. [Candidate catalog and acquisition](docs/17_source_catalog_and_acquisition.md): 15 candidate collection records, discovery and extraction procedures.
19. [Source matching and decision policy](docs/18_source_matching_and_decision_policy.md): role-sensitive acquisition and generation rules, scoring and gap handling.
20. [Source feasibility and handoff](docs/19_acquisition_feasibility_and_agent_handoff.md): stratified preflight, provisional targets and offline validation.
21. [Production architecture](docs/20_material_production_architecture.md): stable document slots, candidate records, exposure spans and immutable pipeline.
22. [Extraction and generation contracts](docs/21_generation_and_extraction_contracts.md): pathway/role-specific producer interfaces, verifiable rendering and cost gates.
23. [Controlled worlds and reveal](docs/22_controlled_worlds_and_reveal_protocol.md): private truths, authorized projections and channel isolation.
24. [QA and calibration](docs/23_quality_assurance_and_calibration.md): mandatory gates, independent verification, rubric, difficulty and family grouping.
25. [Production acceptance and handoff](docs/24_production_acceptance_and_handoff.md): coverage, freeze criteria, fixture and implementation milestones.
26. [Assessment architecture](docs/25_assessment_architecture.md): competency reservations, direct/transfer/composition/calibration and route diagnostics.
27. [Family splits and contamination](docs/26_family_split_and_contamination_protocol.md): transitive lineage isolation, protected audit, access controls and incident handling.
28. [Scoring and validation](docs/27_scoring_and_assessment_validation.md): exact and rubric-based scoring, failure policies, shortcut controls and calibration.
29. [Measurement timeline](docs/28_measurement_schedule_and_interpretation.md): dev/final isolation, 16-competency sentinel, exposure joins, anticipation and retention.
30. [Assessment acceptance and handoff](docs/29_assessment_acceptance_and_handoff.md): operational gates and isolated fixture checks.
31. [Training architecture and resource plan](docs/30_training_architecture_and_resource_plan.md): from-scratch Transformer, tokenizer, document-isolated padding, objective and budget.
32. [Curriculum schedules](docs/31_curriculum_schedules_and_exposure_semantics.md): six deterministic fixed permutations, earlier-update prerequisite gating and controls.
33. [Run manifests and execution audits](docs/32_run_manifests_and_execution_audits.md): exact occurrence, delivery, checkpoint and optimizer accounting.
34. [Checkpoint metrics and analysis](docs/33_checkpoint_metrics_and_statistical_plan.md): exposure-aligned trajectories, paired contrasts, inference and prospective sizing.
35. [Experiment gates and preregistration](docs/34_experiment_gates_and_preregistration.md): staged dev/pilot/confirmation, budget, failure and handoff.
36. [Agent instructions](AGENTS.md): workflow, constraints, and implementation handoff.

P1 design assets: [draft JSON Schema](schemas/competency_graph.schema.json) and [illustrative graph fixture](curriculum/fixtures/water_resource_thread.graph.json). They are examples for design review, not production registries.

P2 design assets: [machine-readable K–12 blueprint](curriculum/blueprint/k12_scope_sequence.json), [blueprint schema](schemas/scope_sequence.schema.json), and [candidate seed mapping](curriculum/blueprint/pilot_seed_mapping.json). The scope and sequence is a proposed authoring map, not a complete atomic registry or proof of mastery.

The current concrete P2 pilot assets are the [competency registry](curriculum/pilot/competency_registry.json), [instructional unit plan](curriculum/pilot/instructional_unit_plan.json), [traceability](curriculum/pilot/competency_traceability.json), [scope selection](curriculum/pilot/scope_coverage.json), and [material budget](curriculum/pilot/material_budget_summary.json), with schemas and a [planning linter](scripts/validate_pilot_plan.py). These supersede the illustrative P1 graph and tentative P2 unit examples for pilot planning. They do not authorize data acquisition or training.

P3 design assets: [candidate source catalog](curriculum/acquisition/source_catalog.json), [proposed policy](curriculum/acquisition/eligibility_policy.json), [empty exact-item registry](curriculum/acquisition/source_item_registry.json) and [item registry schema](schemas/source_item_registry.schema.json), [411-row source matching plan](curriculum/acquisition/source_to_requirement_plan.json), [deterministic plan builder](scripts/build_acquisition_match_plan.py) and [planning validator](scripts/validate_acquisition_plan.py). Collection candidates are unapproved and no material has been acquired.

P4 design assets: [production slot plan](curriculum/production/production_slot_plan.json), [QA policy](curriculum/production/qa_policy.json), schemas for [documents](schemas/production_document.schema.json), [generation contracts](schemas/generation_contract.schema.json), [world instances](schemas/controlled_world.schema.json), [reveal projections](schemas/world_projection.schema.json), [quality reviews](schemas/quality_review.schema.json), [slot selection](schemas/slot_selection.schema.json), and [generation events](schemas/generation_event.schema.json). The [isolated fixture](curriculum/fixtures/production/fixture.json) tests plumbing only; it must NEVER be included in a training/evaluation dataset. [Slot builder](scripts/build_production_plan.py), [fixture builder](scripts/build_production_fixture.py), [production linter](scripts/validate_production_plan.py). 

P5 design assets: [assessment reservation plan](curriculum/assessment/assessment_reservation_plan.json), [assessment policy](curriculum/assessment/assessment_policy.json), private schemas for [items](schemas/assessment_item.schema.json), [answers](schemas/assessment_answer.schema.json), [partition manifest](schemas/assessment_partition_manifest.schema.json), [evaluation events](schemas/assessment_evaluation_event.schema.json); [plan builder](scripts/build_assessment_plan.py), [isolated fixture builder](scripts/build_assessment_fixture.py), [planning linter](scripts/validate_assessment_plan.py). The [public engineering fixture](curriculum/fixtures/assessment/fixture.json) is forbidden in training, development and final sets. 2,328 proposed items across 788 family reservations; no actual benchmarks or keys.

P6 design assets: [experiment policy](curriculum/experiment/experiment_policy.json), proposed schemas for [inventory](schemas/training_occurrence_inventory.schema.json), [schedule](schemas/training_schedule_manifest.schema.json), [run](schemas/training_run_manifest.schema.json), [update event](schemas/training_update_event.schema.json), [preregistration](schemas/experiment_preregistration.schema.json), [scheduler reference](scripts/experiment_reference.py), [fixture builder](scripts/build_experiment_fixture.py), [planning linter](scripts/validate_experiment_plan.py). [Isolated synthetic scheduling fixture](curriculum/fixtures/experiment/fixture.json): no training, real data, actual tokenizer, measured GPU throughput or score. Equal final exposure and completed-update prerequisite simulation verified for six toy permutations.

## Specification maturity

Normative language is used intentionally: **MUST** indicates a project requirement in the current draft, **SHOULD** indicates a preferred approach, and **MAY** indicates an option. The project owner can revise any choice before it is frozen. Numeric targets marked provisional are not acceptance thresholds for scientific conclusions.

P1 contains the ontology and dependency semantics. P2 includes broad scope, longitudinal threads, and now a concrete bounded pilot registry, 50 units, grade/scope/thread traceability, material requirement ledger, and separate assessment-family plans. The pilot planning artifacts pass the schema and consistency linter but still require owner and educational semantic review, including source feasibility and realistic coverage. P3 now defines the candidate portfolio, rights/eligibility policy, all requirement-level acquisition preferences and preflight procedure; actual source feasibility and per-item permissions remain open. P4 now specifies production contracts, 1,243 empty slots, isolated controlled-world plumbing fixture, semantic QA and acceptance protocol. P3 feasibility, real item rights, generation/provider/cost review, real multi-world and independent human checks remain open. P5 now defines protected assessment contracts, coverage reservations, split/isolation and private audit, independent scoring and checkpoint measurement. Actual item creation, scorer calibration, private family allocation and real contamination audits remain open. P6 proposes concrete model/optimizer/tokenizer/packing settings, exact six fixed schedule algorithms, earlier-update exposure rules, matched inventory, staged capacity/pilot/confirmation, evaluation and paired inference; feasibility/owner review and actual corpus, trainer, scorer and compute remain pending. Next P7 consolidation and implementation handoff.

## Reproducibility target

A future agent should be able to regenerate a versioned corpus, reproduce its curriculum schedules, audit provenance and prerequisite coverage, execute matched training experiments, and interpret results without relying on undocumented decisions or this chat.

No training corpus, production implementation, actual assessment items or empirical result is included; isolated fixtures are not material for learning or evaluation. The small planning linter checks existing design records only.

### Offline engineering follow-up

See the [G0 runbook and evidence](engineering/G0.md) for the checkout-based CLI,
fixture ledger, CPU smoke and pending independent review. The planning status
above describes the 0.10.0 baseline. No live adapter or later gate is enabled.
