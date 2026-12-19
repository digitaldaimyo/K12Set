# 02 — Corpus architecture

**Status:** Draft 0.6.0. P3 acquisition policy and matching are defined in docs/16–19; P4 contracts and QA in docs/20–24. Actual item permissions, source feasibility and production execution remain pending.

## 1. Requirements-driven material acquisition

Define a coverage requirement from the scope blueprint, selected competencies and instructional units before searching or generating content. Track broad scope coverage separately from targeted competency coverage, and record deliberate omissions from each corpus snapshot. A candidate grade-domain mapping does not certify coverage or mastery. See docs/09–12 for scope and selection, and docs/13–15 plus `curriculum/pilot/instructional_unit_plan.json` for the concrete proposed acquisition demand ledger with 1,243 document slots. The ledger is a plan, not the realized corpus. P3 must assess availability and rights; P4 must materialize and validate slots without silently modifying their role or coverage. The ledger must distinguish direct teaching, contextual exposure, worked demonstration, varied application, cumulative review, prerequisite reinforcement, and independent assessment. Record requested and approved counts and tokens separately, and track gaps by strand, source type, document family, difficulty and context.

A large volume of repetitive material is not adequate coverage. Requirements must consider diversity of representations, settings, authorship styles and examples.

Four complementary acquisition pathways:
1. **Authentic educational:** vetted educational publications, readers, explanatory and instructional texts.
2. **Authentic general reading:** literature, narrative, historical and scientific material appropriate to educational objectives.
3. **Original authored/generated:** structured generation from curriculum objectives and independently verified factual briefs, with style and content diversity.
4. **Programmatic:** reproducible formal exercises, simulations, logic and controlled-world material with verifiable ground truth.

Do not assume equal allocation at every grade or strand. Source diversity is important but may introduce difficulty, style or provenance confounds; record those attributes.

## 2. Source eligibility

The P3 catalog in `curriculum/acquisition/source_catalog.json` is the authoritative candidate collection list, with exact edition cues and evidence URLs. See docs/16–19 for per-item eligibility, rights action matrix, restricted pools, acquisition and matching rules. All catalog entries are unapproved.

Research-only access, redistributable text, adapted text, and downstream release permissions are distinct questions. Do not interpret an educational or open-access label as blanket permission. Use item-specific rights and applicable access terms; preserve required notices and attribution. Review rights for underlying text, translations, illustrations, third-party excerpts and edition where applicable. Do not infer model-weight licensing from a data license or vice versa.

Keep restrictive/noncommercial/share-alike materials in distinguishable source pools and release manifests. Prefer clear, reusable permissions for a prospective broadly shareable core; if a restricted pool is approved for particular research, ensure it remains separable. Quarantine uncertain items. Never collect private student information. Do not bypass access controls, download restrictions or stated access requirements.

## 3. Provenance ledger

Every source record MUST identify: stable source ID, version or edition, origin URL or original generator reference, author/organization where known, acquisition date, license/rights statement as observed, relevant evidence URL or document, scope of allowed use as assessed, attribution requirements, review status, content hash and file location.

Every transformed document MUST retain the source record(s), transformations, tool/model versions, generator configuration, seeds where available, and output hash. For fully original material, record authorship/generator provenance and validation references. For programmatic material, record the source code version, parameter configuration, seed, and truth computation. Factual reference sources used to validate generated text are distinct from sources copied or adapted.

Store raw assets separately from normalized content. Do not redistribute raw sources unless authorized. Maintain immutable approved corpus snapshots and manifests. Corrections become new versions, never silent replacements.

## 4. Canonical proposed document record

P4 supersedes the earlier conceptual example. See `schemas/production_document.schema.json`, docs/20, and `curriculum/fixtures/production/fixture.json` for a fully specified, isolated planning-only example. Canonical text, source and generator provenance, independently checked exposures/demands, slot and family identity, difficulty observations and QA are bound by exact revision and hashes. The fixture is forbidden in any training/assessment manifest; no real approvals yet.

Use external metadata for scheduling and evaluation. P1 distinguishes concept mentions from instructional exposure to observable competencies. A concept term does not fulfill a competency prerequisite; document/within-document exposure conventions will be specified at P2/P4. Baseline training serialization must not inject grade labels, prerequisite graphs, competency IDs, answers from held-out items or other hidden annotations. Normal document boundaries and pedagogical text are allowed. Match serialization across conditions. Compute actual token counts with the frozen tokenizer and document preprocessing configuration; do not conflate words, characters and tokens.

Logical split is assigned by a dedicated split manifest rather than trusting mutable per-document metadata. Record canonical family relationships across rewrites, variants, source chapters and generator templates.

## 5. Production workflow

1. Approve competency scope, coverage targets and assessment requirements.
2. Build reviewed source/generator registry and raw input manifest.
3. Acquire permissible sources, extract text, preserve context and provenance.
4. Author or generate material for unmet ledger requirements with approved instructions and factual references.
5. Normalize formatting, recover/represent essential formulas and tables where appropriate, reject unusable extraction (e.g., missing diagram dependencies).
6. Classify and validate material against competencies, grade, difficulty, diversity and rights.
7. Deduplicate exact and near duplicates; link intentional variants with family IDs rather than deleting educational recurrence indiscriminately.
8. Separately construct assessment families; enforce split constraints and contamination checks.
9. Audit coverage, dependency violations, leakage, rights, accuracy, style and distributions.
10. Freeze a content-addressed corpus version and manifest, including rejection and validation reports.

A future agent must be able to pause and resume production without losing lineage. Production should be incremental and auditable by unit; incomplete/rejected outputs cannot enter a released corpus.

## 6. Generation and verification strategy

Structured generation inputs: objectives and observable outcomes; prior instruction and material that should remain unintroduced; document format; complexity range; required concept connections; exclusions; factual brief; optional assigned style/context and minimum variation requirements.

Generation must not receive held-out questions, answers, withheld facts, private material, or future evaluation parameter sets. Generation prompts and outputs should be logged. Avoid overuse of one LLM, prompt template, tone or example family.

Checks:
- Formal domains: symbolic or exact solvers, independent implementation/test when practical, known invariants, procedural unit tests.
- Empirical/scientific/historical claims: trusted references, traceable evidence, units and consistency checks, sampled independent review; uncertain claims flagged.
- Language/pedagogy: clarity, age-stage appropriateness as defined for text, coherence, concept coverage and factual correctness; no sole reliance on self-assessment by author model.
- Authentic text: document completeness, OCR and extraction quality, instructional relevance, context preservation, rights.
- Controlled world: truth store consistency, reveal rules, graph trace and independent reference evaluator.

Define the QA policy and sampling confidence requirements at the acquisition/production gate. Do not claim every item correct solely because a validator passed.

## 7. Data split and family design

Holdouts are designed before full production. Split by semantic family, scenario/entity set, source section, template, or generative rule group as appropriate. Random row splitting alone is not adequate. Allow intended instructional examples of skills while withholding answers and test-specific configurations. Distinguish:
- in-distribution novel instances;
- unseen context or wording;
- withheld compositions of taught skills;
- controlled factual recall;
- derivation of known facts/rules in novel settings;
- genuinely unavailable information (for calibration; not counted as required correct knowledge).

Evaluation prompts must never be training inputs. Validation/dev sets may guide decisions; reserve final test families until planned analyses. Audit lexical and semantic overlap, templates, parameter sets, explicit mentions and inferred exposure routes. Near-duplicate detectors are flags for investigation, not proof of no leakage.

## 8. Scale and formats

Planning targets (not fixed):
- Vertical-slice pilot: approximately 0.1–0.5M training tokens across K–12 with several complete threads, representative formats and separate assessments. Sufficient for infrastructure testing, not necessarily meaningful ML effect estimates.
- Initial substantial corpus: approximately 15M tokens, with 6M authentic/educational, 6M original material and 3M programmatic material as provisional totals.
- Assessment datasets excluded from these totals.

Provisional storage direction: human-readable JSONL for small fixtures and manifests; efficient columnar storage when volume warrants; extracted text separately from original sources. Use immutable content IDs and deterministic transformations. Do not prescribe storage technology before considering practical size and reproducibility requirements.

## 9. Acceptance evidence for a corpus version

A released research snapshot must include curriculum version, source and rights manifest, document and split manifests, token statistics, coverage ledger, generation/extraction recipes, validator configuration and results, leakage checks, known exceptions, rejected-item counts, checksums, and data card.

No rights approval, QA acceptance threshold, or production corpus exists yet.
