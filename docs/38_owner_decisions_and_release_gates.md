# P7 — Owner decisions and release gates

**Current state: review-ready design candidate.** P0–P6 planning deliverables exist; P7 consolidation is available for owner review. P8 specifies bounded operational approvals and a kickoff prompt (docs/39–42); neither fixture envelopes nor the prompt file authorize work. Only verified owner submission authorizes the described G0 offline engineering scope; actual G0 work evidence still required. No live operational gate is passed. Publishing this draft to the project repository is the only external publication within the current scope.

Every operational gate requires a versioned evidence bundle and explicit owner authorization recording scope, responsible reviewer, approved cost ceiling, allowed external actions, artifact versions/digests, date and expiration or revocation. No fixture, schema status string, test pass, earlier approval or agent claim substitutes for that record. No credentials or private evidence in public Git.

| Gate | Decision required | Evidence before progression |
|---|---|---|
| G0 design and I00 | Accept or revise the bounded pilot, research objective and design governance; authorize offline engineering and isolated fixture-only infrastructure/CPU checks (I00–I04 excluding external source inspection). | Review 35–38; record decisions or deferred items and limitations. |
| G1 feasibility | Authorize bounded source metadata inspection, intended jurisdictions, allowed actions/license/risks, release intent and limits; nominate educational/rights reviewers. | I00, I01 review underway/complete as applicable; I02 written sample protocol and source policy; no bulk acquisition. |
| G2 protected engineering and content preflight | Approve protected locations, roles, generator/provider terms, calibration & limited content scope/cost. | I03/I04 evidence, I01 and I02 disposition, known-answer calibration protocol. |
| G3 corpus/assessment production | Authorize full slice production and separately protected assessment creation. | I05/I06 reviewer calibration, source feasibility, method/quality and workload evidence; version any amended scope. |
| G4 freeze and development | Approve exact train and protected splits, independent audits and scoped real inventory dry-run/smoke; set GPU budget and dev-only protocol. | I07/I08 immutable manifests and attestations before I09; I09 must pass and owner approve realized configuration before I10; no final access by trainers. |
| G5 confirmation | Approve preregistered protocol, precision plan, fresh seeds and costs; allow final evaluation by isolated evaluator only. | I10/I11 dev results, final seal integrity, analysis frozen, full run schedule feasibility. |
| G6 release/extension | Determine permitted release artifacts, licensing and repository/dataset/model scope; authorize separate mechanistic experiments. | I12 and I13 review-only security/rights audits, deviations, report, limitations; no leaked answer keys or restricted works. |

Owner decisions outstanding:

- Pilot: accept bounded 78 competencies and scope coverage as review baseline, not complete K–12; appoint independent semantic reviewers or reduce scope via explicit version.
- Data: intended training and redistribution actions, source rights criteria and applicable jurisdiction, handling copyright uncertainty, artifact release license and side constraints. Publicly readable does not mean permitted. Record evidence before acquisition.
- Staff and compute: independent subject/reviewer/grader roles; private store access; providers, budgets and acceptable human workload. Until G1/G2, no external source queries or content production; until G4 no real GPU training. Initial approved dollars and GPU hours remain zero.
- Experimental validity: approve after dev capacity/power/practical-effect calibration; keep confirmatory endpoint and final set sealed, no adaptive final. If pairs/cost/precision not feasible, label exploratory or revise before confirmatory lock.
- Publication: source-specific dataset rights, public metadata redaction (including private fingerprints), code terms, model and results release independently approved. Reproducible instructions can be public even where source text is restricted; no automatic model-release clearance.

A change in artifact scope, rights, corpus version, dependencies, or budget requires explicit reauthorization for affected gates. The audit registry and work plan are not themselves authorization records.
