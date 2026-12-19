# 03 — Experimental design

**Status:** Draft 0.8.0. P6 docs/30–34 supersede unspecified training/schedule/stats sketches; all choices provisional. P5 design in docs/25–29 supersedes initial assessment sketches; actual held-out material and scores remain pending. Detailed preregistration, model sizes, budgets, power analyses and metrics remain open.

## 1. Distinguish data, exposure and scheduling

Define the corpus as approved documents after one frozen serialization and tokenization policy. Define the experiment's exposure inventory as a multiset of document occurrences (including planned repetition). Define a schedule as an ordered sequence of those occurrences, segmented into batches and optimizer steps by a frozen policy.

For the primary research question, training conditions MUST use the same exposure inventory: same documents, same occurrence counts, matching effective tokens, same total updates and compute configuration, and no differential examples or answer access. Verify the realized dataloader outputs, not only the intended schedule. Packing, padding, truncation and boundary handling can unintentionally alter exposures; record effective nonpadding tokens and discarded tails.

It is possible to compare strict blocks, partial blocks, spiral review and shuffle by rearranging the same occurrence inventory. If adaptive review adds or removes repetitions, this becomes an experimental policy/content change and must be separately compared with fixed-budget matched controls.

Comparisons at intermediate checkpoints necessarily have different content histories; report cumulative progress and actual exposure for each competency rather than implying a same-content comparison.

## 2. Initial condition families

| ID | Schedule | Interpretation |
|---|---|---|
| A | Random permutation over all planned occurrences | Standard unit of comparison; record random schedule seed |
| B | Strict ascending grade blocks | Tests broad progression and blocked presentation |
| C | Ascending introduction plus scheduled review | Tests cumulative/spiral delivery with matched total exposures |
| D | Reversed grade blocks | Directionality stress test; not a realistic pedagogical baseline |
| E | Increasing independently estimated difficulty | Tests simple easy-to-hard order without graph constraints |
| F | Prerequisite-aware topology | Tests explicit curriculum structure |
| G | Adaptive progression/review | Later work; separate adaptive data-selection analysis |

Precise proposed algorithms and controls are defined in docs/31–34. Important constraints:
- Schedule B may place planned repeat occurrences in the original document's grade block; C redistributes some of these to later times rather than adding content.
- Schedule E must not read explicit prerequisite edges; estimate difficulty on frozen features or independent rubric.
- Schedule F uses the structural requirement group/alternative route semantics defined in docs/07_dependency_semantics.md. Define its tie-breaking, selected routes, frozen prior-exposure criterion (not measured mastery), partial satisfaction, optional supporting-edge preferences, co-introduction and cross-strand sequencing. Match difficulty and grade distribution where feasible.
- Schedule A must shuffle at a clearly defined unit (documents or predetermined blocks). Preserve coherent within-document order for all conditions.
- Ensure the algorithms genuinely differ by measurement of required-edge exposure precedence, review lag, difficulty progression and mix of strands.

Potential targeted follow-ups: graph-shuffled controls matching graph density and degree; pairs where only prerequisite order is reversed but time, total exposures and unrelated content are approximately matched; equal-content terminal consolidation phase; and selective omission (separate content intervention with equalized budget). These are not mandatory initial large-scale conditions.

## 3. Model/training controls

Start with a small autoregressive decoder trained from scratch. Use identical architecture, tokenizer, context length, objective, initialization distribution, precision, optimizer, learning rate progression, effective token budget, batch settings, packing, checkpoint cadence and evaluation code within a comparison.

Pair initialization seeds across conditions where feasible and record schedule seeds separately. Ensure the tokenizer is trained once on training data only or frozen from a declared external tokenizer; evaluate consequences for interpreting vocabulary exposure. Exclude evaluation content from tokenizer fitting.

Do not use pretrained weights for the main knowledge-acquisition experiment. A pretrained variant may be a separate later study.

Learning-rate decay, recency, and schedule endpoint matter in nonstationary training. Pre-register both the primary matched learning-rate schedule and any follow-up controls (e.g., identical terminal review on the same inventory or a constant-rate stress test). Do not interpret an apparent advantage as prerequisite effects if it can plausibly be explained by recency or optimization schedule without further controls.

## 4. Assessment architecture

P5 specifies a complete reservation plan (2,328 proposed probes; 776 dev and 1,552 sealed final), families, split/contamination audit, scoring and exposure-aligned measurement, with a 128-item dense sentinel design. See docs/25–29. The primary final endpoint is equal-family then equal-competency macro full-credit on direct unseen instances; transfer/composition separately. No dev influence on fixed schedules; actual items and scorer calibration not complete.

Every measured competency should have one or more evaluation families with clear observable tasks, answer/rubric definition, difficulty, assessment mode, and intended generalization split. Assessments must be separated by family and should include objective scoring where feasible. For longer open-ended outputs, use a frozen rubric, human audit or independent evaluator, and report evaluator uncertainty. Perplexity is a useful aggregate language modeling metric but not a sufficient competency indicator.

Evaluation families:
- Language fluency: representative held-out text NLL/perplexity, with breakdowns.
- Direct mastery: new instances of taught concepts and procedures.
- Retention: fixed earlier-competency probes at later checkpoints.
- Acquisition: learning trajectories aligned both to global tokens and prerequisite/target exposure.
- Transfer: novel contexts, surface forms, entities, values and domain applications.
- Composition: unseen combinations of independently taught skills.
- Anticipation: probe dependent abilities before first direct target instruction; audit indirect teaching and incidental exposure.
- Calibration: genuinely unavailable or underdetermined information, evaluated distinctly.

For continual measurement, use frozen dev probe families that cannot influence fixed schedules. Final confirmatory tests are withheld. Include prompts with balanced surface cues, answer positions/options if applicable, randomized entities/values, and shortcut baselines. In generative evaluation, use consistent prompt formatting, decoding policies and context.

## 5. Core measurements and interpretation

| Measurement | Proposed operationalization |
|---|---|
| Final competency | Score after matched total exposure budget; macro-average and per competency/strand |
| Learning efficiency | Tokens or target exposures needed to reach a pre-registered mastery criterion; censor if not reached |
| Learning trajectory | Checkpoint score vs global tokens, and separately vs target/preceding exposures; area summaries if justified |
| Retention | Change from earlier pre-specified checkpoint or peak to later checkpoint; report definition and use equal opportunity comparisons |
| Transfer/composition | Performance on held-out families with no direct answers present in training |
| Dependency effect | Target acquisition improvement after prerequisite exposure vs difficulty-matched ordering and targeted controls |
| Language modeling | NLL/perplexity on held-out authentic and controlled domains |
| Compute | Effective tokens, optimizer updates, estimated operations if justified, measured wall time and hardware |

Report absolute scores and differences, uncertainty across training seeds, per-family sample sizes and variability. Do not count every assessment item or checkpoint as an independent training replicate. Distinguish seed variation from evaluation-item sampling variation. Pre-register main endpoints and relevant comparisons; disclose multiple comparisons and exploratory analyses.

Internal representation work is secondary until task validity is established. Use held-out probes, untrained/random/statically matched controls, and causal interventions when possible. Probe decodability alone does not establish functional use. Track representations at matched compute points and, where useful, matched capability points.

## 6. Expected confounds and safeguards

| Threat | Safeguard |
|---|---|
| Different document counts or token budgets | Audit realized exposure inventories, packing and updates |
| Grade conflates difficulty/content/length | Separate difficulty attributes and compare independent schedules |
| High-grade material appears last | Recency-aware stress tests and matched consolidation where appropriate |
| Topic distribution or style shifts | Log grade, strand, source pool and family exposures; evaluate authentic and controlled subsets |
| Model receives test answers | Freeze assessments, split families, audit overlap and generator contexts |
| Procedural template memorization | Hold out parameters, templates, compositions and contexts |
| Nonstationary optimization | Identical configured rates and stress controls; verify realized schedules |
| Different run seeds | Paired initializations, independent schedule seeds, multiple runs |
| Benchmarks too weak or too hard | Calibrate on development models; freeze before confirmation |
| Post-hoc endpoint changes | Preregister and distinguish exploratory work |
| Informal notion of 'knowing' | Task-specific definitions and independent assessment evidence |

## 7. Execution staging

Pilot checks should first demonstrate meaningful curriculum content, correct graph, document production, split integrity, schedule equality and measurement capability. A miniature CPU test verifies plumbing; a small development run calibrates loss/competency ranges and model capacity. Then run balanced pilot conditions, estimate variability and resource needs, and design a confirmation phase with new seeds and final withheld assessments.

P6 specifies candidate 1.15M/3.20M/7.02M from-scratch decoders, 16 occurrences/doc, 16 docs/update, constant LR after warmup, 3-pair dev pilot and proposed 8–16 fresh confirmation pairs subject to feasibility and owner-approved budget. Final equal scored tokens and padded positions, intermediate equated updates and reported actual label prefixes. Two primary contrasts, paired inference and prospective size rules in docs/33–34. No costs, actual data, power or results measured.
