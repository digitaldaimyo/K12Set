# 29 — Assessment acceptance and next gate

P5 creates proposed evaluation specifications, family reservation budgets, private item/key contracts, split/isolation design, metric definitions and isolated plumbing fixture; it does not produce evaluation material. Assessments not included in 1,243 training slots or 233,305 estimated training tokens. 
   
## 1. Implementation milestones

| Stage | Evidence required |
|---|---|
| A0 public planning | 78 competency plans bound exactly, selected diagnostics and sentinel, separate partitions, no hidden content |
| A1 protected setup | Separate storage and authorized custodians, scoped access; no training author reads dev/final; fixtures excluded, audit logs |
| A2 independent family allocation | Actual lineage graph and hard-component ownership; two independent family reservations per stratum; no hidden seeds in repo |
| A3 construct & validate | Private items + independent keys, prompt/answer hash binding; role/difficulty/task fit, all correct alternatives, scorer regression cases, item rights |
| A4 protected audit | Cross-partition document/prompt/solution/source/template/world scan, held-out family disjointness, unresolved flags zero, redacted remediation |
| A5 calibration | Blinded dev-only scorer agreement, shortcut diagnostics, floor/ceiling and length cost; refine before final freeze; record deviations and repeat audit |
| A6 freeze | Authorized dev and final manifests, scoring and decoder configs, corpus/split digest, audit and rights approval, access log; no test-driven selection |
| A7 P6 integration | Verified inference-only checkpoint evaluation, matched compute/exposure join, fixed primary endpoints, sealed final evaluation and seed/aggregate reports |

A1–A7 are future operational tasks. Actual private family keys are never public planning IDs. Use authorization for retrieval/facts and hosted scoring; no third-party benchmark content assumed eligible. If source availability or desired transfer shift impossible, log gap, propose separate approved design revision, never silently reduce endpoint coverage, accept shared source, or leak held-out data. If test insufficient for small capacity model (floor) or too easy (ceiling), diagnose dev only, change future design/confirmation; do not delete final items based on performance. Main direct/near endpoints require complete approved 78-competency coverage and exact frozen score rules, actual family counts and per-item QA. Supplemental diagnostic deficits reported separately and cannot masquerade as complete. 
   
## 2. Design assets and checks

`curriculum/assessment/assessment_reservation_plan.json`: reproducibly derived from P2's assessment plans and role/route requirements; includes public descriptions and numerical targets, no real item or family identities. `assessment_policy.json`: provisional partition/score/telemetry policy, sentinel selections, audit thresholds. Schema drafts for private assessment item, answer record, family partition manifest and evaluation event. 
   
Public `curriculum/fixtures/assessment/fixture.json` contains only synthetic, engineering-only examples. Fixture validates exact answer binding and enumerated answer parsing, basic family key intersection and transitive split graph, fixture exclusion, loader allowlist and prompt/answer separation. Never treat fixture as train/dev/final. Validator is a planning linter, not rights certification, semantic similarity detector or real scorer evaluation. Negative tests intentionally mutate records or synthetic ownership; no real assessments included. Run all four planning validators and inspect failures:
   
```
python scripts/build_assessment_plan.py
python scripts/build_assessment_fixture.py
python scripts/validate_assessment_plan.py --self-test
python scripts/validate_production_plan.py --self-test
python scripts/validate_acquisition_plan.py --self-test
python scripts/validate_pilot_plan.py --self-test
```
   
Next P6 locks training and experimental protocols (model architecture, sizes, tokenizer, packing, schedule algorithms, occurrence and exposure audit, seed/compute budget, statistics, checkpoint cadence and evaluation integration); P7 consolidates frozen decisions and explicit implementation task acceptance. No production acquisition, benchmark generation, training, or paid evaluation authorized by this design draft.
