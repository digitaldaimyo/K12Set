# Source registry and eligibility policy

**Revision:** 0.5.0 draft. **Gate:** P3 planning. No approval to collect or train.

## 1. Registry architecture

A source is not a document. Maintain separate immutable/versioned identifiers for:
- Source family: original publisher/creator or provenance lineage; mirrors, translations and editions of the same work do not become independent sources.
- Candidate collection/edition: discovery route, publisher, expected rights, language, catalog URL, candidate grade/domain and acquisition procedure. A catalog entry is not permission.
- Item: exact work, edition/revision and part(s), canonical URL/accession, authors, date, rights holder or documented rights basis, language, evidence and decision. The item may contain differently licensed components; authorize only specific parts.
- Acquisition event: method, retrieved time, canonical locator and revision, tool/version, response metadata, raw SHA-256 and access conditions; raw objects only retained as authorized.
- Extracted segment/document: item ID and raw hash, page/section/span selectors, transformation history, source family, item decision revision, attribution and document ID/hash. Generated documents instead link to generator/run, prompt/template/spec and reference or controlled-world IDs. Mixed documents retain all ancestors.
- Assignment: requirement-row ID, role, competency evidence, match review, slot ID. An attribution or keyword hit is not a competency determination.

The catalog lives at `curriculum/acquisition/source_catalog.json`; actual item registry starts empty at `curriculum/acquisition/source_item_registry.json`. The item schema is a planning contract, not an authorization service. Use UTC timestamps, exact URLs, content-addressed storage, append-only decision history and supersession; never overwrite an old decision. Approval requires independent evidence review, reviewer identity and date. Record who made each determination; automated classifiers may flag but never independently approve uncertain rights. One person may play multiple roles but the second review must be a separate action. Change an edition, terms, destination, data use or processing provider: reevaluate its impacted actions and invalidate stale approvals.

## 2. Conservative core rights policy (project policy, not legal opinion)

| Class | Proposed use |
|---|---|
| Demonstrably public domain in required jurisdictions; CC0 | Core screening, subject to access, other rights and item review |
| CC BY (exact version verified; default 4.0 for new sourcing) | Core screening; preserve attribution, source/license links, changes and notices |
| CC BY-SA or equivalent reciprocal terms | Separate restricted review pool; no default core mixing |
| NC (including NC-SA) | Separate noncommercial review pool; no default core mixing |
| ND, all-rights-reserved, ambiguous, conflicting, unknown, or only publicly viewable | Quarantine; no acquisition beyond authorized discovery/rights inspection, no core ingestion; require written clearance or exclude |
| Custom open licenses, government records, public data | Item- and jurisdiction-specific review; no presumption from a portal title |
| Original authored/generated/programmatic content | Separate provenance review: author authorization, provider terms, third-party inputs, output scrutiny, release terms. Not automatically PD. |

These classes are conservative engineering selection rules, not assertions that every use of an excluded license is unlawful or that every use of an allowed license is lawful. Public-domain status depends on jurisdiction and edition; government-hosted content may contain third-party works. CC terms are relevant where rights apply; attribution, adaptation, model output and redistribution questions are distinct. Never infer that a model inherits or escapes the source license. Do not rely on a disputed fair-use/text-data-mining theory for the permissive core. Obtain qualified review of material uncertainties before production training, hosted processing or public release, including applicable jurisdictions and chosen service terms. Do not assume research or nonprofit status establishes a noncommercial use.

### Action matrix, per item and per authorized part
Record decision for: automated retrieval; raw retention; local processing; hosted processing; extraction; adaptation; training; processed corpus redistribution; raw redistribution; model/checkpoint release. Status: allowed / conditional / denied / unknown / not_requested. Condition text must be satisfied before executing. Rights evidence and separate service-access evidence are mandatory. Record intended project jurisdiction(s), use context and recipients; no implicit global rights. Core inclusion requires affirmative authorized retrieval method (manual if authorized), retention long enough for reproducibility (or approved alternative), extraction, local processing, training and permission to redistribute the processed intended core corpus; hosted processing/adaptation only if used. Automated retrieval need not be approved for manually acquired items. Raw redistribution and model release are separate gates. A conditional decision is not affirmative until reviewer records satisfied conditions. If terms do not support intended actions, do not proceed or change destination to an approved separate pool. Do not release raw artifacts by default. Re-review model/checkpoint release at P6.

### Evidence
Record exact license/version URI, actual rights notice and location (section/page), evidence time, applicable edition/revision, rights holder/author, attribution text, exclusions, license obligations, source/service access policy URL, permissions and proof references. Preserve relevant dated evidence where lawful; otherwise record locator and evidence hash/description. Do not store third-party works merely to prove rights. Evaluate rights per translation, figure, table, image caption, embedded quotation and exercise answer key; extract only licensed content. Retain notices and change markings in a human-readable attribution manifest keyed to document hash. The manifest travels with releases; keep machine-readable document-to-attribution links. Mark adapted and excerpted content accurately. Track removal/revocation/takedown requests and affected descendants; freeze affected builds and regenerate replacement manifests, not silent edits.

## 3. Eligibility beyond licensing

Rights are necessary but not sufficient. Require stable identifiable version, retrievability or authorized local archival alternative, legible English text for this pilot, intact context and meaningful passage boundaries, age/stage suitability, factual integrity or clearly attributed historical/fictional claims, pedagogical fit, usable accessible text structure, no prohibited personal/sensitive data, and no benchmark/assessment leakage. Reject student records, private communications, unnecessary identifying data about minors, individual microdata, unlicensed translations or images, unsafe instructional content inappropriate for the target stage, propaganda presented as unqualified fact, corrupted OCR, missing visual dependencies and answer-only fragments. Historical perspectives may be educational when accurately contextualized, not quietly endorsed. Distinguish current facts from dated statistics. Health/safety/high-stakes claims require reliable contemporary verification; prefer benign bounded contexts for the pilot.

All candidate discovery is non-ingestion. Lifecycle: discovered -> rights_review -> rights_eligible or quarantined/rejected -> authorized acquisition -> extracted -> content_review -> approved_for_core or separate_pool/rejected -> frozen document manifest. A rights-eligible item does not automatically produce any approved document. Record negative decisions and reasons. Do not bypass paywalls, login, rate limits, access restrictions or explicit crawler rules. Respect robots and service rules independently of reuse permissions.

## 4. References vs incorporated text

An authorized factual reference supports fact-checking, not necessarily reproduction. Save reference IDs/citations and claims checked; do not import protected expression or close paraphrases via prompts. Reference-only dataset access/analysis is separately approved and cannot silently become text ingestion. Data-to-text conversion records table version, cells, units, transformations and terms. Original authoring from competency contracts and independently checked facts is distinct from adaptation of a specific source, which inherits its source lineage and conditions.

## 5. Storage and release boundaries

Suggested future layout: `raw/authorized/<sha256>` (access-controlled), `provenance/{items,events,segments,decisions}`, `staging/{extracts,generated,rejected}`, `approved/core/`, `approved/restricted/<policy_id>/`, `manifests/{documents,attributions,splits,schedules}`. Keep evaluation and candidate licensed evidence outside training loader roots. Keep source policies, review logs and content hashes in version control; bulk objects in authorized object storage, not Git. A descendant is eligible only if all incorporated ancestors are eligible for the intended use. Release manifest enumerates approved document hashes and excludes quarantine, restricted pools and assessment data. No mixing across pools without explicit separate experiment design.
