# Agent instructions

## Read before acting

Read README.md, docs/35–42, curriculum/handoff/ and curriculum/operations/ first, then the detailed documents in docs/, the proposed schemas, scope blueprint, concrete pilot registry and instructional unit plan (retain the earlier illustrative fixture for provenance). Treat the decision register as the authority for unresolved planning choices. This repository currently contains a draft specification, not an instruction to launch dataset generation or training.

## Engineering and research principles

- Prefer transparent, deterministic, composable modules; typed interfaces and schemas; simple, readable implementations; targeted comments.
- Make experimental choices explicit in versioned configuration rather than hidden defaults. Record random seeds, content hashes, versions, and runtime environment.
- Distinguish subject classifications, concepts, measurable competencies, structural requirement routes, pedagogical support, and exposure metadata. Scope cells and longitudinal threads guide selection but do not define hard prerequisites. Track coverage and explicit deferred material; never report a scope cell as complete just because a candidate competency maps to it. Do not silently change curriculum objectives, prerequisites, document splits, validation policies, source permissions, token budgets, or analysis definitions.
- Separate raw input, source manifest, extracted text, generated text, approved documents, split manifests, schedule manifests, assessments, and training artifacts.
- Never include evaluation answers, withheld items, or restricted evidence in the training corpus or generation context.
- Use independently verified reference facts or verifiable programmatic procedures where possible. A generation model grading its own text is not sufficient verification.
- Do not equate freely accessible material with permission to reuse it. Record item-specific permissions and obligations; quarantine uncertain content. Do not mix restricted sources into a release intended to be permissive.
- Do not assume an unspecified numeric target is a scientific acceptance threshold. Propose thresholds, justify them, and seek review before freezing.
- Surface negative results, limitations, failed validation, rejected documents, and deviations. Preserve failed experiments and logs.
- Treat candidate collections and matching rows as discovery plans, not authorized material. Review exact edition, item/part, intended actions and rights evidence before acquisition; use only allowed role pathways. No synthetic replacement for authentic-only contextual rows. Preserve gap and rejection records. Run applicable planning validators after applicable changes.
- Preserve slot IDs and exact revision/hash references; a candidate or fixture is not a training document. Only owner-approved frozen manifest text may enter training. Never load planning fixtures, truth store, raw objects, generator prompts or assessment keys. Run the aggregate planning validator after changes: python scripts/validate_consolidated_spec.py --self-test --rebuild and python scripts/validate_operations_spec.py --self-test.
- P5: public assessment reservations are not actual families or items. Keep all real dev/final prompts, keys, private family fingerprints, audit logs and world/parameter identities in protected storage outside Git. Preserve family-connected component disjointness, evaluator-only access and train-only tokenizer/loader allowlist. Never use dev outputs to alter fixed schedules; final outcomes remain sealed until confirmatory evaluation.
- P6: train from scratch and fit tokenizer on approved train data only. Fixed A–F schedules permute identical frozen occurrence inventory; no grade/competency tags or eval feedback in training input. Graph credit requires full owner direct text processed by a prior completed optimizer update; same batch is not prior instruction. Audit actual input/label/mask tensors, step counts and token totals, not just intended ordering; no silent skip, truncate, resume reset or partial paired result. Public scheduling fixture is test-only.
- No mass sourcing, production generation, external publication, or paid training/query expenditure until the relevant planning gate has passed and the owner has authorized it.

## Authorization boundary

P7/P8 are review-ready, not approved. Follow docs/38–42 and the machine-readable task/gate and operation registries. CODEX_KICKOFF.md is a prompt for the owner to submit, not itself authorization; only a verified owner-submitted instruction grants its bounded G0 offline engineering scope (I00 and eligible isolated I03/I04, review prep). No later operational gate is implied. No worker/agent may self-issue grants. Guard live job dispatch with authenticated gate/owner evidence, least-privilege exact version/scope, atomic resource reservations, lease/fence, and protected channel checks. Unknown external outcomes hold reserved quotas pending reconciliation; do not blindly retry. Operation schema validity does not certify a grant. Preserve fixture namespaces, assert authenticated approval and manifest provenance independently of schema status, and never put private family identities or answers in Git.

## How to work

1. Identify the active roadmap gate and supporting documents.
2. Propose missing specifications, alternatives, assumptions, testable requirements, and anticipated failure modes.
3. Update documentation and decision register together, preserving traceability and explicit version history.
4. For approved implementation, produce a small end-to-end fixture first, validate it, and then scale. Run the design linter (see docs/15) after plan edits; it is not a substitute for educational, source, document, benchmark or run validation.
5. Deliver acceptance evidence and an honest limitations report for each completed gate.

Do not present a gate as passed without its artifacts and checks, or treat planning drafts as empirical evidence.
