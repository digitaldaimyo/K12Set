# 15 — Pilot material budget and validation report

**Status:** Revision 0.4.0 planning estimates and structural audit. Not an empirical curriculum result.

The machine-readable totals are derived from the instructional unit plan in `curriculum/pilot/material_budget_summary.json`. Assessment family plans contain no test items; assessment corpus is excluded from training estimates. Each count is a prospective document slot with a primary requirement; repeated occurrences at training time are not included here. The estimates predate frozen tokenization.

- Selected competencies: **78**.
- Instructional units: **50**.
- Material requirement rows: **411**.
- Reserved independent assessment-family plans: **78**.
- Prospective document slots: **1,243**.
- Target estimated corpus length: **233,305 tokens**, estimated envelope 132,470–374,230.

## Material budget by role

| Role | Slots | Min estimate | Target | Max estimate |
|---|---:|---:|---:|---:|
| Contextual Reading | 200 | 24,400 | 46,340 | 74,080 |
| Controlled Application | 156 | 14,130 | 24,090 | 38,460 |
| Direct Instruction | 172 | 19,290 | 34,410 | 55,660 |
| Integration | 51 | 9,285 | 17,595 | 29,100 |
| Reinforcement | 224 | 25,270 | 42,550 | 67,880 |
| Worked Application | 440 | 40,095 | 68,320 | 109,050 |
| **Total** | **1,243** | **132,470** | **233,305** | **374,230** |

## Material budget by grade

| Grade | Competencies | Units | Document slots | Target tokens |
|---|---:|---:|---:|---:|
| K | 5 | 4 | 63 | 5,015 |
| 1 | 6 | 5 | 80 | 8,720 |
| 2 | 10 | 5 | 138 | 13,930 |
| 3 | 7 | 4 | 96 | 12,730 |
| 4 | 9 | 5 | 134 | 17,840 |
| 5 | 6 | 4 | 95 | 15,870 |
| 6 | 6 | 4 | 91 | 15,270 |
| 7 | 7 | 3 | 107 | 22,020 |
| 8 | 6 | 4 | 104 | 22,580 |
| 9 | 5 | 4 | 95 | 25,775 |
| 10 | 5 | 4 | 100 | 27,625 |
| 11 | 4 | 2 | 80 | 25,920 |
| 12 | 2 | 2 | 60 | 20,010 |

These are not fixed token caps by grade or guaranteed corpus sizes. The estimated target sits within the provisional 0.1–0.5M-token vertical-slice envelope. Authentic reading accounts for 200 slots (~20% of estimated target tokens); source selection for direct/worked roles may add authentic content. No pathway proportions are guaranteed until actual material is approved. Counts and lengths must be revisited based on available rights-cleared content and QA burden.

## Structural validation

Run from the repository root with Python 3.10+ and the jsonschema package:

```bash
python -m pip install jsonschema
python scripts/validate_pilot_plan.py --self-test
```

The check performed on this version verified registry and unit schemas, stable seed IDs and revision consistency, references, grade order and structural DAG, separation of hard and supporting links, explicit scope/traceability, one introduction unit per competency, complete target-role requirements and review rows, alternative route coverage, independent assessment-plan references, conservative prior-instruction witness, and all unit/role/grade budget rollups. Every one of 76 pre-capstone competencies has later explicit review. Seven negative fixtures (missing source, structural self-cycle, budget mismatch, missing direct row, invalid witness, omitted alternative route, inconsistent scope status) were rejected.

The script is a small design linter to preserve these checks during revision, not the future document or trainer validation pipeline. It cannot tell whether instructional material is educationally sufficient, whether a structural edge is a valid research hypothesis, whether source rights allow reuse, whether an assessment is independent of generated text, or whether a model learns anything.

## Remaining P2/P3 acceptance work

- Owner/subject review of registry task boundaries and pedagogical links; revise any questionable edges before freezing.
- Review topic-only anchors and deferred cells; confirm the pilot is acceptable as a bounded slice rather than a complete schooling corpus.
- P3: candidate eligible sources by unit/role, rights evidence and coverage cost estimation.
- P4: controlled-world truth/reveal manifest, generator contracts, actual document/slot schema, independent verification, QA and diversity policy.
- P5: generate separate assessment families with validity, scoring and leakage checks; no final item is included here.
- P6: freeze tokenizer/serialization, occurrence inventory and schedule algorithms; verify actual exposure equality and content boundaries.

No corpus or model training has started.
