# K12Set owner research desk

A static public dashboard, mobile-friendly I01 review workspace, and redacted checkpoint report. It does **not** authenticate users, store secrets, assert independent signoff, update gate records, or execute jobs.

## Deploy

The `.github/workflows/owner-portal.yml` workflow builds only the three static assets and an explicit allowlisted public data packet. In repository Settings > Pages choose GitHub Actions as publishing source. Run Owner portal on main if the first push did not deploy. Expected site: https://digitaldaimyo.github.io/K12Set/. No external provider, model, credential or paid production grant is used.

Local preview from checkout root: `python portal/build.py --output /tmp/k12set-portal`, then `python -m http.server 8000 --directory /tmp/k12set-portal` and open http://localhost:8000. Public PR state is checked against the unauthenticated GitHub API; if unavailable/rate-limited, the interface labels the pinned checkpoint fallback. It does not retrieve PR body or arbitrary external content. Evidence is pinned by SHA. If live PR head changes, a warning is shown until a new checkpoint is reviewed and committed.

## Agent status updates

Update only `portal/checkpoint.json` alongside a reviewed redacted public milestone packet: observed time (UTC), spec revision, exact public PR and head SHA, evidence paths, fixture-only counts, explicitly reported real aggregates, task report labels. Do not copy private IDs, logs, hashes or evidence into this public checkpoint; never publish private assessment content, raw acquisitions, prompts or approval credentials. The build reads only known public plan registries plus this allowlisted checkpoint; it never reads operational databases or protected directories. Update the contract and dashboard explicitly for subsequent evidence types. Formal gate states remain in the planning register and are not changed by checkpoint reports or PR merges.

For future owner blockers, create a concise **public-safe GitHub issue assigned to digitaldaimyo** (only when relevant to the authorized work and no existing issue covers it). Provide exact scope, evidence links, recommended action, alternatives, cap/prerequisites, consequences and a clear decision requested; never paste private evidence. The dashboard queries open assigned issues independently of the checkpoint. Close only after verified disposition; a GitHub comment or issue closure is not itself a live authorization unless the trusted owner mechanism verifies the exact authorized decision. Keep the PR workflow separate.

## I01 review

The portal derives 78 competencies and 68 routes from the public registry and uses the canonical object digest and registry SHA-256. It saves unsigned local drafts under a registry-version-specific browser storage key. The worksheet CSV columns match the G0 `engineering/worksheet.py` output; signoff is always blank and dangerous spreadsheet cell prefixes are escaped. JSON draft exports preserve exact fields and reviewer capacity. Import requires the exact registry digest and per-object digest; existing drafts are retained on conflict. Export before switching devices or refreshing a changed curriculum version. Local data is not a protected store; do not enter any sensitive evidence, personal information beyond an appropriate public handle, or genuine assessment content.

For handback, export JSON or CSV, review what it contains, and use Prepare GitHub issue to open a prefilled *public* issue draft with aggregate count and registry SHA only. Attach the exported file yourself only if safe to publish. The portal never transmits the notes automatically. For private evidence use an independently authorized protected channel. Codex must review rows against exact contracts, arrange independent subject review/adjudication as appropriate, and record any changes in a versioned disposition; the owner's preliminary draft is not proof of expertise or independent approval.

Open the real PR to submit a GitHub review. Merging code is not a grant. The G1 card is only a preparation link. P7/P8 authorization applies: explicit authenticated decision over a reviewed finite proposal, evidence and budgets; never infer authorization from a dashboard button, draft, local storage, issue, or PR merge.

The initial checkpoint quotes the Codex branch evidence (27 tests; 30 simulated successes of 3,729 fixture job intents). It does not independently certify CI, real data, training or release.
