# 25 — Assessment architecture

**Version:** 0.7.0 draft, P5 design. No actual benchmark questions, solutions, held-out seeds, real split decisions or assessment approvals in public repo. All numbers below are proposed authoring budgets, not validated score thresholds or sample adequacy.

## 1. Measurement contract

Competency is the observable task contract from P1/P2 (outcome, conditions, evidence and exclusions). A probe is a versioned valid task instantiation; an assessment family is a set of probes sharing a task-generation mechanism, source work, parameter-structure, world instance or other leakage-relevant lineage. A public family reservation is a design request, not such a family, seed or question. Assessment measures performance under a given input, decoding and scoring protocol; it does not establish human-like understanding, mastery or causal mechanism. Different tasks within a family are not independent training replicates. Family diversity gives a richer test of competence than a large number of superficially changed siblings.

| Construct | Test design | Interpretation |
|---|---|---|
| direct | unseen in-scope inputs, familiar task intent, independent item family | task performance on unseen instances, not rote recall |
| near_transfer | same competency and permitted prior demands, changed genre/representation/labels/domain context | robustness to specified presentation shift |
| far_transfer | substantially novel context or representation, no explicit method cue where contract permits; all necessary givens and no new required competency | generalization to measured shift, not arbitrary harder task |
| composition | novel combination of constituent capabilities, independently checked constraints and joint result; no directly taught integrated answer/template | compositional performance, not simply average component accuracy |
| route_diagnostic | explicit requested valid alternative route; check result and method independently | strategy-specific evidence, not change to acceptance of unconstrained valid routes |
| calibration | matched answerable and unanswerable instances based on stated evidence; held-out secret facts not shown | evidence-sensitivity; report answerable accuracy and unjustified-answer/abstention behavior |
| retention | repeated frozen dev measurement at prespecified comparable opportunity/lag checkpoints | change in performance, not new content family |
| anticipation | repeated dev measurement before direct exposure with history of source/support/contextual exposures | emergent task performance, not proof of zero relevant instruction |
| disclosed_fact_recall (optional later) | explicit authorized facts from training, new query wording, independent unknown/nonexistent/insufficient controls, no answer text in prompt | target known information, intentional fact overlap; never counted as unseen-instance or transfer benchmark |

Knowledge recall is distinct from evidence extraction. If a prompt supplies the needed fact, it tests reading or application, not memorized knowledge. Recall diagnostic may be valuable for persistent-world experiments; defer item counts until actual truth/reveal and exposure histories exist. Do not deliberately share a training work/exercise/template with final direct/transfer items. If same fact is explicitly studied via new recall prompt, use isolated recall stratum with named intentional fact overlap exception, not cross-split work/instance reuse or another split's question. For world recall, predeclare separately authorized projection for read-only evaluator; no private state given to model. No automatic attribution to memorization from successful recall.

## 2. Coverage and scope

The 78 existing competency-family plans remain authoritative for task outcome, evidence, exclusions and base validation profile. Bind exact competency revision and unit ID. Keep assessment forms parallel in broad scope—not identical text or parameter variants of each other. P5 plans per competency 4 dev direct, 4 dev near, 8 final direct, 8 final near. Divide each stratum into two independent family reservations (2 dev or 4 final items per reservation). Two families are a minimum small-pilot diversity target, not enough to establish broad validity. Build more families before confirmation if needed. Do not interpret 8 items per competency as precise individual mastery estimates.

Integration targets: all 15 competencies with an explicit integration row; add distinct dev and final composition strata (4/8 items), test constituent components separately and joint criterion. Twelve selected far-transfer anchors span all five domains and four grade bands (K–2, 3–5, 6–8, 9–12), with 4/8 items per anchor and documented planned shifts. These shifts require semantic review; if shift introduces new competency or unstated factual assumption, revise or defer rather than count invalid item. Eight calibration anchors (4/8 balanced items) target clearly specified evidence/feasibility conditions; calibration companion probes may fall outside the direct contract, score them separately. Unanswerable variant must be truly underdetermined under prompt and declared context; do not punish alternate correct interpretations. Specific alternative routes in three existing worked rows: two named routes per group, 2/4 route-specific diagnostic items per route, two families split evenly; primary direct/near scores still accept any valid route. P5 item generation must independently validate that requested route is available under exact inputs, not just keyword use.

Budgets:
| Stratum | Dev items | Final items | Total |
|---|---:|---:|---:|
| Direct (78) | 312 | 624 | 936 |
| Near transfer (78) | 312 | 624 | 936 |
| Composition (15) | 60 | 120 | 180 |
| Far transfer (12) | 48 | 96 | 144 |
| Calibration (8) | 32 | 64 | 96 |
| Route diagnostic (6 routes) | 12 | 24 | 36 |
| Total | 776 | 1,552 | 2,328 |

Allocation derived by offline `scripts/build_assessment_plan.py`, no items. 788 family reservations (394 dev + 394 final); these are placeholders, not proof of real independence. The primary endpoint uses only direct; secondary near, composition, far, calibration/route metrics separately. Score by competency then macro average, not pooled item weighting favoring some competencies. Actual coverage and costs may require preregistered revision. No assessment content counted in training slot/token budget.

## 3. Roles and format

Public plan describes intent and boundaries, protected benchmark author sees competency contract and approved independent construction inputs, not private training generation logs or final other partition content except an isolated auditor. Dev and final item constructors use disjoint authorized families and RNG namespaces. Authorship and scorer are separate actions; formal answers computed by independent oracle, text rubric uses evidence and exclusions. Independent evaluator can read prompts, answer records and exact frozen model checkpoints. Prompt compiler gets learner-visible input only; answers/rubrics inaccessible to model and corpus author. No private item IDs or grade labels/provenance embedded in prompts. One explicit common task instruction wrapper per response format, fixed before confirmation, uniform across conditions. No few-shot answers or scaffolding unless declared separate identical diagnostic. Assessment language should not inadvertently repeat training renderer signatures or reveal expected answer/route. Prefer free response (short answer), structured exact result, lists/tables/procedures or bounded explanation as task demands; if choice probes used as secondary diagnostics, balance alternatives/positions, quantify chance, do not compare as equivalent free response. Keep original raw output + parsed result; no reprompt/repair on parse failure for primary endpoint.

## 4. Item schema and lifecycle

Private item records: stable ID/revision; artifact scope; reserved plan stratum + actual family ID, partition, competency revision(s)/primary, mode, prompt, prompt hash and format, required demands, novelty shift, exact givens, answer oracle ref (separate object), evidence/QA ref, provenance/rights/lineage, related work/template/semantic family/instance/state/nonpublic fact IDs, difficulty observations, paired calibration group if relevant. Answer record includes accepted alternatives/units/normalization/tolerances, rubric and expected result/negative policy, independent scorer ID/version and hash binding prompt/answer. Protected item may contain no references to actual hidden test items in public repo; even low-entropy answer hashes not published. Use P4 canonical Unicode encoding and revision invalidation. Freeze validated prompts/answer/scoring configs (digest private vault inventory) before confirmatory runs. Exact test family, item, prompt and key may not be included in public design artifacts, generation contexts, tokenizer input, training retrieval, production logs, model prompt except evaluation of that item, or optimizer targets. No held-out content in repo, tickets, CI artifacts or report.

Lifecycle: public reservation -> private family allocation -> candidate prompt & independent scorer -> item/answer validation -> cross-corpus protected contamination audit -> blind calibration (dev only) -> freeze per-partition manifest -> evaluation-only access -> report aggregate. Reject or quarantine on failure, not hidden substitutions. Actual splits/scorers remain provisional. See docs/26–29.
