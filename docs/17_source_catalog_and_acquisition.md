# Candidate source catalog and acquisition workflow

**Revision:** 0.5.0 draft. Catalog is a discovery aid, not a whitelist. Publisher terms reviewed at planning level on 2026-12-17; actual items, access mechanisms and suitability require separate verification. No source bytes acquired.

## Source portfolio

Authentic texts supply natural language usage, genuine explanatory structure, original factual accounts and authentic genres. We need more than textbooks: early readers, instructions, public science communication, quantitative explanations, historical primary sources, and technical reports. Prefer existing educational text and naturally occurring useful excerpts, not bulk harvesting by domain. Sources have distinct strengths and weaknesses.

| Candidate | Candidate application | Rights/access caveat |
|---|---|---|
| StoryWeaver / Pratham Books | K–5 early literacy, everyday narratives and community/resource contexts | Verify specific text, translation and illustrations; use licensed text only |
| African Storybook | Early readers, community and varied cultural settings | Verify item license and creator/translator attribution; some NC |
| Illustrative Mathematics 2019–2021 | Grade-banded mathematical explanations and real-world quantitative contexts | Publisher identifies this edition as CC BY 4.0; verify access and individual components |
| Gutenberg | Historical literature, narrative, description, informational passages | Per-title edition and jurisdiction; official authorized harvest routes only, not normal site scraping |
| Library of Congress selected digitized books/local histories | Historical narrative, primary evidence and social context | Per-item rights; source metadata does not confer blanket rights; OCR review |
| National Archives | Government records, historical evidence, trade/resource and public policy records | Government-origin vs donated/third-party distinctions; personal data screening |
| USGS Water Science School | Water/science longitudinal thread, observations and technical context | Government-authored text, exclude third-party components; verify rights and age fit |
| NOAA education | Weather/water, evidence and natural-system explanations | NOAA-origin content vs partners; credit and mark edits |
| Carpentries | Secondary programming instructions, data analysis and procedural reasoning | Verify lesson-specific license, code vs prose, prerequisite depth |
| Census / World Bank data | Authentic quantities or aggregate evidence for newly authored or adapted exercises | Data-only review; terms, attribution and third-party restrictions; no individual data |
| OpenStax, Core Knowledge, IM v.360 2024, Wikibooks | Potential supplementary educational material | Separate NC/SA review, never default core candidates |

Candidate policy evidence and canonical discovery links are recorded in the JSON catalog. This list deliberately prefers sources with plausible open reuse routes, not sources presumed superior educationally. US-focused archives create geographic/linguistic bias; early reading collections provide some diversity but do not resolve it. Seek additional independently licensed, age-appropriate English material after feasibility testing. Avoid using one publisher's house style as the definition of a grade. Record language varieties, era, genre, country/setting (when supported), reading complexity and source family in realized corpus reports; never infer sensitive attributes. Fictional literary texts are authentic human artifacts but not factual reference material.

## Acquisition pipeline

1. Freeze a requirement ledger revision. Generate bounded source briefs from competency scope, role, stage, constraints, context and allowed pathway.
2. Search candidate catalogs/indexes and allowed external discovery sources using brief terms; inspect item metadata and applicable rights before retrieval of full content. Log queries, timestamps, candidate URLs and rejection reasons. No search-engine snippets as corpus text.
3. Review item eligibility per docs/16. Resolve license and access evidence; choose an authorized retrieval route. If unknown, quarantine and continue discovery.
4. Acquire authorized version using publisher download/API, permitted bulk snapshot, designated mirror/robot endpoint, or manual download/copy when expressly authorized. Never override access conditions. Prefer stable revision or accession. Configure throttling, retry/backoff, bounded requests, logging, MIME verification; stop on denial or unexpected terms. Do not send content to hosted vendors unless permitted for intended use.
5. Store SHA-256, access/rights decision revision, exact retrieval date and method. Preserve raw input only if authorized. Parse HTML main content, accessible EPUB/plain text, structured data or PDF; strip site chrome, unrelated ads, navigation and technical headers into separate metadata. OCR only when rights and method permit, with sampling and manual correction; track page coordinates and modified spans. Preserve equations, tables, captions needed for interpretation; reject unrecoverable layout. Plain-text representation must faithfully encode dependencies.
6. Build candidate coherent passage segments, typically at sentence/paragraph/section boundaries. Do not cut arbitrary token windows. Maintain referenced source span, attribution and document grouping. Keep exact transcription separate from normalization, correction, adaptation and generated commentary. If shortening changes meaning, reject or explicitly adapt with authorized rights.
7. Review stage fit, competency evidence, scope, safety, factual context, information sufficiency and duplication. Compare extracted passages against raw source and ensure the relevant information is contained in the document. Assign a row/slot only after passing this review; flag incidental exposures separately.
8. Record decisions, actual token count with frozen tokenizer when available, attribution and provenance; approved candidates wait for P4 document QC and split building. Unselected candidates and rejections do not enter corpus.

### Acquisition methods chosen by input type
- Publisher-provided downloadable files/API: prefer stable authorized snapshots; preserve item/version/metadata, use permitted access only.
- Public-domain archives: use official access routes and item accession; inspect edition and rights; e.g., Gutenberg robot policy, no scraping ordinary web pages.
- Web prose: manual preflight, access-allowed fetch only, reproducible selectors and content hash.
- Data tables: keep data provenance, date, units, aggregation and transformation; no individual records.
- Original authored: human or model-assisted authoring under approved terms, no copying source style/wording on demand; brief, author/run, reference claims, revision and validation.
- Programmatic: seeded scenario parameters, generator version/license, independent oracle and invariant checks; render verified state rather than ask a model to invent answers.

## Representation and deduplication

Record document, raw item, work, source family, and variant/generation family. Cluster exact duplicates (normalized hash), near duplicates (n-gram/shingle similarity plus review), shared original work, translations, adapted passages, and template siblings. Distinguish legitimate pedagogic variation from redundant surface rewrites. Same-family instances do not count as independent sources. Group at split time; cross-split leakage rules apply to passages, related templates, worked examples, and fictional world instances. Authentic assessment source selection must be separate from training selection, with disjoint work/near-duplicate families; benchmark designers hold out item identities and solutions. A single document may support multiple competencies but consumes exactly one primary requirement slot. Do not inflate token or exposure counts by multiple assignments.

## Budget/throughput

For the first feasibility sample only, time-box each row to up to 3 query/reformulation attempts and 2 candidate source families, ~15 minutes metadata search as a provisional review budget; rights/content review is measured separately and may exceed it. Log candidates screened, actionable rights yield, stage fit yield, actual usable tokens, minutes, source balance, failures and estimated effort. Expand search only by explicit approval. Do not fill gaps by weakening standards or hiding generated substitutions. Detailed sampling and acceptance are in docs/19.
