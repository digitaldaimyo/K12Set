# Source-to-unit matching and authentic/generation decision policy

A requirement is the unit of planning, not the source. The v0.4 ledger is preserved: 50 units, 411 material requirements, 1,243 proposed slots, 233,305 estimated tokens. Each row keeps its original slot count, pathway restrictions, token envelope and competency contract. The P3 matching plan adds acquisition preferences and candidate discovery sources, without creating documents or changing competency definitions.

## 1. Document classes and labels

| Kind | Meaning |
|---|---|
| authentic_educational | Preexisting, human-authored instructional artifact or faithful excerpt; verify origin, not simply a webpage that looks educational |
| authentic_general | Preexisting human-authored narrative, record, report or other natural-language artifact; factual or fictional status explicit |
| original_authored | Newly written pedagogical text; separately distinguish human / AI-assisted / AI-generated; no specific source expression reused |
| programmatic | Reproducible generator yields a task, derivation or scenario from explicit rules; language realization recorded separately |
| adaptation | Transformation of particular authentic material, with source inheritance and change markings; not a faithful authentic passage and not a new independent original. Requires explicit row-compatible policy before use, not an automatic sixth pathway |

Extraction, format normalization and conservative OCR repair preserving meaning do not convert a passage to synthetic text. Adding an authored introduction, commentary, explanation or answer creates a separate segment or mixed document with segment provenance. For this pilot, adapted content cannot fill the authentic-only contextual slots; mixed records are not counted as wholly authentic. Source references checked for facts do not make generated prose authentic. Generated text does not become authentic by human review.

## 2. Decision table

| Role | Default strategy | When to select alternate |
|---|---|---|
| direct instruction | Authentic educational explanation first, then original authored | Original when exact contract, stage, independent route or clarity cannot be sourced within budget |
| worked application | Programmatic first where formal/hybrid oracle applies and row permits it; otherwise original authored | Authentic educational if complete, aligned, eligible and role allows it; do not detach question from reasoning |
| controlled application | Programmatic or original authored per existing row preference | Only within registered truth/reveal environment, with appropriate check; P4 dependency blocks materialization |
| contextual reading | Authentic (educational or general) only | Try other core candidate source families, then report an unresolved gap; no synthetic fallback |
| reinforcement | Programmatic for formal/hybrid or original authored | Use authentic educational if row allows and contains actual requested recall/use |
| integration | Programmatic for compositional formal cases or original authored | Authentic only if row permits and supports coherent combined requirements |

Per-row pathway list is authoritative. If a role has no allowed candidate, raise a planning exception. Do not lower required route diversity, target scope, or authenticity commitments simply because materials are unavailable. A formal task still needs independent correctness checks even if sourced. A generated high-quality text still has lower evidence of natural-authorship distribution.

## 3. Matching procedure

Hard reject: item/part not approved for applicable actions; unauthorized method; wrong pathway/role; insufficient information; not stage appropriate; out-of-scope prerequisite demand; incorrect or uncontextualized statements; missing needed artifact; evaluation overlap; violation of safety/privacy policy. Grade ranges in source catalog are candidate search hints, not validated grades. Grade assignment is based on actual language and conceptual demands (vocabulary/syntax, abstraction, operations, needed context). Earlier competencies can be used for review; incidental concepts may appear but cannot be counted as instruction or mastery. Avoid both artificial baby talk and unexplained advanced content.

After hard gates, reviewers score 0 absent/unsuitable, 1 partial, 2 strong for each:
- explicit competency evidence (for contextual rows, meaningful use/mention rather than direct teaching);
- fit to role and depth;
- stage/readability fit;
- completeness and coherent length;
- contextual relevance and novelty;
- provenance clarity and source/genre diversity contribution.
Provisional acceptance: first four dimensions must score 2; context and diversity at least 1, total >=10/12, with rationale and passage spans. Scores assist prioritization, not substitute for hard gates. For formal tasks independent oracle must pass. When multiple candidates tie, prefer independent source family, underrepresented genre, sufficient rather than unnecessarily excessive length, then deterministic document ID. A passage may be accepted as contextual reading without claiming the learner has demonstrated the competency. If suitable authentic material only touches the theme and never actually uses/mentions a relevant concept, reject it for that row.

Assignment is one-to-one slot-wise, many-to-many evidence-wise. Reserve route-specific slots in requirement order, cover each mandatory route variant, then choose candidates maximizing contextual diversity under token bounds. Source family diversity target for each four-slot authentic set: at least 2 independent families, with exceptions logged as gaps requiring approval rather than hidden relaxation. No identical excerpt reused to fill two slots. Identical accepted document inventory across all schedule conditions. Document choice should not depend on schedule or later model outcomes.

## 4. When to stop searching and generate

An acquisition agent follows deterministic decision order:
1. Read row and determine hard pathway/coverage restrictions, role and validation.
2. If authentic-only, perform bounded search over suitable core candidates; if no passing item, record gap and escalate. Never generate replacement.
3. If controlled/programmatic-first and oracle/truth contracts permit, construct directly; authentic material adds no necessary value in precision-controlled trials.
4. If authentic-first and both pathways allowed, search first within budget. If candidate clearly meets requirements, acquire/assign after approval. If insufficient, document failed search and use original authoring only if row permits; if partially filled, record slot-by-slot origin.
5. If original-first, author from competency contract, reference verified facts where needed. Source authentic variants only when their genuine language, genre or context adds evidence and row allows.
6. If source could be adapted instead, review adaptation rights and propose an explicit policy/ledger change if necessary. Do not disguise adaptation as original authoring.
7. Revalidate all generated passages independently. If no independently verifiable construction exists, leave gap rather than use unreviewed generation.

Generation brief includes contract ID/revision, expected operation, input assumptions, forbidden advanced shortcuts, target stage, role, allowed context, expected document length, route, validation evidence, source facts, and disallowed assessment material. Generator seed/model/checkpoint/provider, temperature, exact prompt/template version, output hash, transformations and reviewer recorded. Verify provider and author rights for training/redistribution. Separate authoring and checking; language-model review alone is not proof of correctness. Avoid stereotyped uniform prose, names-only variation, repetitive templates, and systematic difficulty cues. Include diverse legitimate genres and problem surface forms, with an observable variety report.

## 5. Material inventory and experiment controls

Do not treat authenticity as a binary property of topic or source quality. Report realized token and document shares by actual pathway, human/AI authorship, source family, grade, role, domain and provenance class; report independent work and template families as well. Hold content, tokenizer, exposure quota, compute and split constant in schedule comparisons. Source mix should not be changed for one schedule. Later independent factorial source-composition ablations may test authentic vs constructed proportions on controlled matched inventories but are not part of the primary comparison and should not be conflated with curriculum effects.
