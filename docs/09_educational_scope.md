# 09 — Educational scope and progression policy

**Status:** Proposed P2 specification, revision 0.3.0. This document fixes a planning direction, not a standards-compliance claim or a finished competency inventory.

## 1. Purpose of the scope

The curriculum must do two things at once: supply broad useful linguistic and factual knowledge, and deliberately construct sequences of competencies whose earlier components are reused later. A narrow mathematical dependency benchmark would not adequately represent language-model education; a diffuse encyclopedia sorted by reading level would not adequately test hierarchical learning.

We therefore organize a common K–12-inspired core of real-world knowledge and skills, plus controlled educational environments and bounded extensions. The five domains introduced in the ontology remain primary reporting and authoring categories. The initial corpus is English text-only, designed for an autoregressive model from scratch; those scope choices remain provisional pending final project review.

The accompanying grade blueprint defines 65 grade-domain scope cells, representative outcomes, review material and 13 integration scenarios. These are authoring targets, not 65 atomic competencies. P2's remaining inventory work converts selected outcomes into explicit P1-schema records with task contracts and dependencies, then fills gaps using the expansion rules below.

## 2. Domain breadth

The following scope families are planned groupings (not yet stable registry IDs). Their contents span the grades and must not be taught as isolated courses.

| Domain | Planned families | Coverage rationale |
|---|---|---|
| Language and communication | Vocabulary and word structure; syntax/conventions; reading comprehension; narrative and literature; explanation and technical literacy; argument and source synthesis; creative expression | Enables textual access to all other fields; supports authentic varied language and expressive ability |
| Mathematics and quantitative reasoning | Number and operations; proportionality and rational numbers; geometry and measurement; algebra and functions; data and probability; modeling and uncertainty | Supplies reusable formal operations and representations for science, computation and social decisions |
| Natural sciences | Matter and chemistry; energy, force and motion; life and heredity; ecosystems and evolution; Earth, water, atmosphere and space; evidence and investigation | Factual and mechanistic world knowledge developed from observation to systems and models |
| Social sciences and human systems | Place and geography; timelines and history; culture and arts; communities and institutions; governance and civic reasoning; resources, economy and technology; evidence in human systems | Familiarity with diverse human experiences, historical change, social institutions and trade-offs |
| Logic, problem-solving and synthesis | Categories and relations; symbolic rules and inference; procedures and algorithms; data representations and computation; systems, constraints and optimization; design and research | Transferable formal and analytical capabilities; interdisciplinary composition and controlled tasks |

Computing is an explicit longitudinal capability family, not an optional collection of late code exercises. Literature, art and culture are substantive knowledge and reading contexts shared principally by language and human systems, not afterthoughts. Teach textual descriptions of visual forms, music vocabulary and cultural artifacts rather than claim sensory/hands-on knowledge. Human biology, everyday safety and health literacy may appear as age-stage-appropriate factual education; avoid diagnosis or personalized advice. No motor, visual, audio or social participation competencies are claimed from text-only tasks.

## 3. Common core versus extensions

### Common core

Every level should expose the model to all five domains. All domains through grade 12 are cumulative; no track exclusively replaces another subject strand. A larger/full version can support specialization experiments, but not by accidentally omitting prerequisite or linguistic coverage from the main corpus.

Core consists of:
- **Declarative knowledge:** facts, terminology, entities, concepts and representations needed to interpret real educational text.
- **Procedural and relational competence:** mathematical operations, rule following, evidence relationships and other reusable capabilities.
- **Meaningful authentic reading:** fiction, informational texts, dialogue, literature, historical and scientific materials, including stories not engineered exclusively around assessed objectives.
- **Integration and review:** contexts that use earlier competencies together, including some cross-strand scenarios at every stage.

### Bounded extensions

Extensions deepen or diversify a core topic without becoming hidden prerequisites for nominally core outcomes. Examples: more regional histories or languages in translation; advanced literature genres; extended geometric proofs, formal calculus, combinatorics or linear algebra; advanced organic chemistry, astronomy or genetics; database design; longer programming projects. A particular extension may be promoted to core after review. Mark extensions, track their coverage and keep their dependence relationships explicit.

Primary experiment conditions still use the same content inventory, including any extensions selected for that snapshot. Extension selection is a corpus-design variable, not a scheduling advantage for one condition.

## 4. Stage bands

| Band | Educational emphasis | Expected shift |
|---|---|---|
| K–2: foundations | Recognition, words, quantities, simple statements, categories and temporal/spatial relations | From named examples to short relations and instructions |
| 3–5: structured application | Paragraphs, computation, measurement, cycles, geography, processes and contextual explanations | From isolated facts/operations to coherent procedures and elementary systems |
| 6–8: abstraction and models | Algebraic symbols, ratios, evidence, causes, mechanisms, historical comparison and algorithms | From concrete examples to rules, representations and predictions |
| 9–10: discipline and analysis | Formal mathematical/scientific systems, complex sources, data, probability, chemistry, biology and institutions | From general models to discipline-specific methods and justified analysis |
| 11–12: synthesis | Physics, uncertainty, modeling, advanced literature and argument, economics, design and research | Integrate multiple sources, disciplines and independently learned capabilities |

These are educational ordering choices, not empirical claims about a model's developmental stages. Text difficulty, exposure density, reading complexity, task complexity and grade must remain distinct fields. Familiar material can be revisited in increasingly complex language. Avoid unnatural vocabulary exclusion that distorts language acquisition.

## 5. World knowledge policy

Retain meaningful factual knowledge; the corpus is not exclusively a collection of tasks. Early readers introduce concrete people, objects, places, animals, events and relations. Later texts explain broader systems and formal relationships.

Geography/history should include geographically diverse examples and timelines, agriculture and early civilizations, migration and trade, scientific and technological change, political/economic institutions, industrialization and modern global interdependence. Avoid presenting one national narrative as the entire world, or inventing a uniform linear story of progress. A US civics/history strand is one useful detailed case alongside other regions and institutions. Include primary sources and distinguish claim, interpretation, uncertainty and context. Later inquiry tasks can compare accounts with different perspectives without teaching unsupported claims as equally valid. Use specific sources and dates for fact-sensitive material; freeze time-sensitive facts/version metadata.

Literature should include authentic public-domain or permitted readings and original varied stories, poetry, drama, essays, informational genres and technical communication. Cultural and artistic material should be selected for meaningful variety, not merely famous-name lists. Factual trivia may contribute broad language and cultural familiarity without needing a graph node for every item.

Scientific coverage includes observations, classification, mechanisms, models, and uncertainty. Use textual tables, explicit coordinate/shape descriptions, reproducible equations and stated observations. If a source depends on inaccessible diagrams or experiments, either represent the needed information faithfully in text (if authorized) or exclude it for the text-only corpus.

## 6. Textual development and authenticity

Language is foundational infrastructure throughout the curriculum. Teach grammar and vocabulary contextually as well as explicitly; offer informative content at all stages. K–2 texts should often use complete, natural short sentences with familiar referents, not isolated word lists alone. Later levels progressively expand discourse length, vocabulary variety, implicit references, clause complexity, figurative language, multi-source reading, formal notation and technical writing.

Do not imply a tokenizer has reproduced human phonological development. Meaningful text-only foundational capabilities include word/symbol association in context, spelling patterns visible in text, sentence relations, referent resolution and identifying stated quantities/properties. Avoid oral pronunciation, handwriting or visual perception comparisons.

Authentic reading is not required to have one assessed objective per document. Tag it as contextual/enrichment with its substantive concept exposures and stage suitability; record direct instruction if present. It still needs provenance, rights review, quality checks, and assessment leakage audits. Do not let authentic narrative become a loophole to leak withheld facts or answers. Keep the language register varied across grades and formats to avoid identifying grade from a single synthetic style.

## 7. Cross-grade threads and capstones

A thread is a planned sequence/subgraph of educational developments across multiple levels, not a structural dependency itself. A thread should include genuinely reusable concepts and capabilities, varied examples, independent branches, and convergence. The competency registry specifies precise structural requirements and pedagogical supports; thread associations guide material acquisition.

At early grades integration means a simple story/problem that combines two or more familiar capabilities in text. Later projects require computation, interpretation, investigation, communication or decisions under constraints. Capstones must be bounded enough to evaluate and should have separate component and joint scores; they must not merely ask for lengthy open-ended essays.

The 13 representative integration scenarios in the blueprint are not test items. Full instructional and held-out assessment families will be designed independently. Upper-level capstone categories include water/resource systems, ecosystem/food decisions, energy/transport design, evidence-based public decisions, and computational modeling.

## 8. Controlled environments

Maintain controlled material alongside authentic real-world content. Prefer at least one small world with a frozen truth store representing a community, terrain, resources, transport, weather-like rules, inventories and documented events. It shares teachable operations with the real curriculum while using novel fictional names, parameters and explicit simulated rules. The model need not know real-world exceptions that do not apply to the world; world-specific deviations are clearly framed as fictional.

The point is to vary latent dependencies, factual reveal stages, parameter values and withheld combinations in a scientifically interpretable way. Do not treat unfamiliar world facts as knowable if not taught or logically inferable. Controlled environments must not replace authenticity, and their contributions must be reported separately.

## 9. Reference frameworks used as coverage checks

The proposal is original and not a verbatim adaptation of a national standard or a claim of formal compliance. Use these references for coverage and omissions cross-checking during inventory planning, with provenance and rights review before any content reuse:
- Common Core English Language Arts: https://corestandards.org/english-language-arts-standards/ — literacy across subject domains alongside literary and informational texts.
- Common Core Mathematics: https://corestandards.org/mathematics-standards/ — mathematical coherence across levels and both conceptual and procedural outcomes.
- NGSS: https://www.nextgenscience.org/resources/how-read-next-generation-science-standards — conceptual content, scientific practices and connections among scientific ideas considered together.
- C3 Framework: https://www.socialstudies.org/college-career-and-civic-life-c3 — geography, history, economics and civic inquiry as complementary domains.
- CSTA standards: https://csteachers.org/pk12standards/about/standards-faq/ — coherent computing progression covering data, algorithms and computing systems.

The grade placements are our proposals, informed by but not mapped one-to-one to these frameworks. Human developmental evidence does not establish optimal model training order. Confirming or refuting that premise is part of the research.

## 10. Expansion and review

The scope is represented by a versioned JSON blueprint with one cell per grade and domain, plus a human-readable generated sequence. Each cell records topic coverage, examples of observable outcomes and prior ideas to revisit. These are curriculum planning statements. Do not automatically turn every outcome into a competency or every review statement into a hard dependency.

Expand through the P1 competency ontology:
1. Identify a coherent family for the cell's content.
2. Split broad outcomes only at independently meaningful competency boundaries; reuse IDs if an existing contract suffices.
3. Create explicit conditions, evidence, exclusions and assessment plans for each new competency.
4. Distinguish declarative factual material from transferable capability. Assign concept references and use truth stores/source records for exact facts.
5. Propose structural requirement routes only for genuinely used constituent competencies; mark helpful prior instruction as support or review.
6. Specify units, document-type coverage and assessment-family assignments.
7. Audit every scope cell: covered by approved competencies/units, partially covered, intentionally excluded from selected snapshot, or deferred. No silent coverage.
8. Check the dependency graph, same-grade introduction order and capstone closure; review subject-matter and source evidence.

Corpus scale (previous provisional 15M tokens) is not proof that all core scope can be taught effectively. After the pilot, adjust scale or explicitly narrow selected scope rather than claim broad mastery based on thin coverage. Scope breadth, material sufficiency, and empirical mastery are three separate reporting dimensions.
