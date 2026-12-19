# Feasibility plan and next gate

## Planning inventory

All 411 material requirements and 1,243 slots have deterministic discovery/authoring preferences. 15 collection-level candidates: nine core screening candidates, two data/reference review candidates, and four separate license-pool candidates. Zero exact items acquired or approved. Every contextual row has at least two candidate collection families; they are search leads only, not evidence of independent eligible works. The original work could occur in more than one collection. Initial pathway preference counts: 372 authentic educational (of which 200 may instead be authentic general), 283 original authored, 588 programmatic. This is an ordering of allowed search/authoring options, not a guaranteed realized ratio. All 200 contextual slots are authentic-only; other actual origins depend on candidate yield and validation. Estimated original budget 233,305 tokens unchanged; tokenizer, extraction yield, length and real costs remain unknown.

## First authorized feasibility batch (proposal)

Before production, test a stratified set of 12 units across all grade bands and both capstone threads:
- unit.pilot.g00.language (very early short reader)
- unit.pilot.g01.science (early observational text)
- unit.pilot.g02.society (resource/context)
- unit.pilot.g03.math (quantitative educational prose)
- unit.pilot.g04.science (water-cycle sequence)
- unit.pilot.g05.society (resource economics)
- unit.pilot.g06.reasoning (conditional procedure)
- unit.pilot.g07.math (rates/linear relations)
- unit.pilot.g08.science (network/reservoirs)
- unit.pilot.g10.society (allocation policy)
- unit.pilot.g12.reasoning_transport and unit.pilot.g12.reasoning_water (technical evidence)

For each, attempt its four contextual slots and screen one direct instruction row, using two initial distinct collection families and actual item rights checks (48 contextual slots plus 12 direct rows screened, not necessarily filled). Sample additional formal/authored validation fixture requirements only after P4 contracts and approvals, not by improvisation during source feasibility. Start with metadata and rights; only retrieve authorized passages on owner approval. Check that candidate work families are independent, not just collection names. Record actual target length and source-specific processing issues (e.g. archive OCR). Keep separate source/assessment ownership and a discovery log; do not expose prospective withheld assessments.

Provisional feasibility targets for this sample, to be reviewed before execution:
- 100% acquired items have complete rights/access records and traceable selection/decision.
- 100% proposed accepted passages meet hard gates and match rubric; zero restricted pool leaks.
- At least 36/48 authentic contextual slots have qualifying candidates within initial budget; at least 9/12 sampled units have candidates from two independent work/source families. These are diagnostic expansion triggers, not permission to fill remaining slots with synthetic prose.
- Measure usable tokens per retrieval, quality/rights rejection rates, retrieval and reviewer time, source/genre balance, length fit and costs with denominators and stratification. Avoid extrapolating a single archive's yield to the entire curriculum. Report confidence limits only where sampling warrants them.
- If yield falls below target, investigate rights vs fit vs access vs length. Add compatible sources, refine the brief, or propose explicit ledger revisions; never silently redefine authentic. Require all final mandatory slots resolved (or owner-approved revised ledger) before material production can be declared complete.

The full pilot is not meant to be a competitive general-purpose LM corpus; its small size and bounded scope are appropriate for testing acquisition, coverage and controlled learning design, not sufficient evidence about large model pretraining. Scale only through approved additional independent works, varied tasks and broader competencies.

## P3 acceptance and subsequent tasks

P3 design artifact checks:
- catalog has edition-specific candidates and restricted separation;
- item schema encodes evidence/decisions and action matrix;
- matching plan retains exact requirement ledger; no contextual substitution;
- deterministic matcher and negative validation fixtures;
- retrieval, provenance, review, failure and feasibility procedure specified.

P3 operational gate remains open until feasibility, release intent, jurisdiction and owner authorization are resolved. P4 may proceed in design only: design document schema, generation contract, controlled world truth/reveal manifests, extraction/generation and independent verification, QA rubric and production pipeline. P5 independently designs held-out assessments and split families. P6 freezes tokenizer, model sizes and training protocol. I2/I3 then implement acquisition adapters and production on authorized inputs. No scraping, content generation, or training spend authorized by this document.

Commands (offline, Python 3 and jsonschema):
```
python scripts/build_acquisition_match_plan.py
python scripts/validate_acquisition_plan.py --self-test
python scripts/validate_pilot_plan.py --self-test
```
The validator verifies shape/consistency of a planning artifact, never actual legal permission, passage quality, grade fit, factual accuracy or independent-work lineage.
