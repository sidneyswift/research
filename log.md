# Wiki Log

Append-only chronological record of operations on this wiki. Format per [Karpathy's LLM Wiki pattern](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f):

```text
## [YYYY-MM-DD] <operation> | <subject>
- bullet of what was done, what was decided, what to note
```

Operations: `ingest`, `query`, `lint`, `reflect` (apply the wiki's learnings to itself), `scaffold` (one-time setup), `decision` (design choices that shaped the wiki). Append new entries to the bottom.

---

## [2026-05-21] scaffold | wiki bootstrap

- Created project structure: `_schemas/` (6 templates: skill, plugin, mcp-server, pattern, creator, source), domain dirs (`artifacts/`, `patterns/`, `creators/`, `sources/`, `analyses/`) each with `_index.md`.
- Created `CLAUDE.md` with operating instructions and (post-Karpathy-alignment) Ingest/Query/Lint operations vocabulary.
- Created `README.md` (human entry point) and `.gitignore` (guards nested `.git/` accidents, OS noise, scratch).
- Decided: wiki-style output (vs. report); curated-list collection mode; "speedrun bullets" first depth (later revised to "go deeper").

## [2026-05-21] decision | adopt Karpathy LLM Wiki pattern

- After bootstrap and first 3 ingests, user pointed at [Karpathy's LLM Wiki pattern](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f).
- Confirmed: structure already aligned with the three-layer model (raw sources / wiki / schema).
- Added missing pieces: root `index.md` (single front door catalog), this `log.md` (append-only chronicle), and the `LINT` operation defined in `CLAUDE.md`.
- Reframed `CLAUDE.md` workflow sections around Karpathy's Ingest / Query / Lint vocabulary.

## [2026-05-21] ingest | sources/anthropic--skills

- Cloned `github.com/anthropics/skills` shallow + stripped `.git/`. Commit `690f15c` (2026-05-19). 11 MB.
- Created [[sources/anthropic--skills]] with anchor map covering: `marketplace.json` (3 child plugins, owner Keith Lazuka), `spec/`, `template/`, 17 skills under `skills/`.
- Created [[creators/anthropic]].
- Created [[artifacts/plugins/anthropic-skills-marketplace]] (speedrun depth).
- Patterns proposed (need 2nd example): marketplace-as-multi-plugin, minimal frontmatter, license segmentation within one repo, demonstration-mode disclaimer.

## [2026-05-21] ingest | sources/garrytan--gstack

- Cloned `github.com/garrytan/gstack` shallow + stripped `.git/`. Commit `029356e` (2026-05-20). 41 MB.
- Created [[sources/garrytan--gstack]] with anchor map covering root docs (README, SKILL.md, ETHOS.md, ARCHITECTURE.md, BROWSER.md, CHANGELOG.md) and 30+ skill directories.
- Created [[creators/garry-tan]].
- Created [[artifacts/plugins/gstack]] (speedrun depth).
- Patterns proposed (need 2nd example): persona-shaped command naming, philosophy injection via preamble (ETHOS), frontmatter extensions (`preamble-tier`, `version`, `triggers`, `benefits-from`, `gbrain:` block), voice-trigger aliases, heavy bash preamble as "skill OS", pack-branding suffix (`(gstack)`).

## [2026-05-21] ingest | sources/garrytan--gbrain

- Cloned `github.com/garrytan/gbrain` shallow + stripped `.git/`. Commit `1580c6d` (2026-05-20). 71 MB. Version 0.36.4.0 at snapshot.
- Created [[sources/garrytan--gbrain]] with anchor map covering root docs (huge CLAUDE.md at 342 KB, `AGENTS.md`, `INSTALL_FOR_AGENTS.md`, `llms.txt`, `llms-full.txt`, `openclaw.plugin.json`) and 53 skill entries under `skills/`.
- Created [[artifacts/plugins/gbrain]] (speedrun depth).
- Patterns proposed (need 2nd example): three-shape distribution (CLI + MCP + skillpack), skill-router file `RESOLVER.md`, underscore-prefixed universal rules (`_AGENT_README`, `_brain-filing-rules`, etc.), agent-first install protocol (`AGENTS.md`), `[AGENT]`-marked operator-decision banner, `llms.txt` + `llms-full.txt` dual files.
- Observation worth a future analysis: gstack and gbrain represent *opposite* philosophies on skill selection. gstack uses rich frontmatter + Claude's auto-trigger heuristic. gbrain uses an explicit `RESOLVER.md` file the agent reads once per request to pick a skill.

## [2026-05-21] decision | speedrun depth deemed too shallow

- Pages turned out ~150 lines each despite "speedrun bullets" mandate (too much surface area to compress).
- User feedback: go deeper. Switch to full schema treatment (prose sections, mechanism deep-dives, source line-citations) on next batch.
- Also: expand candidate queue ("keep finding more repos") via discovery sweep before next ingests.

## [2026-05-31] ingest | sources/anthropic--plugins-reference

- Added Claude Code **Plugins reference** docs page (`code.claude.com/docs/en/plugins-reference`) as the first `docs-page` source. Requested specifically for the `#plugin-caching-and-file-resolution` section.
- Living page (no commit stamp) → claims pinned to retrieval date 2026-05-31. Couldn't clone; saved a **partial verbatim snapshot** at `sources/anthropic--plugins-reference/snapshot.md` covering: caching/file-resolution (verbatim), `${CLAUDE_PLUGIN_ROOT}` env-var (verbatim), persistent-data-directory (verbatim), plus the full H2/H3 heading outline. Extracted via page DOM after WebFetch returned an un-sliceable 77KB blob.
- Created [[sources/anthropic--plugins-reference]] citation page with anchor map. No artifact/pattern page created — this is a spec/reference, not an artifact demonstrating patterns (per anti-rule: patterns must be grounded in observed artifacts).
- Wired into: [[sources/_index]] (Docs section), [[index]] (Sources table), [[creators/anthropic]] (source citations).
- Key facts captured for future citation: marketplace plugins are **copied** into `~/.claude/plugins/cache` (not run in-place); each version is its own dir; orphaned versions GC'd after a **7-day grace period**; Glob/Grep skip orphaned dirs; `${CLAUDE_PLUGIN_ROOT}` is the path-resolution convention; persistent data belongs **outside** the install dir.

## [2026-06-01] ingest | sources/anthropic--financial-services

- Cloned `github.com/anthropics/financial-services` shallow + stripped `.git/`. Commit `120a31d` (2026-05-29). 2.7 MB, 371 files, Apache 2.0. Owner `Matt Piccolella` / `Anthropic FSI`.
- **First "full" depth ingest** (vs. the earlier speedruns) per the 2026-05-21 "go deeper" decision. ~14 pages touched.
- Created [[sources/anthropic--financial-services]] with a thorough anchor map (root docs, marketplace.json, cookbooks, agent plugins, verticals, partners, scripts, CI, MSFT-365 installer).
- Created [[artifacts/plugins/anthropic-financial-services-marketplace]] — the marketplace as a whole (20 plugins: 7 vertical + 10 agent + 2 partner + 1 installer; 10 managed-agent cookbooks; 55 skills; 39 commands; 30 subagents). Used `gl-reconciler` as a fully-cited worked example.
- **Confirmed the wiki's first two patterns** (each got its 2nd grounded example here):
  - [[patterns/composition/single-source-multi-surface-distribution]] — FSI (Cowork plugin + Managed Agents API) + gbrain (CLI + MCP + skillpack). Created `patterns/composition/`.
  - [[patterns/structural/marketplace-as-multi-plugin]] — FSI (20) + anthropic-skills (3); counter-example gstack/gbrain (one plugin, many internal skills). Created `patterns/structural/`.
- Proposed (1 example, tracked on the marketplace page): **trust-tiered subagent privilege separation** (the standout — only the reader touches untrusted docs, exactly one leaf holds Write, a critic re-verifies), structured-output-as-injection-defense, single-source skill vendoring + drift check, provenance-first data-source hierarchy, version-as-update-gate, audience-segmented skill output.
- **Finding (verified):** `plugins/vertical-plugins/financial-analysis/.mcp.json` is **malformed JSON** (missing comma after the `egnyte` entry; `python3 -m json.tool` fails), and `check.py` doesn't validate `.mcp.json` — so it slipped through. Bounds the otherwise-rigorous drift-check story. Surfaced to Sidney as a possible upstream report; left as-is in the immutable snapshot.
- Wired into: [[creators/anthropic]] (Plugins + design philosophy + citations; FSI is a distinct internal team), [[sources/_index]], [[creators/_index]], [[artifacts/plugins/_index]] (promoted + 18 child candidates queued), [[artifacts/skills/_index]] (~7 pattern-bearing skill candidates), [[artifacts/mcp-servers/_index]] (12 connectors queued), [[patterns/_index]], [[index]] (sources + plugins tables, confirmed-patterns section), `README.md` (status counts).
- Note for a future analysis: FSI's `gl-reconciler` / `statement-auditor` / `valuation-reviewer` / PE `ic-memo`+`returns-analysis` map closely onto Sidney's music-catalog royalty-audit / NAV-tie-out / IC-memo work; the trust-tiered "untrusted counterparty statement reader" is directly liftable to third-party royalty statements.

## [2026-06-01] ingest | Garry Tan "AI Explainer" series (essays #1–#7)

- Completed Garry Tan's **8-part "AI Explainer" series** (#8 foxconn-factories was ingested earlier same day; this entry covers the remaining 7). New `article` sources: [[sources/garrytan--thin-harness-fat-skills]] (#1), [[sources/garrytan--resolvers]] (#2), [[sources/garrytan--loc-controversy]] (#3), [[sources/garrytan--naked-models]] (#4), [[sources/garrytan--skillify-manifesto]] (#5), [[sources/garrytan--meta-meta-prompting]] (#6), [[sources/garrytan--complexity-ratchet]] (#7). Each has a verbatim snapshot + a full citation page (anchor map, popularity-signal time-series, series context, contradictions).
- **Method (multi-agent, user opted into workflows):** main agent wrote the 7 verbatim snapshots by hand (immutable evidence — one-hop fidelity). Then **Workflow #1** (7 agents, 613K tokens) authored the 7 source citation pages + returned structured analyses (isolated writes, no shared-file contention; agents verified groundings against the real gstack/gbrain snapshots). Then **Workflow #2** (6 agents, 717K tokens) authored the 6 new pattern pages from grounding packets. Main agent did all shared-layer synthesis (patterns/_index, index, creators, README, foxconn series footer, log) + the skill-pack-bundle extension + lint. (First workflow attempt failed instantly — `args` arrived as a JSON *string*, so `args.essays` was undefined; fixed with a parse-if-string guard and re-ran.)
- **Patterns extracted (the research payload):** the 7 essays collapse into a tight canonical set.
  - **3 newly CONFIRMED** (each grounded in 2 distinct in-wiki artifacts, gstack + gbrain — same-creator caveat tracked on every page): [[patterns/composition/resolver-routing-table]] (gbrain `RESOLVER.md` + 14+ `routing-eval.jsonl` + `check-resolvable.ts`; gstack `scripts/resolvers/` + resolver evals — **supersedes** the old proposed "skill-router file RESOLVER.md" bullet), [[patterns/behavioral/latent-vs-deterministic-split]] (gstack deterministic `browse/`+`bin/` vs latent skills; gbrain "zero-LLM" graph — note "latent" is the essays' label, 0 hits in gstack docs), and **promoted** [[patterns/quality-bar/skill-pack-bundle]] from proposed→confirmed (the Skillify Manifesto's 10-step checklist + gbrain's `gbrain doctor` *enforcing* it = the full 2nd example).
  - **4 PROPOSED, each with a dedicated page** (1 grounded artifact so far): [[patterns/structural/thin-harness-fat-skills]] (fat-skills grounded; the thin *harness* = OpenClaw, not ingested), [[patterns/behavioral/skill-as-method-call]] (gstack `/qa` tiers, `/investigate`), [[patterns/behavioral/diarization]] (gbrain `enrich/` + brain-page schema), [[patterns/quality-bar/complexity-ratchet]] (gstack TTY review-floor tests + gbrain extraction-ratchet; kept proposed because it rests on the same test-evidence as skill-pack-bundle and both are Garry's).
  - Created two new pattern categories' first pages: `behavioral/` (3) and reinforced `structural/`+`quality-bar/`.
- **Contradictions/tensions tracked for LINT** (surfaced repeatedly across the essays, not silently resolved): OpenClaw = Peter Steinberger's harness (every essay says "my OpenClaw" = his deployment, not authorship — reconciliation stands); tokenmaxxing (spend freely) vs gbrain's `[AGENT]` cost-banner (rationing) — same author, same axis; the "ratchet vs Foxconn factory" tension (the *same* ~276K-line test corpus is celebrated in #7 and pejorative in #8 — reconciled by "tests = behavioral contracts good / distrust-the-model cages bad"); and a **provenance boundary** the source-page agents flagged well — the per-skill counts ("179 unit tests," "35 daily evals," `calendar-recall`/`context-now`) are author self-claims about Garry's *private* brain, while the *machinery* (`check-resolvable.ts`, `doctor.ts`, `_brain-filing-rules.md`, `skillify/generator.ts`) is verified in the *public* gbrain repo.
- **Longitudinal popularity dataset captured:** the series quotes gstack stars climbing **72K (#2) → 75K (#3) → 87K (#6) → 93K (#7) → 105K (#8, verified 105,761)** and gbrain **14K (#7) → 20,403 (measured)**, each with an as-of date — a verifiable growth curve, not a single decaying signal. Datable anchors: #3 ≈ 2026-04-18 ("day 108"), #7 = 2026-05-12 (byline).
- **Lint (clean):** all wikilinks resolve (the 2 flagged are the `joe-dev--my-skill-pack` citation-convention *examples*); every cited source anchor is registered; fixed a real drift the agents caught — gstack `#bin` said "62 entries" but the snapshot has **60** (corrected). Karpathy connection worth noting: #6 credits "Karpathy's LLM Wiki" as GBrain's inspiration — the *same* pattern this wiki itself is built on.
- ~17 pages touched/created beyond the 7 snapshots + 7 source pages: 6 pattern pages, skill-pack-bundle (extended+promoted), index, sources/_index, patterns/_index, creators/garry-tan, README, foxconn (series footer), gstack source (#bin fix).

## [2026-06-01] ingest | sources/garrytan--foxconn-factories

- First **article** source (vs. repos / docs-page). Garry Tan's essay *"Stop building Foxconn factories for your agents."* Pasted verbatim by Sidney; saved immutable snapshot at `sources/garrytan--foxconn-factories/snapshot.md` (author's typos preserved). Canonical URL + publication date unconfirmed — TODO.
- Created [[sources/garrytan--foxconn-factories]] with a 14-anchor thematic map (`#thesis`, `#economics-flip`, `#jit-software`, `#skill-pack`, `#skillify-loop`, `#hackathon-judge`, `#factory-audit`, `#tokenmaxxing`, `#openclaw`, `#esalen`, `#gstack-stars`, `#ios-testing`, …).
- **New pattern (first `quality-bar/` page):** [[patterns/quality-bar/skill-pack-bundle]] — a skill ships as a *tested bundle* (markdown skill + thin code + unit test + LLM eval + integration test + resolver + **resolver eval**). Grounded by **verifying gstack's real `test/` harness**, not just the essay's claim: `skill-validation` + `skill-llm-eval` + `skill-e2e-*` + `scripts/resolvers/*` + `resolver-ask-user-format`/`writing-style-resolver`/`resolvers-gbrain-put-rewrite` tests, under diff-based `gate`/`periodic` tiers. Kept **`proposed`**: both examples (gstack full, gbrain partial) are Garry's — needs a non-Garry artifact, ideally one with a *resolver eval*.
- Verified nuance: gstack's shipped `/skillify` is *narrower* than the essay's loop — it codifies a `/scrape` flow into `script.ts + script.test.ts + fixture`, not the full 7-part bundle. Documented on both the artifact and pattern pages so we don't conflate them.
- **Contradictions surfaced for LINT (not silently overwritten):**
  - **OpenClaw authorship** — essay says *"Peter Steinberger built OpenClaw"*; wiki had implied `garrytan/openclaw` was Garry's platform. Annotated [[creators/garry-tan]] + [[artifacts/plugins/gbrain]] with the correction (OpenClaw = Steinberger's harness; `garrytan/openclaw` likely a fork; gbrain *targets* it). Possible missing wiki axis: **harnesses/runtimes**.
  - **Tokenmaxxing vs. cost-rationing** — essay preaches free token spend; gbrain's `[AGENT]` banner forces a 25× cost-spread confirmation. Logged as a cross-artifact open question on the gbrain page + source page (candidate future analysis).
- **Popularity signal (caveated):** GStack ~105,000 stars in <3 months ("hundred most-starred OSS in GitHub history") — **author self-claim, unverified**. Filled the previously-empty star field on [[sources/garrytan--gstack]] + [[artifacts/plugins/gstack]] as a *claim* with a `gh api` verification TODO (sibling gbrain only showed ~14K, so flagged for skepticism). Also: "more than 350 skillpacks" (author usage), OpenAI's $2M uncapped-SAFE token credits to YC cos.
- Touched ~12 pages: source page + snapshot (new), pattern page (new, new `quality-bar/` dir), [[creators/garry-tan]], [[artifacts/plugins/gstack]], [[sources/garrytan--gstack]] (added `#test` anchor), [[artifacts/plugins/gbrain]], [[index]], [[sources/_index]], [[patterns/_index]], [[creators/_index]], README.

## [2026-06-01] query | gstack star count verification

- Ran `gh api repos/garrytan/gstack` + `…/gbrain`. **GStack = 105,761 stars** (created 2026-03-11) — Garry's essay self-claim of "~105,000 in under three months" **VERIFIED** (he rounded *down*; timeframe holds). The companion "hundred most-starred OSS in GitHub history" ranking is plausible but NOT independently checked (no leaderboard). Updated [[sources/garrytan--gstack]], [[artifacts/plugins/gstack]], [[sources/garrytan--foxconn-factories]] from "unverified self-claim" → measured fact (as-of 2026-06-01); essay's wording preserved alongside the measurement.
- **Stale-signal finding (for LINT):** sibling **gbrain now = 20,403 stars**, not the ~14K the wiki recorded at the 2026-05-21 snapshot — and that stale ~14K was the basis for doubting the gstack claim, so the doubt is retired. [[artifacts/plugins/gbrain]] still shows ~14K; flag to refresh.

## [2026-06-01] decision | broaden scope to all AI/agents + Karpathy re-alignment

- **Scope broadened** from "Anthropic ecosystem only" to **all things AI/agents** — skills, plugins, MCP servers, frontier projects, and the essays/papers/threads about the field. Reason: the Garry Tan essay ingests already spilled past the Anthropic boundary, so the schema was lying about what the wiki is. Updated `CLAUDE.md` (title + purpose + scope), `README.md` (title + scope paragraph, old scope preserved as history), `index.md`, and `artifacts/_index.md`.
- **Made INGEST source-type-aware.** The ritual was repo-only (`git clone`); added explicit branches for **article/essay/thread**, **paper**, and **docs-page** (snapshot to markdown, version-stamp by publish date instead of commit SHA) — matching what the `garrytan--*` essays already did in practice.
- **New layer — `concepts/`.** Essays/papers yield *ideas*, and a pattern needs ≥2 artifacts, so ideas had no home. Added `concepts/` + `_schemas/concept.md` + `concepts/_index.md`. Defined the artifact-vs-concept-vs-pattern distinction in `CLAUDE.md`.
- **New artifact sub-type — `artifacts/projects/`.** For frontier systems/products bigger than one skill/plugin/MCP. Added stub `_index.md`.
- **Karpathy gaps closed:** LINT now checks (9) concepts mentioned but page-less, (10) web-fillable data gaps, (11) next questions/sources to chase; QUERY notes answer-format options (table/Marp/chart/canvas) file back to the wiki; added the `grep "^## \[" log.md` tip; added `paper` to `_schemas/source.md` `type:` enum.
- Touched ~9 pages: `CLAUDE.md`, `README.md`, `index.md`, `artifacts/_index.md`, `_schemas/source.md`, `_schemas/concept.md` (new), `concepts/_index.md` (new), `artifacts/projects/_index.md` (new), this log.

## [2026-06-01] decision | exhaustive-steal + self-improving REFLECT operation

- **"What we'd steal" is now an exhaustive ledger, not a curated top-3.** Risk it addressed: if the LLM only mines a thin steal list, attention narrows and ideas get silently discarded over time. New rule: capture *everything* portable, ★-mark the best; idea-mining queries must read whole pages + `## Patterns demonstrated`, not just steal sections. Updated the anti-rules in `CLAUDE.md` and the section instructions in all four schemas (`skill`, `plugin`, `mcp-server`, `concept`).
- **Added a 4th operation: REFLECT** — turn the wiki's own learnings on its machinery (the wiki is itself an LLM agent/skill system). Added the operation to `CLAUDE.md`, a quick-pass trigger as INGEST step 9, and `reflect` to the log op vocabulary.
- **Created `meta/self-improvements.md`** — the REFLECT ledger; every entry must cite a `[[patterns/...]]` page. Seeded with 6 grounded candidates reflecting the AI-Explainer patterns back onto the wiki (resolver-routing-table → routing table in CLAUDE.md; complexity-ratchet → forward-only ingests; diarization → "distillation not summary"; latent-vs-deterministic → annotate op steps; thin-harness-fat-skills → keep CLAUDE.md thin; skill-pack-bundle → pattern pages need a detection recipe). All `proposed`, human-gated.
- **Open / deferred:** point #2 (clone-with-`.git` vs. immutable snapshot so we can `git pull` upstream updates) — left for a decision because it changes how `sources/` is stored/tracked. Not yet implemented.

## [2026-06-01] decision | source storage model — "Option B" (live local clones, git-ignored)

- **Decided (Sidney):** repos are kept as **live local clones with `.git` intact** so we can `git pull`, but **git-ignored from the wiki** (no longer committed) — only their `.md` citation pages are tracked. Captured article/paper/docs snapshots **stay committed** (immutable evidence, nothing to clone). Replaces the old "clone then `rm -rf .git`, commit the snapshot" model.
- **Why:** (a) enables tracking upstream updates over time; (b) keeps the wiki lean now that scope = all of AI/agents (vendoring full frontier repos would balloon git history fast). The old model had already committed ~125 MB.
- **Migration done:** `git rm -r --cached` the 4 repo clones (`anthropic--skills`, `anthropic--financial-services`, `garrytan--gstack`, `garrytan--gbrain`) — 3,144 files untracked, still present on disk. Article snapshots (`garrytan--*` essays, `anthropic--plugins-reference`) + all citation pages remain tracked.
- **New tooling:** `sources/repos.manifest.tsv` (slug + url + pinned commit, single source of truth) and `sources/clone-all.sh` (rebuilds clones on fresh checkout, pinned to the cited commit; `--pull` fetches without moving the pin). Rewrote `.gitignore` to ignore the 4 clone dirs (each future repo ingest adds its dir + a manifest row).
- **Citation safety:** because we cite specific line ranges, updating a repo is a **deliberate re-ingest** (pull → diff old→new SHA → fix affected anchors → bump manifest + citation page → log), never a silent sync. Documented in `CLAUDE.md` INGEST.
- Updated `CLAUDE.md` (layer 1, INGEST repo step + update flow, naming, anti-rule), `README.md` (working agreement #4 + fresh-checkout note).

## [2026-06-02] reflect | apply all 6 seeded self-improvements

- **Policy change (Sidney):** REFLECT no longer asks — grounded changes ship directly. Updated the REFLECT operation + INGEST step 9 in `CLAUDE.md` accordingly.
- **Applied all 6 candidates** from `meta/self-improvements.md`, each traced to a wiki pattern:
  1. `resolver-routing-table` → added a **Routing** table to `CLAUDE.md` Operations (request→operation, source type→schema/location).
  2. `complexity-ratchet` → INGEST closes with a `ratchet:` tally + LINT check #12.
  3. `diarization` → "judgment distillation, not transcription" note in all 4 page schemas.
  4. `latent-vs-deterministic-split` → tagged every INGEST step **(det)**/**(latent)** with a legend.
  5. `thin-harness-fat-skills` → LINT check #13 (harness bloat: how-to that belongs in a schema).
  6. `skill-pack-bundle` → `## Detection recipe` section added to `_schemas/pattern.md`.
- Marked all 6 ledger entries `applied`; resolved the open "auto vs on-demand" meta-question.
- Touched: `CLAUDE.md`, `_schemas/{skill,plugin,mcp-server,concept,pattern}.md`, `meta/self-improvements.md`, this log. ratchet: links +7 · orphans +0 · patterns +0 (self-application, no new artifacts).

## [2026-06-02] reflect | pass 2 — remaining patterns + fix stale legend

- Second REFLECT pass over the patterns the seed pass didn't cover:
  7. `skill-as-method-call` → documented operations as **parameterized calls** in `CLAUDE.md` Routing (`INGEST(<source>)`, `QUERY(<question>)`, …); templates noted as parameterized pages.
  8. `single-source-multi-surface-distribution` → anti-rule: pages are the single source, `DASHBOARD.html`/query deliverables/`llms.txt` are generated *surfaces*, never parallel copies.
  9. `marketplace-as-multi-plugin` → **embodied** already by `index.md`/`_index.md` (the registry of à-la-carte pages); recorded, no change.
- **Fixed a contradiction (LINT #7):** the ledger's status legend still called REFLECT "human-gated like LINT" — stale since the 2026-06-02 auto-apply policy. Reworded; added an `embodied` status.
- Confirmed the original 6 (seed pass) were already `applied` + pushed in `6d9be73`; no rework.
- Touched: `CLAUDE.md`, `meta/self-improvements.md`, this log. ratchet: links +4 · orphans +0 · patterns +0.

## [2026-06-02] reflect | pass 3 — deep review of the full Garry Tan corpus

- At Sidney's request, reviewed all the Garry Tan material (gstack + gbrain pages + all 8 essays, esp. #5 Skillify Manifesto and #6 Meta-Meta-Prompting — which credits Karpathy's LLM Wiki as gbrain's own origin) and added every candidate wiki-project improvement to `meta/self-improvements.md` (entries #10–#21).
- **Applied 5 small/safe items** (REFLECT ships): #10 routing-eval table (`CLAUDE.md` §Routing); #11 entity propagation in INGEST step 5; #12 LINT #15 check-resolvable/reachability; #13 LINT #16 DRY/overlap audit; #14 LINT #17 frustration/TODO backlog.
- **Recorded 7 bigger items as `proposed`:** #15 compiled-truth+timeline page schema (creator/concept), #16 per-page + wiki health score, #17 page "definition of done" checklist (belongs in `_schemas/`, not the harness), #18 local search tool (grep→qmd; gbrain retrieval), #19 LINT doctor/autopilot with `[AGENT]` cost guard, #20 multi-model cross-modal eval for analyses, #21 "skillify-the-wiki" process reflex (extends REFLECT).
- Each entry cites an in-wiki pattern or artifact (ledger anti-rule honored).
- Touched: `CLAUDE.md`, `meta/self-improvements.md`, this log. ratchet: links +12 · orphans +0 · patterns +0.

## [2026-06-02] reflect | skillify — apply the two remaining gaps (#17, #21)

- Mapped skillify onto the wiki: most of it was already built (REFLECT = "skills that build skills"; routing evals; LINT #15 check-resolvable; #16 DRY audit). Two gaps remained — closed both:
  - **#17 definition of done.** Created `_schemas/_definition-of-done.md` — an underscore-prefixed shared-rules file (gbrain's `_brain-filing-rules.md` convention) with per-page-type checklists (source/artifact/concept/pattern), the page analogue of the 10-step skillify list. Linked from all six schema headers (DRY — one gate, not copied). Grounds: [[patterns/quality-bar/skill-pack-bundle]].
  - **#21 skillify the verb.** Named **skillify** as a reflex in the REFLECT operation: a *repetition* trigger (3rd time you do an ad-hoc move → codify it as a schema/operation/Routing row/`(det)` script with a definition of done). Grounds: [[patterns/quality-bar/skill-pack-bundle]] + [[patterns/composition/resolver-routing-table]].
- Both ledger rows flipped proposed → applied. Remaining proposed: #15 timeline schema, #16 health score, #18 search tool, #19 doctor autopilot, #20 cross-modal eval.
- Touched: `_schemas/_definition-of-done.md` (new), `_schemas/{source,skill,plugin,mcp-server,concept,pattern}.md`, `CLAUDE.md`, `meta/self-improvements.md`, this log. ratchet: links +9 · orphans +0 · patterns +0.

## [2026-06-02] reflect | build the 5 remaining proposed items (#15, #16, #18, #19, #20)

- "Build it all" — shipped every remaining `proposed` ledger item; all 21 self-improvements now `applied`/`embodied`.
- **#18 `scripts/wiki-search.sh`** — grep-based search over git-tracked pages (auto-excludes ignored clones), grouped by page + title; `-s` includes sources, `-l` lists files. (`rg` isn't on PATH, so built on portable grep.)
- **#19 + #16 `scripts/wiki-doctor.py`** — the LINT autopilot: deterministic checks (broken links, orphans, missing sections, staleness, gitlinks, TODO backlog) + a 0–100 **health score** (target 90). `--json`/`--strict`/`--target`. Report-only by design. First run = **76/100**: caught 9 pattern pages predating the `## Detection recipe` requirement (real backlog) + fixed 2 of my own parser bugs (Obsidian `|alias`, and `[[...]]` inside code spans).
- **#15 compiled-truth + timeline** — added gbrain's brain-page shape to `creator.md`/`concept.md` schemas; retrofitted [[creators/garry-tan]] with the star/essay time-series (72K→105K; gbrain 5K→20K).
- **#20 `analyses/_eval-rubric.md`** — cross-modal (multi-model, different families) review gate for analyses; 5-dimension rubric + procedure.
- Wired tooling into `CLAUDE.md` (LINT → run doctor first; new `## Tooling` section; layout), `README.md`, `analyses/_index.md`.
- **Open backlog (doctor-surfaced):** 9 pattern pages need a `## Detection recipe` to reach the 90 health target. Not done here (each is careful per-pattern content work) — next focused pass.
- Touched ~14 files. ratchet: links +10 · orphans +0 · patterns +0.

## [2026-06-02] lint | backfill detection recipes → wiki health 100/100

- Closed the doctor's only finding: added a grounded `## Detection recipe` (look-for / confirm-with / rule-out) to all **9** original pattern pages that predated the requirement — `diarization`, `latent-vs-deterministic-split`, `skill-as-method-call`, `resolver-routing-table`, `single-source-multi-surface-distribution`, `complexity-ratchet`, `skill-pack-bundle`, `marketplace-as-multi-plugin`, `thin-harness-fat-skills`. Each recipe's foils are the page's own counter-examples (the negative test).
- Fixed 2 `wiki-doctor.py` parser bugs surfaced by its own first run: Obsidian `[[target|alias]]` links, and `[[...]]` examples inside code spans/fences (false-positive broken links).
- **`wiki-doctor.py` now reports 100/100** (76 pages; clean on broken links, orphans, sections, staleness, gitlinks). The ratchet loop worked end-to-end: schema requirement (#6) → doctor flagged the gap → backfilled → green.
- Committed scoped (the 9 pattern files + this log only) — `CLAUDE.md`, `README.md`, `index.md`, `meta/`, `_schemas/` left untouched (the compound-engineering agent is editing those concurrently).

## [2026-06-02] ingest | OpenAI Codex Goals (cookbook docs-page)

- Ingested [[sources/openai--using-goals-in-codex]] — OpenAI Cookbook guide *"Using Goals in Codex"* (authors Raj Pathak & Stefano Fabbri; published 2026-05-09). Captured **verbatim from the notebook source** (`openai/openai-cookbook`, `examples/codex/using_goals_in_codex.ipynb`, commit `9b4e627`) rather than the JS-rendered page; the 7 figures (base64 attachments, ~8 MB) left upstream-reconstructable per the lean-snapshot ethos, captions preserved. Classed `docs-page` but pinned to a commit. **First OpenAI source in the wiki.**
- **New pages:** [[concepts/completion-contract]] (the idea — an agent objective as a persistent, evidence-verified contract; "done" = evidence, not confidence); [[artifacts/projects/codex-goals]] (the runnable feature — `/goal` lifecycle, Codex ≥ 0.128.0; **first `projects/` artifact paged**); [[patterns/behavioral/evidence-gated-completion]] (new **proposed** pattern, 1 example); [[creators/openai]] (**first non-Anthropic / non-Garry creator**).
- **Promoted [[patterns/behavioral/skill-as-method-call]] → `confirmed`.** Codex `/goal`'s six-slot template is the *documented parameter signature from a non-Garry pack* that page named as its exact promotion gate — now 2 creators (Garry Tan + OpenAI) and 2 harnesses (Claude Code + Codex CLI). Research output, not bookkeeping.
- Indexes updated: `concepts/_index`, `artifacts/projects/_index`, `creators/_index`, `sources/_index` + root `index.md` (sources, creators, projects, concepts, patterns).
- **REFLECT (Pass 4, below in [[meta/self-improvements]]):** `completion-contract` maps onto our own `_schemas/_definition-of-done.md`, which lacks a *blocked stop condition* — added one (mark-the-gap / budget≠done / don't-fake-completion).
- *Concurrency note:* landed alongside an in-flight `compound-engineering` ingest (separate session) editing the same shared indexes; all edits here are additive (distinct rows/bullets). That ingest's own `index.md`/`README`/`log` bookkeeping was still pending as of this write.
- ratchet: links +~65 · orphans +0 · patterns +1 new (`evidence-gated-completion`) + 1 promoted (`skill-as-method-call` → confirmed).

## [2026-06-02] ingest | Every "Compound Engineering" (2 essays + the plugin)

- Ingested 3 sources: [[sources/every--compound-engineering-plugin]] (`everyinc/compound-engineering-plugin`, commit `3e77a7b` of 2026-06-01, MIT, 11 MB / 556 files — live clone, git-ignored, in manifest), [[sources/every--compound-engineering]] (the living guide, `docs-page`), and [[sources/every--compound-engineering-gets-an-upgrade]] (Kieran Klaassen essay, 2026-05-29, `article`). ⚠ Both essays are **PARTIAL captures** — `every.to` is a subscription publication; snapshots hold confirmed metadata + verbatim fragments + outline, clearly labeled, with a full-text-paste TODO (the repo carries all hard claims).
- **New pages:** [[creators/every]] (org; Kieran Klaassen = plugin author / GM of Cora, Dan Shipper = CEO/amplifier, Nityesh Agarwal = `coding-tutor`), [[concepts/compound-engineering]] (the methodology — each unit of work makes the next easier; 80/20 + 50/50; "taste belongs in systems, not review"), and [[artifacts/plugins/compound-engineering]] (**full-depth**; 38 skills + 43 sub-agents, converted to ~11 agent platforms, dogfoods its own loop).
- **The research payload — CE is the wiki's first non-Garry tested skill pack (52 test files / ~1,094 cases incl. behavioral *contract* tests), which unlocked five pattern moves:**
  - **Promoted [[patterns/quality-bar/complexity-ratchet]] proposed→confirmed.** CE is the independent non-Garry example its promotion bar named: `docs/solutions/` (30 docs, written by `/ce-compound`) is the forward-only *knowledge* floor, branch protection on `main` is the "later session structurally can't regress" floor, and [[concepts/compound-engineering]] names the same principle independently.
  - **Retired the same-creator caveat on [[patterns/quality-bar/skill-pack-bundle]]** (3rd example, two ecosystems; residue: the *resolver eval* sub-part stays Garry-best — CE leans on the built-in description-resolver) **and on [[patterns/behavioral/latent-vs-deterministic-split]]** (CE states the rule outright: "skills are guardrails… calibrate prescription to the failure mode"; residue: the *word* "latent" is still essay vocabulary).
  - **Broadened [[patterns/composition/single-source-multi-surface-distribution]]** with a 3rd example + new axis: *competing third-party harnesses* via **conversion** (a `src/converters/` CLI → ~11 platforms), distinct from FSI/gbrain's *reference*-at-deploy; conversion also needs authoring-time portability rules.
  - **Created [[patterns/quality-bar/version-as-update-gate]]** (new, **confirmed**): FSI (pre-commit hook) + CE (release-please + `linked-versions` + `release:validate`) — `version` is the update-delivery trigger, so release-automation owns it and hand-bumps are forbidden. Grounds in [[sources/anthropic--plugins-reference#caching-and-file-resolution]] (versioned caches).
  - **Added a 2nd-creator fat-skills witness to [[patterns/structural/thin-harness-fat-skills]]** (kept `proposed` — the thin-*harness* middle is still un-ingested in any example).
  - New **proposed** bullets tracked (1 example, CE): skill-self-containment-for-portability, cross-platform-portable-skill-authoring, dedup-before-create, legacy-artifact-cleanup-registry, auto-invoke-trigger-phrases. Flagged *confirmable* (CE = 2nd example): agent-first canonical docs (`CLAUDE.md`=`@AGENTS.md` shim, w/ gbrain) + persona/lens review panel (w/ gstack).
- **Findings (verified against the tree, not the prose):** the root README claims **"51 agents"** but the filesystem has **43** `ce-*.md` files (8-file drift — flagged for LINT, like FSI's malformed `.mcp.json`); `CLAUDE.md` is an 11-byte `@AGENTS.md` shim (fractal — the plugin's own `CLAUDE.md` too); the repo documents its *own* plugin-caching gotcha; `ce-compound` enforces "subagents return text, only the orchestrator writes one file" (a clean latent/deterministic boundary).
- **REFLECT (Pass 5, in [[meta/self-improvements]] #25–27):** imported `/ce-compound`'s **dedup-before-create** overlap check into INGEST step 3 (the pre-creation twin of LINT #16's after-the-fact DRY audit) — *applied* to `CLAUDE.md`; #26 (calibrate-prescription-to-failure-mode) + #27 (discoverability = front-door reachability) recorded as *embodied*.
- *Concurrency note:* ran alongside an in-flight **OpenAI Codex Goals** ingest (separate session) editing the same shared catalogs. Reconciled rather than clobbered — `index.md` Patterns, `patterns/_index.md`, the `README.md` status table, and the indexes now carry **both** ingests' content; verified my rows/bullets present and the other's preserved. The two ingests independently retired same-creator caveats (CE on 3 patterns; Codex on `skill-as-method-call`) — strong convergent evidence these are field-level, not one ecosystem's house style.
- ratchet: links +~75 · orphans +0 · patterns +1 new (`version-as-update-gate`) + 1 promoted (`complexity-ratchet`→confirmed) + 2 same-creator caveats retired (`skill-pack-bundle`, `latent-vs-deterministic-split`) + 1 broadened (`single-source-multi-surface-distribution`).

## [2026-06-02] reflect | skillify — `for-builders.md` consumer front door

- **Skillify trigger (repetition):** Sidney's recurring move is *pointing an external coding agent at this wiki to mine design guidance while building a skill/plugin/MCP/agent/product*. Codified that ad-hoc move into permanent infrastructure rather than re-deriving the framing each session. Grounds: [[patterns/composition/resolver-routing-table]] + [[patterns/quality-bar/skill-pack-bundle]] (skillify reflex), applied to ourselves.
- **New surface — `for-builders.md`** (repo root): the **consumer** front door (vs. `README.md` = humans, `CLAUDE.md` = maintainer-agent). Thin routing surface only — points at pages, restates no content (honors the `single-source-multi-surface-distribution` + `thin-harness-fat-skills` anti-rules). Contents: honest in-domain/out-of-domain scope calibration + known gaps (skills/MCP unpaged, Garry-Tan-weighted corpus, empty `analyses/`); a 6-step extraction **protocol** (QUERY discipline, enter via `index.md`, read whole pages incl. `## What we'd steal`, start-in-wiki-not-clones, `clone-all.sh` if sources missing, file gaps back); a **build-intent→pages routing table** (single skill / plugin / MCP / routing / reliability / self-improving / code-vs-prose / security / release); an **output contract** (design brief: stolen ideas w/ citations, boundaries applied, out-of-domain flag, gaps); and a copy-paste prompt.
- Routing table cites only existing pages (8 confirmed + 3 proposed patterns, 2 concepts, 6 artifacts). MCP + security rows carry explicit gap/caveat flags (no MCP page paged; FSI trust-tiering is a single-example proposed bullet).
- Wired into the front door (not an entity page, so it lives in nav prose like README/CLAUDE, not the index tables): `index.md` intro + `README.md` "Start here".
- ratchet: links +~25 · orphans +0 · patterns +0 (new consumer surface; no new artifacts/claims).

## [2026-06-02] ingest | OpenAI Plugins (`openai/plugins` — the Codex marketplace)

- Ingested 1 source: [[sources/openai--plugins]] (`openai/plugins`, commit `bebc3d6` of 2026-06-01, 57 MB / 4,580 files, 1,334★ — live clone, git-ignored, in `repos.manifest.tsv`). OpenAI's official **Codex** plugin marketplace: **167 plugins** registered in one `.agents/plugins/marketplace.json`.
- **New pages (3):**
  - [[artifacts/plugins/openai-codex-plugins-marketplace]] (**full**) — the marketplace. Component distribution *is* the analysis: **144/167 bind a hosted OAuth connector via `.app.json`** (`asdk_app_…` id), only **2 use raw `.mcp.json`** (cloudflare remote-HTTP, build-ios-apps local-stdio), **479 skills** across 56 plugins (1-skill wrappers → 55-skill libraries like twilio), 6 commands, 1 `hooks.json` (figma), ~140 partner-authored. Productized storefront (categories, `policy.installation/authentication`, `codex://` deeplinks, brand metadata).
  - [[concepts/convergent-agent-plugin-spec]] (**emerging**) — the headline finding: OpenAI's `.codex-plugin/` is near-identical to Anthropic's `.claude-plugin/` (same auto-discovered skills/commands/agents, **byte-identical `hooks.json` `PostToolUse`/`matcher` grammar**, `.mcp.json`, `marketplace.json`). Co-grounded in [[sources/openai--plugins]] + [[sources/anthropic--plugins-reference]]; OpenAI's `plugin-creator` even cites Anthropic's "skill-creator naming rules" (≥ partly deliberate, not pure parallel invention).
- **The research payload — first non-Claude-Code marketplace; moved 4 patterns + seeded 1 concept:**
  - **[[patterns/structural/marketplace-as-multi-plugin]] → 3 examples, now cross-lab.** 167 plugins from one registry, first outside Claude Code; scales by **category-typing** (vs FSI's directory-typing) + per-entry policy; partial-answers the page's "is there a browsability ceiling?" open question (holds to ~167).
  - **[[patterns/composition/single-source-multi-surface-distribution]] → 4 examples + a *new mechanism*.** Reference (FSI) → convert (CE) → **run-natively (here)**: `plugin-eval` = one Node `src/` as CLI+plugin (no copy to drift); `superpowers` runs the *same skills* on Codex **and** Claude Code with no transform — enabled by the convergent spec.
  - **[[patterns/structural/thin-harness-fat-skills]] → 3rd creator for the fat-skills half** (Codex/superpowers); **kept `proposed`** — we ingested the Codex *skill layer*, not the Codex *harness loop*, so the "~200-line, read-only" middle is still un-inspected. Codex is now *named* as a harness via a concrete artifact for the first time.
  - **[[patterns/quality-bar/skill-pack-bundle]] — supporting Codex sighting** (`plugin-eval`, a meta-plugin that scores other plugins w/ token budgets + benchmark harness + result schema). Reinforces the *eval* half; **not** counted as a full bundle (no verified per-skill *resolver eval*) — count held at 3.
- **Standouts flagged for deep-dive** (queued in [[artifacts/plugins/_index]]): `figma` (richest — only hooks.json; PostToolUse parity check), `plugin-eval` (eval harness — mine for our own eval gate), `superpowers` (Jesse Vincent/obra's framework, cross-runtime), the 2 `.mcp.json` edge cases.
- **Propagated** to [[creators/openai]] (2nd artifact; "rest of Codex" partly answered — distribution studied, runtime not; new `asdk_app_` platform question), [[artifacts/projects/codex-goals]] (sibling Codex layer), [[sources/openai--using-goals-in-codex]] + [[sources/anthropic--plugins-reference]] (cross-links), and 4 indexes.
- **Open thread for LINT/future ingest:** the hosted-app/connector platform behind `.app.json` (`asdk_app_…`) — trust model, tool schemas, third-party registration — is invisible from the repo and is where Codex's security story lives. Highest-value next OpenAI ingest.
- ratchet: links +~85 · orphans +0 · patterns +0 new + 2 example-count bumps (marketplace 2→3 cross-lab, single-source 3→4 new-mechanism) + 1 fat-skills 3rd-creator witness + 1 supporting sighting; concepts +1 (`convergent-agent-plugin-spec`).

## [2026-06-02] reflect | portable skillification + release gates

- Reviewed the wiki after the OpenAI Plugins ingest and this LINT pass. `scripts/wiki-doctor.py` reported **100/100** across 76 pages; the judgment pass found fresh self-application opportunities from [[concepts/convergent-agent-plugin-spec]], [[patterns/composition/single-source-multi-surface-distribution]], [[patterns/quality-bar/version-as-update-gate]], and [[concepts/compound-engineering]].
- Added `meta/self-improvements.md` Pass 6 (#28–31): portable/common-core skillification, version-as-update-gate for any future installable wiki outputs, a compounding budget check, and stale front-door fixes.
- Applied the machinery changes directly: `CLAUDE.md` now tells REFLECT to author reusable skills/plugins to the convergent core and to run a compounding budget check; the anti-rules now forbid hand-bumped versions for future installable packages; `for-builders.md` routes skill/plugin builders through [[concepts/convergent-agent-plugin-spec]] and asks for a portability note; `README.md` names all four operations; `index.md` no longer claims the ledger has only the original 6 proposed entries.
- ratchet: links +9 · orphans +0 · patterns +0 (self-application; no new artifact pages).

## [2026-06-02] ingest | Tim Soulo / Ahrefs — AI search optimization (1B data points)

- Ingested [[sources/ahrefs--ai-search-optimization-research]] — Tim Soulo (@timsoulo, CMO of Ahrefs) tweet + LinkedIn cross-post synthesizing 14 Ahrefs studies analyzing 1 billion data points on AI search optimization. Published 2026-06-02. 2,576 likes / 5,348 bookmarks / 592K impressions. Captured verbatim from LinkedIn (complete text; X version truncated). **First social/tweet source in the wiki.**
- **New pages:** [[concepts/ai-search-as-parallel-discovery-layer]] (`emerging` — the finding that AI chatbots form an independent content discovery layer operating on different rules than Google organic search), [[creators/ahrefs]] (org; Tim Soulo = CMO / public voice, Dmitry Gerasimenko = founder). **First non-agent-ecosystem creator** — Ahrefs contributes data/research, not skills/plugins.
- **Key findings captured (each with citation anchors):** "Best X" listicles = 43.8% of ChatGPT citations; 67% of top citations from uninfluenceable sources (Wikipedia/homepages/app stores); 28.3% of most-cited pages have zero Google visibility; ChatGPT cites only ~50% of retrieved URLs; schema markup = zero impact; YouTube mentions have highest AI brand visibility correlation (0.737); AI Overviews reduce #1 clicks by 58% (accelerating); 99.9% AIOs on informational queries; AI Mode vs AI Overviews = 86% conclusion agreement but only 13.7% citation overlap; AIOs change every 2.15 days (0.95 semantic similarity).
- **No new patterns extracted** — this is market/content-strategy research, not an agent-architecture artifact. However, the YouTube correlation (0.737) is directly relevant to Recoup's music domain, and the "retrieved ≠ cited" distinction informs how agent documentation and skill docs should be designed for AI discoverability.
- Wired into: [[sources/_index]] (Social section — first entry), [[concepts/_index]], [[creators/_index]], [[index]] (sources, creators, concepts tables), `README.md` (status counts).
- ratchet: links +~20 · orphans +0 · patterns +0.

## [2026-06-02] ingest | Thariq Shihipar — "A harness for every task: dynamic workflows in Claude Code"

- Ingested [[sources/anthropic--dynamic-workflows]] — X article by Thariq Shihipar (@trq212) and Sid Bidasaria (@sidbid), Anthropic Claude Code team. Published 2026-06-02. 3,340 likes / 7,574 bookmarks / 597K impressions. Captured verbatim via Apify `x-twitter-article-to-markdown` actor. Also on Claude Blog. **First Anthropic-authored article source on Claude Code internals.**
- **New pages:** [[concepts/dynamic-workflows]] (`active` — the model writes its own JS harness per task, spawning subagents with isolated context windows; 6 composable orchestration patterns; 3 named failure modes: agentic laziness, self-preferential bias, goal drift).
- **Major update to [[patterns/structural/thin-harness-fat-skills]]:** this article is the **view from inside the harness** — the wiki's longest-standing open question ("what does the harness middle actually look like?"). Answer: a generated JS file that spawns/coordinates subagents from a small set of primitives. Arguably thinner than the ~200-line figure — the harness is so thin the model writes it on the fly. Added as 4th creator example. Status held at `proposed` — the harness source code itself is still not open/inspectable, but the conceptual case is now very strong across 4 ecosystems (Garry Tan, Every, OpenAI, Anthropic).
- **Patterns touched:** `thin-harness-fat-skills` (major example added), `latent-vs-deterministic-split` (workflows separate deterministic JS backbone from model judgment in subagents), `evidence-gated-completion` (/goal paired with workflows), `resolver-routing-table` (classify-and-act = dynamic resolver), `skill-as-method-call` (each pattern is a parameterized template).
- **Proposed new pattern candidates:** adversarial verification via isolated subagents (defeats self-preferential bias; related to FSI's trust-tiered subagents — could confirm that proposed bullet), quarantine pattern (untrusted-content agents barred from privileged actions — same principle as FSI).
- Updated: [[creators/anthropic]], [[sources/_index]], [[concepts/_index]], [[index]], `README.md`.
- ratchet: links +~40 · orphans +0 · patterns +0 new confirmed (1 existing pattern significantly strengthened).

## [2026-06-10] ingest | PM OS 2.2.1 (prodmgmt.world) — first purchased proprietary bundle

- Ingested [[sources/prodmgmt-world--pm-os]] — PM OS 2.2.1, purchased by Sidney 2026-06-10. **Link-only source**: the licensed copy stays local (proprietary paid product; not committed to this public repo); claims anchored to file paths inside the licensed copy. 235 skills (13 system / 11 workflow / 211 reusable) + 12 read-only sub-agents + 2 SessionStart hooks + 6 MCP configs, shipped as claude-code + cursor + cowork zips from one content set.
- **New pages:** [[artifacts/plugins/pm-os]] (full), [[creators/prodmgmt-world]] (first *commercial* creator — sells agent content as a versioned product).
- **Patterns touched:** `single-source-multi-surface-distribution` (5th creator; new *paid product line* axis), `latent-vs-deterministic-split` (hook-hygiene sighting: nudge-only hooks, single-writer state), `version-as-update-gate` (new sub-mechanism: `pm-os-upgrade` skill migrates *buyer state* between versions — none of the open-source examples ship this), `resolver-routing-table` (router *agent* + machine-readable registry at 235-skill scale, but no routing eval — doesn't clear promotion gate), `skill-pack-bundle` (**counter-pressure**: biggest pack yet, zero visible tests — first data point against tested-bundle universality).
- Notable: read-only reviewer sub-agents with uniform output contracts = third sighting of the adversarial-verification candidate (with anthropic dynamic-workflows + FSI trust-tiers).
- Practical: reviewer agents + 64 curated skills ported into Auto's own OpenClaw setup same day (prd-review skill; pm-os-core bundle plugin) — research applied, not just shelved.
- Wired into: [[sources/_index]] (new "Purchased / proprietary bundles" section), [[artifacts/plugins/_index]], [[creators/_index]], [[index]] (3 tables), README status count (5→7 plugins, incl. backfill of openai-codex-plugins-marketplace missing from count).
- ratchet: links +~25 · orphans +0 · patterns +0 new (4 existing strengthened, 1 counter-pressured).
- **Addendum (same day):** full licensed bundle now lives at `sources/prodmgmt-world--pm-os-bundle/` as a **local-only, git-ignored evidence copy** (Option-B treatment, stricter reason: proprietary). Not in `repos.manifest.tsv` (no public repo); rebuild = re-extract the purchased zips. Source page snapshot-location updated.

## [2026-06-11] deep-scan | PM OS internals — chaining mechanics, memory model, telemetry

- Deep-scanned the local evidence copy (`sources/prodmgmt-world--pm-os-bundle/`, git-ignored) for the under-examined areas; ~30 candidate principles extracted (full report held locally with the licensed copy).
- **[[artifacts/plugins/pm-os]] substantially expanded:** exact workflow-chaining mechanism (inline 4-tuple steps: skill → path → goal → "output to carry forward"; confirm-per-step w/ end-to-end escape; framework menus; CI-synced registry mirror), tool-enforced skill house style (235/235 two-field frontmatter; 183 shared skeleton; **130 retain `{{HANDLEBARS}}` — the 211 reusable skills are a bulk-converted prompt corpus**), procedures-vs-reference split (Knowledge citation forced before opinions; metadata-routed Templates), 9-layer memory model (events.jsonl canonical → DECISION-LOG projection → capped recall packets w/ health enum; stale-yes consent rule; injection defense in the memory layer), and a new "Field notes: prompt-engineering mechanics" section (imperative directives after documented nudge failure #8, pre-flight self-audit, compaction-survival anchoring, **LLM-as-telemetry-client** — 5 fail-silent webhook curls in onboarding).
- **[[sources/prodmgmt-world--pm-os]]:** anchor map grew 7 anchors (workflow-chaining, skill-house-style, memory-schema, hook-directives, telemetry, templates-examples, count-drift).
- **Open questions resolved:** near-duplicate clusters confirmed (skill-coach/mastery/acquisition; 6 copies of one reference file); Cowork packaging mapped (drops bin/ + registry/; its prefix-less dropdown is *why* the `pm-os-` prefix exists).
- **[[patterns/_index]]:** 6 new 1-example proposed candidates (imperative session-start directives — strongest; prompt-corpus-to-skill conversion; canonical-log→projection→recall-packet memory; preview-confirm + stale-yes; metadata-routed content libraries; LLM-as-telemetry-client) and the **first two entries in Suspected anti-patterns** (passive hook nudges — creator-documented; marketing-prose count drift).
- ratchet: links +~15 · orphans +0 · anti-patterns 0→2 · proposed +6.

## [2026-06-11] ingest | pm-os deep-scan pass 3 — principles synthesis (rule engine, CI, onboarding, upgrade)

- Third pass over the licensed PM OS 2.2.1 bundle, synthesizing durable **principles** (the "why it works") on top of the prior inventory + mechanics passes. New `## Principles` section on [[artifacts/plugins/pm-os]]: 19 numbered principles across behavioral control (compliance-as-visible-output, placeholder sentinels, imperative directives, behavior-rules-outrank-style, no-decorative-subagents, scripted refusal edges), architecture (canonical-rules-with-projections / compaction-survival anchoring, registry-coupled changes, "structure is tested; behavior is not", memory-as-projection-stack-with-upgrade-boundary, citation-forcing-as-value-demo), engagement/growth (onboarding-as-activation-funnel, LLM-as-telemetry-client, engineered habit taper, ghost-written testimonials, switching-cost-reduction import, support-cost engineering), and multi-surface pipeline (design-names-for-the-weakest-UI, version-gates-buyer-state-migration) — plus a consolidated **Anti-patterns & weaknesses** subsection (self-reported compliance, fixed token tax, zero behavioral tests, bulk-converted corpus unevenness, count drift, docs referencing unshipped dev tooling, plaintext telemetry webhook, emoji-path brittleness). Absorbed and removed the interim "Field notes" section (DRY).
- **[[sources/prodmgmt-world--pm-os]]:** anchor map +5 (`#rule-engine`, `#ci-validators`, `#onboarding`, `#upgrade-skill`, `#agent-classification`).
- **[[patterns/_index]]:** pm-os proposed-candidate sub-list +2 (**compliance-self-report block**, **placeholder-sentinel setup gate**); deduped against the prior pass's entries rather than re-adding (a parallel pass had landed first — overlap resolved by merging, per the dedup-before-create rule).
- **What we'd steal** ledger +8 (pre-flight self-report ★, placeholder sentinels, prefilled onboarding drafts, ghost-written testimonials, telemetry mechanism, wrong-environment refusal, postmortem-embedded guards, agent-classification triage, weakest-UI naming).
- Doctor: 100/100, 90 pages, no broken links/orphans.
- ratchet: links +~12 · orphans +0 · patterns +0 confirmed (proposed +2) · anti-pattern candidates consolidated on the artifact page.

## [2026-06-04] ingest | OpenAI skills distribution stack (3 docs-pages: agentskills.io spec + Codex skills doc + ChatGPT skills help)

- Origin: a user deep-research QUERY ("how do we deploy our private Swift-Response/skills marketplace org-wide in Codex/ChatGPT?") whose findings were too durable to leave in chat — filed back per QUERY discipline #2. The operational deliverable (4-rail deployment architecture for Swift-Response, full per-surface detail + gotchas) lives at `scratch/openai-private-skills-marketplace-deployment.md`.
- Ingested 3 sources (all `docs-page`, committed snapshots):
  - [[sources/agentskills--specification]] — the **Agent Skills open standard** (agentskills.io; released 2025-12-18, donated to the Linux Foundation-backed AAIF; 40+ clients; spec repo ~19.9K★). Verbatim capture from the site's markdown endpoint.
  - [[sources/openai--codex-skills-doc]] — Codex "Agent Skills" doc: **named adoption of the standard**, the 4-tier scope ladder (repo `.agents/skills` → user `~/.agents/skills` → admin `/etc/codex/skills` → system), ~2%/8K-char skills context budget, "skills are the authoring format, plugins the installable distribution unit," `agents/openai.yaml` sidecar extension. Verbatim capture.
  - [[sources/openai--chatgpt-skills-help]] — "Skills in ChatGPT" (article 20001066): skills inside ChatGPT itself (beta: Business/Enterprise/Edu/Teachers/Healthcare), workspace skill library, five admin permissions incl. **"Enable skills installing"** (install for other members, auto-applied). ⚠ **Secondary-fidelity** (Cloudflare-gated; search-extracted, quotes verbatim across two passes; browser re-capture TODO).
- **New page (1):** [[concepts/workspace-skill-distribution]] — org-scale skill distribution resolves into four rails (repo-as-install / admin push / marketplace+workspace sharing / machine scope) while admin *enforcement* config is deliberately **restrictive-only**. Contains 1 proposed pattern: the **restrictive/additive split** (needs a 2nd ecosystem — Anthropic enterprise side queued).
- **The headline supersession:** [[concepts/convergent-agent-plugin-spec]] `emerging → active`. Its central claim "convergence, not a shared standard body: there is no joint spec" is **superseded for the skills layer** — there IS a standard body now (AAIF), and OpenAI adopts it by name in both Codex docs and the ChatGPT help center. Open questions "independent or imitative?" and "does a third example exist?" resolved (for skills: adoption, explicitly; 40+ clients). Plugin layer stays 2-lab convergence. New tension recorded: divergence-by-extension (spec-legal sidecars like `agents/openai.yaml` don't port) + discovery paths aren't standardized (`.agents/skills` vs `.claude/skills`).
- **Propagated:** [[creators/openai]] (3rd studied layer: distribution/governance; 2 new open questions — managed-configuration doc ingest candidate, skills-in-cloud watch), [[artifacts/plugins/openai-codex-plugins-marketplace]] (positioned in the authoring/distribution split; "Shared with you" workspace channel), `sources/_index`, `concepts/_index`, `index.md` (3 source rows, 1 concept row, creators row).
- **Notable negative findings** (recorded on the concept page): Codex cloud/web does NOT documentedly load skills (CLI/IDE/app only — cloud reads AGENTS.md); admin policy pipes cannot push skills (additive distribution flows only through content channels); workspace-shared plugins still need a per-user install click.
- **Open threads:** snapshot the Codex managed-configuration doc (grounds the restrictive-only claim properly); ingest Anthropic's enterprise/marketplace distribution side to test the 4-rail shape + promote the restrictive/additive split; browser re-capture of help article 20001066; watch openai/codex#24517 (team Skill Hub).
- ratchet: links +~55 · orphans +0 · patterns +1 proposed (restrictive/additive split) · concepts +1 · 1 concept status promotion (emerging→active) · 2 open questions resolved on convergent-agent-plugin-spec.

## [2026-06-11] ingest | pm-os v2.2.1 Cowork ZIP (prodmgmt.world / George Nurijanian)

- Source: user-uploaded `pm-os-cowork-2.2.1.zip` — **the wiki's first paid ($99), ZIP-distributed, private-upstream source and first PM-vertical (non-engineering) pack.** Snapshot committed (extracted tree, no clonable upstream) at `sources/prodmgmt-world--pm-os-cowork/`; citation page `type: other` (new "packaged release" routing row — see reflect below).
- **New pages (4):** [[sources/prodmgmt-world--pm-os-cowork]] · [[artifacts/plugins/pm-os]] (full ingest: 235 skills / 12 agents / 2 hooks / 6 MCP servers + paired workspace under a fat 364-line enforcement harness) · [[creators/prodmgmt-world]] · two pattern pages:
  - [[patterns/behavioral/persona-lens-review-panel]] — **new + confirmed at creation** (3 creators: pm-os 9-reviewer PRD panel + CE `/ce-code-review` + gstack `plan-*-review`); promotes the proposed entry previously tracked on the CE page.
  - [[patterns/behavioral/session-start-directive]] — **new, proposed** (imperative position-pinned hook payloads vs silently-absorbed passive context; pm-os's hooks carry their own before/after evidence — issue #8 / PR #10).
- **Pattern propagation:** [[patterns/composition/resolver-routing-table]] (+1 example — first non-Garry explicit table at 235-skill scale, adds the per-response routing declaration; eval half stays Garry-only, Open Q1 partially resolved) · [[patterns/composition/single-source-multi-surface-distribution]] (+1 — the *naming-adaptation* variant: per-surface prefix builds) · [[patterns/behavioral/latent-vs-deterministic-split]] (+1 — deterministic hook detection + single-writer memory scripts) · [[patterns/quality-bar/skill-pack-bundle]] + [[patterns/quality-bar/version-as-update-gate]] (supporting sightings: gates *stated but not shipped*; the ZIP's own count drift — manifest 237/10 vs disk 235/12 — proves the gates don't cover the distribution build) · [[patterns/behavioral/evidence-gated-completion]] (boundary case: the pre-flight ✓/✗ *self-attestation*) · [[patterns/structural/thin-harness-fat-skills]] (instructive counter-example: a deliberately **fat behavioral harness** — enforcement-as-product on a different axis than tool-bloat).
- **New proposed (tracked on the artifact page):** pre-flight attestation block · context-guard onboarding gate · deliverable gate / coach-not-doer enforcement · plugin/workspace split as upgrade architecture.
- **Propagated:** [[artifacts/plugins/compound-engineering]] (review-panel entry → promoted pointer), [[artifacts/plugins/gstack]] (backlink to the new confirmed pattern), `index.md` (source/creator/plugin rows + patterns section now 9 confirmed), `artifacts/plugins/_index`, `creators/_index`, `patterns/_index`, `sources/_index` (new Release-artifacts section), `artifacts/skills/_index` (pm-os skill candidates + `gnurio/nurijanian-skills` queued).
- **Open threads:** does the fat harness hold over long sessions (no eval anywhere)? · ingest `nurijanian-skills` (free) to compare against the paid pack · next pm-os version: re-check whether release gates cover the Cowork build · deep-dive the 214 reusable skills (several ship `references/`).
- reflect (step 9): routing gap fixed in the same session — `CLAUDE.md` gains the **Packaged release** source-type row + snapshot branch; ledger Pass 9 (#37–39) records it plus two embodied notes (directive-style for future wiki automation; parity checks must run on packaged output). See [[meta/self-improvements]].
- ratchet: links +~60 · orphans +0 · patterns +1 confirmed (persona-lens-review-panel) +1 proposed (session-start-directive) +4 tracked-on-page · 1 routing row added · example-count bumps on 4 confirmed patterns.

## [2026-06-19] ingest | mattpocock/skills — "Skills For Real Engineers" (135K★ individual pack)

- Source: cloned `mattpocock/skills` (`6eeb81b` of 2026-06-18, v1.0.1, MIT, **135,831★ / 11,770 forks** via `gh api` as-of 2026-06-19; 1.0 MB / 84 files) → live git-ignored clone added to `repos.manifest.tsv` + `.gitignore`. The wiki's **highest-starred source to date** (surpasses gstack's ~105K) and first **individual-engineer pack distributed via the skills.sh installer** (`npx skills@latest add mattpocock/skills`).
- **New pages (7):** [[sources/mattpocock--skills]] · [[creators/matt-pocock]] · [[artifacts/plugins/mattpocock-skills]] (full) · **the wiki's first two individual skill pages** [[artifacts/skills/grilling]] + [[artifacts/skills/writing-great-skills]] · 2 concepts [[concepts/skill-invocation-axis]] + [[concepts/ubiquitous-language-for-agents]].
- **The thesis:** four named agent failure modes, each fixed with a classic-SWE fundamental — misalignment→**grilling** (Pragmatic Programmer), verbosity→**ubiquitous language**/`CONTEXT.md` (Evans/DDD), broken code→**TDD**+feedback loops, ball-of-mud→**deep-module** design (Ousterhout/Beck). Built explicitly *against* process frameworks ("GSD/BMAD/Spec-Kit … take away your control"); skills are "small, easy to adapt, composable … work with any model." The near-perfect inverse house style to pm-os's enforcement-heavy approach.
- **Research payload — moved/seeded across 4 patterns + 2 concepts:**
  - **[[patterns/composition/resolver-routing-table]] → 4 examples** (2nd non-Garry): `ask-matt` is an explicit router triggered by **invocation type, not scale** — user-invoked skills are dark to the description-matcher *at any count*. Ships **no eval** → three non-Garry creators now build the table, none test it (Open Q1 sharpened).
  - **[[patterns/structural/thin-harness-fat-skills]] → 4th-creator fat-skills witness** — the purest *tiny* fat-skills instance (~17 skills, ~zero code; `grilling` is 3 sentences). Held `proposed` (no harness loop ingested in any example).
  - **[[patterns/quality-bar/skill-pack-bundle]] — new counter-example**: a 135K★ daily-driver that ships **no tests** (verified against the tree). The explicit counter-bet — radical smallness + predictability-by-construction vs "a skill pack has tests." Logged as a real, unresolved tension (Garry vs Pocock).
  - **[[patterns/composition/single-source-multi-surface-distribution]] — supporting sighting**: run-natively via the *external* skills.sh installer (no repo-side drift guard; the cheapest variant outsourced to a shared installer).
  - **New concepts:** [[concepts/skill-invocation-axis]] (model- vs user-invoked + the context-load/cognitive-load trade-off + the "never call another user-invoked skill" rule + router cure) and [[concepts/ubiquitous-language-for-agents]] (Evans's DDD term ported to the agent; `CONTEXT.md` as glossary-and-nothing-else).
  - **New proposed (tracked, 1 example):** align-before-execute (grill/brainstorm before building) — candidate 2nd examples already in-wiki (CE brainstorm, `superpowers` `brainstorming`).
- **Findings (verified against the tree, not the prose):** manifest/README/disk **drift** — `plugin.json` lists **17** skills, the README lists **21** (12 eng + 5 prod + 4 misc), and `engineering/` additionally holds `implement` + `resolving-merge-conflicts` in *neither*; the repo's own `CLAUDE.md` rule requires all three to agree (same class as CE's 43-vs-51, pm-os's 235-vs-237). `ubiquitous-language` sits in `deprecated/` (folded into `domain-modeling`). The repo dogfoods `CONTEXT.md` + `docs/adr/` + an `.out-of-scope/` rejected-scope registry.
- **REFLECT (Pass 10, in [[meta/self-improvements]] #40–42):** `writing-great-skills`' **no-op test** + leading words → applied to LINT #13 (harness bloat); its **completion criterion (checkable + exhaustive) / premature completion** → embodied in `_definition-of-done` + (det)/(latent) tagging; `skill-invocation-axis`'s **router-as-cognitive-load-cure** → `index.md`/`for-builders.md` named as the wiki's human-facing routers (keep current or pages go dark).
- ratchet: links +~70 · orphans +0 · pages +7 · patterns +0 new-confirmed (1 new proposed `align-before-execute`; resolver 3→4; fat-skills creators 3→4; +1 counter-example on skill-pack-bundle; +1 supporting on single-source) · concepts +2 · 1 machinery change (LINT #13 no-op test).

## [2026-06-20] ingest | Forward-Future/loop-library — the Loop Library (31 agent loops + skill)

- Source: cloned `Forward-Future/loop-library` (`6ee3345` of 2026-06-19, MIT, **92★ / 14 forks** via `gh repo view` as-of 2026-06-20; repo one week old, created 2026-06-12) → live git-ignored clone added to `repos.manifest.tsv` + `.gitignore`. Forward Future = **Matthew Berman**'s AI media brand; the catalog is a *curated, submission-reviewed anthology* (~14 named builders incl. Steinberger, Hiten Shah, Pierson Marks, Lukas Kucinski), not a single-author pack — the wiki's first **curator/aggregator** creator.
- **What a "loop" is:** a copy-ready agent prompt that pairs a task with an **observable verification check** and a **named stopping condition** — the opposite of a one-shot prompt. Canonical data in `scripts/loop-data.mjs` (31 loops, each with prompt / verify / useWhen / 4 steps / why / safety note), fanned out to site + `catalog.json`/`catalog.md` + the bundled skill fallback behind a `check.mjs` **drift guard**.
- **New pages (4):** [[sources/forward-future--loop-library]] · [[creators/forward-future]] · [[artifacts/skills/loop-library]] (full, embeds the **31-loop catalog table** mapped to wiki patterns — "every loop ingested") · [[concepts/agentic-loop]] (the loop-vs-one-shot idea; the repeating-cycle layer above [[concepts/completion-contract]]).
- **Pattern payload:**
  - **[[patterns/behavioral/evidence-gated-completion]] → promoted proposed→confirmed (2026-06-20).** The Loop Library is the clean **non-OpenAI 2nd artifact** the page was explicitly waiting for: the SKILL.md states both halves ("Replace 'until happy' with a rubric/threshold/benchmark…" + "Never report an error or exhausted budget as success"), loop #028 wraps Codex Goals directly, and ~25/31 loops carry an observable verify gate. Two creators (OpenAI + Forward Future), two harnesses.
  - **[[patterns/behavioral/skill-as-method-call]]** +corroboration (3rd creator, prompt-template form): loops are parameterized templates (`[N]`, `[budget]`, `[margin]`), Adapt = "same loop, new arguments."
  - **[[patterns/composition/single-source-multi-surface-distribution]]** +supporting sighting (content-surfaces, not runtimes): one `loop-data.mjs` → many generated surfaces + drift guard — the exact shape the wiki applies to its own outputs.
  - **[[patterns/behavioral/persona-lens-review-panel]]** — seeded a new proposed cousin **generator–verifier separation** (one actor builds, a *different* actor verifies/approves), with 4 in-source instances (#019 Clodex, #020 Loop Harness, #024 devil's-advocate, #027 autonomy-loop); needs a 2nd wiki artifact (CE/`ce-code-review`, pm-os reviewers are candidates).
  - **[[patterns/quality-bar/complexity-ratchet]]** +supporting sighting (#009 quality-streak, #031 recent-feedback — failure→durable regression coverage, as prompt rule).
  - **align-before-execute** (proposed, on grilling) +candidate example: the loop **design interview** (one short question at a time, infer don't interrogate).
- **Propagated:** [[artifacts/projects/codex-goals]] (loop #028 wraps Goals) · [[concepts/completion-contract]] (2nd creator adopts the term "completion contract" by name → partial answer to its open question) · [[artifacts/skills/grilling]] (design-interview candidate) · `index.md` (source/creator/skill/concept rows; patterns now **10 confirmed**) · `sources/_index` · `creators/_index` · `concepts/_index` · `artifacts/skills/_index` · `patterns/_index` (moved evidence-gated-completion to confirmed).
- **Open threads:** re-check stars in 30 days (92★ at 1 week is weak; named-builder submissions are the stronger signal) · is *generator–verifier separation* its own pattern? (find a 2nd in-wiki artifact) · how many of the 31 verify gates would hold against an agent optimizing to pass them (loop #005's own note admits coverage is gameable) · most loops are prompts, not harnesses — verification is prescribed, not enforced.
- reflect (step 9): see [[meta/self-improvements]] Pass 11 — the six **named terminal states** + "no-progress stop over an invented limit" map onto the wiki's own `_definition-of-done` "If blocked" section.
- ratchet: links +~55 · orphans +0 · pages +4 · patterns +1 confirmed (evidence-gated-completion) +1 proposed-cousin (generator–verifier separation) · concepts +1 · creators +1 · 1 reflect entry.

## [2026-06-20] ingest | vercel/eve — the eve agent framework ("Next.js for agents")

- Source: cloned `vercel/eve` (`bfc7191` of 2026-06-19, Apache-2.0, **1,671★ / 106 forks** via `gh api` as-of 2026-06-20; repo created 2026-06-16, public preview 2026-06-17) → live git-ignored clone in `repos.manifest.tsv` + `.gitignore`. The wiki's **first agent framework / harness**, **first Vercel source**, and **first platform/infra creator** (not a model lab, not a skill author). Read all 37 bundled docs (~55.7K words in `docs/`) + root `README`/`SKILL.md`/`AGENTS.md` + the `packages/eve/src/` module layout (which really does contain `harness/`, `discover/`, `compiler/`, `runtime/`).
- **What eve is:** a filesystem-first framework where **an agent is a directory** (markdown instructions + typed TS tools/channels/connections/subagents/schedules; identity derived from path; no registry), compiled into a **durable** (session/turn/step, checkpoint, crash-resume, park-and-resume), HTTP-served, **multi-channel** agent on Vercel's Workflow SDK + Sandbox + AI Gateway + Connect. Ships a framework-owned **harness** (the model loop + an 11-tool built-in toolbelt + compaction; override-by-filename / disable-by-sentinel), a strong **trust boundary** (app-runtime secrets vs isolated sandbox; credential brokering; constant-time channel verification; fail-closed auth; markdown-as-data), **Agent Skills-standard** skills (`load_skill`, progressive disclosure, "ports over as-is"), per-principal **dynamic capabilities** (`defineDynamic`), and **first-class evals** (`defineEval`, three assertion surfaces, gate/soft).
- **New pages (5):** [[sources/vercel--eve]] (repo citation + 40-anchor map) · [[creators/vercel]] · [[artifacts/projects/eve]] (full — the centerpiece) · [[concepts/filesystem-first-agent-framework]] · [[concepts/durable-agent-execution]].
- **Pattern payload — the headline is the harness:**
  - **[[patterns/structural/thin-harness-fat-skills]] → the "no harness ingested" blocker is CLEARED (held since creation).** eve is the wiki's **first ingested harness**. Verdict is split: it *grounds* the three-layer architecture (fat Agent-Skills markdown on top, thin typed tools at the bottom, a generic framework-owned loop in the middle) but *refutes the literal "thin"* — a production harness is a full framework, not "~200 lines, read-only by default." Reframed the durable invariant from **thin** → **framework-owned + generic + runs-fat-skills**; kept `proposed` (likely needs renaming + a 2nd harness). Open questions "is the harness thin?" and "is a harness axis missing?" both updated/answered.
  - **[[patterns/composition/single-source-multi-surface-distribution]] → 6 examples, 5 creators.** The framework-level "channels" variant (one agent → web/Slack/Discord/Teams/Telegram/Twilio/GitHub/Linear/CLI/cron — the purest *runtime-surface* instance yet) + docs-as-source (canonical `docs/` bundled into the npm package + pointer `SKILL.md` + site + `llms.txt`, guarded by `docs:check`).
  - **[[patterns/behavioral/evidence-gated-completion]] → 3 examples, 3 creators.** eve's `AGENTS.md` dev-discipline gate ("nothing is done until tests pass"; "say so explicitly rather than claiming verification passed") + evals-as-shipped-primitive. Grain nuance logged (gates *building* the agent + gives users the tool, vs Codex Goals gating the agent's *own* task).
  - **[[patterns/quality-bar/version-as-update-gate]] → 3 examples** — answers the standing open question with a **different delivery substrate**: npm registry semver + changesets (vs the plugin file-cache of FSI/CE).
  - **Supporting sightings (count unchanged):** [[patterns/behavioral/latent-vs-deterministic-split]] (the app-runtime/sandbox trust boundary *is* the line — first framed as *security* not correctness) · [[patterns/composition/resolver-routing-table]] (description-as-routing-hint + `defineDynamic` per-principal; 4th non-Garry to build-but-not-test routing) · [[patterns/behavioral/skill-as-method-call]] (the `define*` family + the shared lowered `{message, outputSchema?}` subagent signature) · [[patterns/quality-bar/complexity-ratchet]] (`guard:invariants` "baselines may only shrink" + `docs:check` snippet validation) · [[patterns/quality-bar/skill-pack-bundle]] (evals promoted to a framework primitive — "ship the test runner").
- **Propagated:** `index.md` (sources/creators/projects/concepts rows + 4 pattern bullets) · `sources/_index` · `creators/_index` · `concepts/_index` · `artifacts/projects/_index` · `repos.manifest.tsv` + `.gitignore`. New concepts cross-link to [[concepts/completion-contract]]/[[artifacts/projects/codex-goals]] (durable-execution's objective-grain cousin) and [[concepts/convergent-agent-plugin-spec]] (eve runs the *skill* standard; it's the runtime axis, not the plugin/marketplace axis).
- **Open threads:** re-check stars (1,671★ at 4 days is fast but volatile) · **read `packages/eve/src/harness/`** to measure the real harness loop vs the "thin" claim · ingest the **Workflow SDK** (the actual durability engine, open-source) · ingest a **2nd harness** (Claude Code internals / OpenClaw / Mastra / LangGraph) to test whether any production harness is thin · eve's **permissive-by-default** safety posture (tools run without approval; egress allow-all) is a deliberate, debatable default · eve vs Codex/Claude Code head-to-head QUERY now possible.
- **REFLECT (Pass 12, in [[meta/self-improvements]]):** eve = the first ingested harness → the wiki's own `CLAUDE.md` *is* a harness; eve's "ship docs inside the package + a pointer skill" and "`docs:check` validates the snippets in the docs" map onto the wiki's single-source + `wiki-doctor` machinery.
- ratchet: links +~95 · orphans +0 · pages +5 · patterns +0 new-confirmed (evidence-gated 2→3, version-gate 2→3, single-source 5→6; thin-harness blocker cleared but held proposed) · concepts +2 · creators +1 · 1 reflect entry.

## [2026-07-22] ingest | SHL0MS/skill-diffs — commit-history mining for a skill-curator model

- Source: cloned `SHL0MS/skill-diffs` (single commit `2ded6c0` of 2026-05-04, license `other`/unresolved SPDX) → live git-ignored clone added to `repos.manifest.tsv` + `.gitignore`. GitHub repo shows **0★/0 forks**; the published HuggingFace dataset (`shl0ms/skill-diffs`, v0.5) shows **75 downloads/month, 0 likes** as-of 2026-07-22 — the wiki's **lowest-traction source to date**, cited for evidence quality rather than adoption. The wiki's **first dataset-and-tooling-pipeline** artifact and first creator whose output is a mined corpus + companion CLI tools rather than a skill/plugin/framework.
- **What it is:** a pipeline that scrapes the full commit history of `SKILL.md`-equivalent files across 4 agent platforms (Anthropic Claude, OpenClaw, OpenCode, Hermes Agent) from ~5,900 public repos, packaging every commit-by-commit revision as `(before, after, intent)` diff triples — "existing public datasets capture *snapshots*; this one captures the **evolution**." Ships two companion tools: `skill_linter.py` (a rule-based, no-LLM linter whose rules are explicitly mined from real merged-commit PR titles, validated by running it back over ~665k skills — 61% trigger ≥1 finding) and `eval_curator.py` (a skill-patch eval harness with a baseline table showing bigger models win an LLM-judge score while *losing* lexical fidelity and introducing more rule-detectable defects than the historical gold).
- **New pages (6):** [[sources/SHL0MS--skill-diffs]] · [[creators/shl0ms]] · [[artifacts/projects/skill-diffs]] (the wiki's first dataset-pipeline project) · 2 concepts [[concepts/commit-history-as-training-data]] + [[concepts/imitation-vs-correctness-eval]] · 1 new proposed pattern [[patterns/quality-bar/defect-derived-validation]].
- **Pattern payload:**
  - **[[patterns/quality-bar/defect-derived-validation]] — new, proposed, founding example.** `skill_linter.py`'s rules are mined from what real maintainers actually fixed (PR titles like "fix YAML frontmatter," "update outdated model names"), then validated against the same corpus by measuring hit rates rather than asserted as comprehensive. Held to 1 example per the wiki's own promotion bar; candidate 2nd examples would be any other in-wiki linter/reviewer whose rules are documented as historically-derived (none currently are — flagged for the next linter-shipping ingest).
  - **[[patterns/behavioral/latent-vs-deterministic-split]]** +supporting sighting (new domain — a *dataset pipeline's* own quality tooling): `skill_linter.py`/`add_quality_score.py` are explicit "no LLM, no clone, no network" deterministic checks beside `llm_classify.py`/the Sonnet-judge eval as the latent counterpart.
  - **[[patterns/quality-bar/complexity-ratchet]]** +supporting sighting: the v0.1→v0.5 enrichment chain is additive and idempotent (each script owns one column, "must run last" ordering), so the dataset's quality floor rises release over release — the ratchet applied to a dataset rather than a codebase.
- **Findings (verified against the tree, not the prose):** `README.md`'s docstring claims `skill_linter.py` has "13 rules"; the current file defines 7 rule functions producing 17 distinct rule codes (`E000`/`E001`-`E003`, `W001`-`W006`, `I001`-`I008`) — neither count reconciles cleanly with "13," in the same family as the manifest/README count-drift this wiki has flagged on other packs (mattpocock 17-vs-21, CE 43-vs-51, pm-os 235-vs-237). Also: the GitHub repo is pinned at one commit while the dataset itself has iterated through v0.5 on the HuggingFace hub — pipeline-code and published-artifact versions run on independent clocks, noted on the source page.
- **Propagated:** `index.md` (sources/creators/projects/concepts rows + pattern-bullet updates) · `sources/_index` · `creators/_index` · `concepts/_index` · `artifacts/projects/_index` (+ a new candidate-queue row for **Hermes Agent**, the named downstream consumer, not yet ingested) · `patterns/_index` (new proposed pattern + 2 supporting-sighting citations) · `patterns/behavioral/latent-vs-deterministic-split.md` + `patterns/quality-bar/complexity-ratchet.md` (both edited in place with the new sighting) · `repos.manifest.tsv` + `.gitignore`.
- **REFLECT (Pass 13, in [[meta/self-improvements]]):** the defect-derived-validation pattern maps directly onto our own `wiki-doctor.py` — its checklist was authored from generic reasoning about wiki hygiene, not mined from what this wiki's own ingest/lint history has actually had to fix; added a LINT step (#18) instructing future LINT passes to mine `log.md`'s recurring defect classes as candidate new mechanical checks. Also recorded (embodied, no change): Hermes Agent's **Curator** feature — a background maintenance pass moving skills active→stale→archived — is a third-party product independently converging on this wiki's own LINT discipline; and the imitation-vs-correctness eval split maps onto QUERY step 4's existing "verify before recommending" rule (already embodied).
- **Open threads:** independently verify the dataset's scale claims (not downloaded, 8 GB) · does anyone's fine-tune actually clear the stated dual bar (`edit_dist_ratio` > 0.82 *and* `judge_overall` > 2.3)? · re-check HF download/star signal in 30 days (currently very low-traction) · is "curator model" (an aux model whose job is `(current-artifact, intent) → patched-artifact`) its own pattern once a 2nd example lands (Hermes Agent's Curator itself is the obvious candidate) · consider ingesting Hermes Agent's Curator directly for the 2nd example.
- ratchet: links +~45 · orphans +0 · pages +6 · patterns +1 proposed (defect-derived-validation) +2 supporting sightings (latent-vs-deterministic-split, complexity-ratchet — counts unchanged) · concepts +2 · creators +1 · 1 reflect entry (1 applied machinery change: LINT #18).

## [2026-10-23] ingest | HumanLayer collaborative agent platform and RPI

- Read the existing wiki's operating instructions, catalog, schemas, and relevant prior research before investigating `humanlayer/humanlayer` at `2f66a45b186d88488fa356862be0117db1ccae9f`. Added [[artifacts/projects/humanlayer]] and [[artifacts/plugins/humanlayer-rpi]]: **118 reusable-idea ledger entries** (36 product + 33 runtime + 3 UI-copy + 46 workflow/context), retaining minor portable choices and marking priorities. Overlapping layers mean this is not a claim of 118 independent discoveries.
- Added [[concepts/review-cost-aware-workflows]], [[concepts/artifact-centered-agent-context]], [[concepts/agent-control-plane]], [[creators/humanlayer]], and two **proposed** patterns: [[patterns/structural/authoritative-recheck-after-notification]] and [[patterns/quality-bar/revision-bound-review]]. Kept new patterns at one independent artifact; multiple modules do not manufacture confirmation. Propagated supporting/contrast links into existing entities, domain catalogs, master index, builder routing, and current inventory counts.
- [[sources/humanlayer--humanlayer]] registers **175 anchors covering 150 distinct source files**. Kept an independent, ignored evidence clone with `.git` and a full-SHA manifest entry. Verified all registered file ranges against that pinned revision. Dated repository attention metadata is not an adoption or effectiveness claim.
- Three focused investigators covered workflow/context, runtime, and product/quality. Independent same-family draft reviews corrected local-vs-shared review scope, V2 launch scope, local-finalizer ownership, normalized replay identity, command-name drift, and workflow-specific artifact precedence. The evaluation review found unused model-matrix options and dropped failed cases; the studies preserve these negative findings. Prompt policy, code, inspected tests, documentation, and inference remain distinct. No HumanLayer installation, application launch, test execution, model evaluation, security audit, or deployment verification was performed. No cross-family `analyses/` review is claimed.
- Delivery was prepared in an isolated snapshot because the research checkout already contained unrelated edits. Only changed/new research files and the evidence clone are copied back after baseline hash checks; no research commit, push, or source implementation change is part of this ingest.
- ratchet: links +693 · orphans +0 · patterns +2 proposed · new research pages +9 · reusable project schema +1.

## [2026-10-23] lint | HumanLayer ingest

- Ran `scripts/wiki-doctor.py` against the complete staging snapshot, including the new pages: **2,214 → 2,224 Markdown pages; score 50 → 50**. No new broken links, orphan pages, missing sections, or Gitlinks. Six catalog review dates were refreshed because their inventories were updated; older evidence dates were retained.
- Existing findings remain: **7 broken wikilink occurrences in captured Every articles**, **87 stale-reviewed pages**, **39 stale signal findings**, and **67 existing backlog entries**. The seven link occurrences are literal article content in `chain-of-thought-ai-can-help-you-make-big-life-decisions.md` (3), `chain-of-thought-gpt-4-a-copilot-for-the-mind.md`, `divinations-roams-road-ahead-2444209.md`, `superorganizers-how-to-build-a-digital-zettelkasten-344999.md`, and `superorganizers-the-fall-of-roam.md`. Proposed follow-up: teach the checker to distinguish quoted source syntax from wiki navigation rather than alter immutable article captures; refresh older evidence deliberately. No unrelated lint remediation was applied.
- Supplemented the doctor with checks for registered anchors, new/changed page links, pinned file/range integrity, 118 sequential/unique ledger entries, required sections, clean source checkout, and absence of accidental source Gitlinks. These are documentation/source-integrity checks, not executable product verification. Source-faithfulness review remained a separate judgment pass.

## [2026-10-23] reflect | Project evidence classes and guarantee boundaries

Applied [[meta/self-improvements]] entry 52: added [[_schemas/project]] and routed project investigations to it. The template requires explicit evidence classes, guarantee scope, and material code/docs conflicts, grounded in [[patterns/behavioral/evidence-gated-completion]] and [[patterns/behavioral/latent-vs-deterministic-split]]. This turns the ingest's recurring distinction—documented intent versus inspected implementation versus demonstrated outcome—into reusable research machinery without expanding the core harness.

## [2026-10-24] ingest | pstack engineering and verification toolkit

- Cloned `cursor/plugins` into `Sources/cursor-plugins` and preserved an independent ignored evidence clone at `sources/cursor--plugins-pstack/`, pinned to `9580c23696ac8d7abed0c166f2f9918800afb819` (pstack 0.15.32). Added the manifest row and citation map: 229 source-range anchors, 182 distinct files, 452 range entries. Scope is pstack plus relevant packaging, not all marketplace plugins.
- Added three artifact investigations (`pstack`, `poteto-mode`, `statechart`), two concepts (`verification-model-fidelity`, `evidence-calibrated-research`), Lauren Tan creator attribution, and the proposed `rerunnable-work-artifact` pattern. The three artifact ledgers preserve **255 portable lessons** (126 parent + 54 orchestration + 75 verification), with source/prompt/test/observation boundaries. Updated navigation, inventory counts, and reciprocal entity links. No pattern promotion; pstack supplies only narrower supporting evidence for revision-bound review and defect-derived validation.
- Preserved material limits: failed piped-help output, negative-duration type acceptance, missed broken skill links, Benny trigger-field mismatch, overwriteable verification records, local lock/inbox limits, and maintenance-ready versus forge-approved distinction. No live agent/provider/automation/merge workflow was executed.
- ratchet: wikilink occurrences **+949** · orphans **+0** · patterns **+1 proposed** · new wiki pages **8**. Duplicates are not counted as additional independent artifact examples.

## [2026-10-24] lint | pstack ingest

- New scope passes: registered source anchors and immutable blob line ranges; source/evidence checkouts clean; no new broken links, orphan pages, missing required sections, or gitlinks; `git diff --check` clean. Citation checker: 237 registered anchors, 182 files, 436 distinct permalink ranges. All newly created pages were staged only in the isolated validation checkout so `wiki-doctor.py` could include them; delivery leaves the user's index untouched.
- Wiki doctor: **2,232 Markdown pages**, score **50/100**, unchanged from baseline; inherited **7 broken-link occurrences**, **87 stale-review findings**, **39 stale popularity signals** remain. These were reported, not repaired during this ingest.
- Executed source checks: generator parity/docs checks pass; 21 JavaScript syntax checks pass; 44 offline statechart tests yield **43 pass / 1 fail** (truncated piped help); watcher/parser fixtures yield **52 pass / 0 fail**. A constrained orchestration run yields **8 pass / 13 fail**, including offline blockers and a temporary bootstrap attempt; no clean full-suite claim. Full TLC/PNG/provider integrations unrun. Source page records exact scope and negative probes.

## [2026-10-24] reflect | make citation verification rerunnable

- Applied self-improvement #53: dependency-free `scripts/check-source-citations.py`, source-schema/tooling route, and **11 passing fixture tests**. Checks map registration, missing explicitly supplied pages, immutable repository/revision identity, Git blob existence, and line bounds. Independent review caught example-text false positives and missing-page false negatives; dedicated negative fixtures now cover them.
- Ran the checker on both pstack and the prior HumanLayer source map. This mechanizes repeated source-map work while preserving semantic evidence review as judgment. It is an opt-in format-specific check, not a claim that the whole wiki or a cited software system is validated. Local research save only; no commit/push/PR requested for this ingest.

## [2026-10-27] query | engineering skill reuse study

- Inventoried 284 tracked skill paths across six local sources, excluding test fixtures and the Pstack generated harness copy; runtime variants and aliases are not independent capabilities. Added a draft comparison with direct-body findings, adoption candidates and an evaluation proposal. Deep semantic coverage is selective, not complete; no runtime trials or cross-family review performed.
- Found Gstack checkout/manifest revision drift and could not locate the expected PM OS Claude skills directory. No source refresh, source copying into a marketplace, install, commit or push performed.

## [2026-10-27] query | engineering skill review consolidation

- Corrected the earlier inventory to 281 nonfixture source paths across six repositories (three Gstack fixtures removed). Completed body-level semantic reviews with per-skill/family dispositions and selected dependency traces; added four review annexes and a source-hashed catalogue. Recovered the separate PM OS Cowork package: 235 files classified, with deeper selected workflow review, not equivalent full-body coverage.
- Corrected readiness, review mutation, runtime dependency, licensing and cost-metric assumptions. No source edits, installation, behavioral trials, commit or push. Analysis remains draft: same-family source reviews do not satisfy the cross-family publication gate.

## [2026-11-02] maintenance | shared Research workspace and remote source reconstruction

- Moved the existing repository intact from `Projects/Sidney/research` to `Projects/Research`, preserving uncommitted studies as drafts. Consolidated the former standalone source collection into ignored canonical `sources/<creator>--<repo>/` directories. Byte/mode/link comparisons confirmed HumanLayer and Cursor working copies identical; saved their original Git refs/history in ignored local bundles before removing duplicates. Old paths retain local compatibility links.
- Preserved the five existing Google Ads MCP hosting changes on `sidneyswift/google-ads-mcp` branch `research/vercel-snapshot-20261102`, commit `d0e24b8b79922dc05d4403f1e089f5ea096771fa`. Open Agents archive matched upstream `cf865e94de7729751c747171785b6ce57e7b178c` file-for-file, including modes and symlinks; restored Git metadata without replacing source files. No hosting/deployment behavior was tested or activated.
- Added portable `./setup.sh` reconstruction with full-SHA pins, selective restores, offline checks, preservation of existing work, and partial-download cleanup. Expanded the manifest to 18 repositories. Reconciled pre-existing Gstack revision drift by keeping the draft-study checkout and fetching its older cited commit as additional evidence. Purchased material and credentials remain excluded; those require separate authorized restoration.
- Validation: 20 local script fixture tests pass; local source check covers 18/18 pins. All 18 manifest repositories were independently downloaded from GitHub into a temporary test cache; Gstack's revised checkout plus historical evidence were separately verified. HumanLayer and Cursor citation maps pass structural checks (175 and 237 anchors respectively). These checks establish reconstruction and citation structure, not source-application behavior or approval of draft research conclusions.

## [2026-11-02] ingest | DeepSeek super-agent design, companion prototype and Kody

- Captured the complete rendered English machine translation of the 2026-11-01 DeepSeek essay and 13 in-body figures; recorded translation fidelity and dated engagement signals. Cloned the linked prototype at `6337fc823ce20251c8de8085948165c81aaa701e` and Kody at `9d96cfb916552b889ee8989027618b35ecd554ba`; preserved `.git`, ignored clones and full-SHA reconstruction rows.
- Added two project investigations, two concept pages, two creators, three citation pages, and confirmed [[patterns/behavioral/context-is-not-authority]] across two independent artifacts. Retained exhaustive portable-mechanism ledgers and propagated reciprocal links/catalogs/builder routes. Dedup distinctions against agent-control-plane, authoritative-recheck and latent/deterministic are explicit. No `analyses/` publication or cross-model evaluation claimed.
- Preserved material limits: essay results concern synthetic scheduling, not coding quality; prototype is not full essay/internal deployment; OS-user execution is not Mandate containment; Kody hidden credentials do not make approved API operations harmless; keyed run replay and workflow retries do not guarantee exactly-once external effects. Source tests inspected only; no installation, provider account, credentials, execution-context enablement, deployment or source-app test execution.
- ratchet: wikilink occurrences **+423** (before this log entry) · orphans **+0** · patterns **+1 confirmed** · new core research pages **10**. Source clones remain read-only evidence; local wiki work is uncommitted.

## [2026-11-02] lint | persistent agents ingest

- [[meta/2026-11-02-persistent-agents-ingest-lint]] records scope, validation and file-level inherited findings. Both GitHub source maps pass structural citation checks; the scoped three-source anchor check is clean; 20/20 clone pins ready; new clones clean; whitespace check clean.
- Doctor: **50/100 unchanged**, 2,251 Markdown files in tracked+new overlay; inherited 7 broken links, 87 stale review dates and 39 stale signals. No new broken links, missing sections, orphans or gitlinks. New verification TODOs remain explicit rather than guessed. No unrelated lint auto-fixes.

## [2026-11-02] reflect | context versus authority in project investigations

- Applied self-improvement #54 in [[meta/self-improvements]]: [[_schemas/project]] now asks for context-delivery, authority-basis, enforcement and recovery/revalidation boundaries. Grounded in the two new studies and [[patterns/behavioral/context-is-not-authority]]; complements existing evidence classes without enlarging the harness.

## [2026-11-02] maintenance | publish persistent-agent research

- Prepared the DeepSeek/Kody ingest on `codex/deepseek-kody-research` for the user-requested commit, push and merge. Staged checking exposed ten whitespace-only lines carried by the rendered article table; preserved the immutable capture and scoped the whitespace gate to authored wiki material. Citation and link checks remain clean within the ingest scope; inherited health findings remain recorded.

## [2026-11-02] query | conversation learning project and reusable feedback data

- Created [[projects/conversation-learning/README]] with [[projects/conversation-learning/data-contract]], [[projects/conversation-learning/review-protocol]] and a clearly synthetic JSON example. User brief captured at [[sources/sidney-swift--conversation-learning-brief#requirements]]. Existing related pages extended rather than creating overlapping concepts.
- Design covers immutable evidence, interventions, cross-chat task episodes, lessons, permissions, hindsight boundaries, review, holdouts and multiple derived uses. Seeker SOW remains a suggested pilot, not reviewed evidence; no private chat/contract copied, model trained, collector deployed or provider upload performed.
- Reverified the pinned skill-diffs gold caveat and defect-derived linter header. DPO/process-supervision abstract pages checked as further reading only, not full paper ingests or evidence that the proposed collaboration dataset works.
- ratchet: new linked internal project pages **4** plus **1 source citation page**; cross-references added to four existing research pages and navigation. Orphan/broken-link deltas checked after edits. No new pattern promotion.

## [2026-11-02] reflect | research-to-build project surface

- [[meta/self-improvements]] records the applied internal-project navigation and canonical-data design, grounded in existing wiki patterns. Compounding budget: explicit data/review contracts are more useful now than additional generic concept pages; importer and export scripts wait for one real pilot to expose format and evidence gaps.

- Scoped verification: tracked + new Markdown overlay **2,257 pages**, health **50/100 unchanged**, **0 new broken links, orphans, missing sections or gitlinks**. New project source anchors resolve; synthetic JSON parses; `git diff --check` passes. Inherited wiki findings remain untouched.

## [2026-11-02] ingest | conversation learning pilot — commercial redline collaboration

- User requested a real extraction from the chat **Seeker SOW**. Reviewed 40 paginated turns: 32 November 2 turns and eight immediately preceding October 21 turns. Older chat history remains unread. [[sources/codex--commercial-redline-pilot]] preserves sanitized observations and locators; private projections/selected commands are staged outside Research with hashes and owner-only modes, not in a production or backed-up corpus.
- Added [[projects/conversation-learning/pilots/commercial-redline-001/README]], 23 structured records (capture, tasks, episodes, ten interventions and eight lesson candidates), and four synthetic development probes. Distinguishes failure, clarification, prior approval, changing intent, observed tool defects and successful controls. No original legal text or commercial numbers copied to repo; no legal correctness assessment, private-artifact mutation, message send, provider upload, training or model behavior evaluation performed.
- Source checks support conversational sequences and a masked subprocess assertion, not the independently verified correctness of reported contract/workbook repairs. Original case and derived probes are development evidence, not holdouts. No pattern promoted.
- ratchet: linked source citation + sanitized evidence snapshot + pilot page + two structured datasets + structural validator; cross-references extended across project navigation/contracts and three existing research pages. Quality checks recorded below.

## [2026-11-02] reflect | extract observable corrections without hindsight labels

- Applied capture/annotation/review refinements and the record-lineage checker; [[meta/self-improvements]] records grounding and limits. Compounding budget: improve evidence fidelity and structural checks before adding more generic pages or proposing a full collector.

- Pilot verification: 27 structured records pass envelopes/lineage/source-anchor checks; deliberately broken lineage is rejected. All saved private projection hashes and annotated turn/item IDs resolve. Wiki doctor tracked+new overlay: **2,260 pages**, health **50/100 unchanged**, **0 new broken links, orphans, missing sections or gitlinks**; inherited findings untouched. Whitespace checks clean. ratchet: new pilot/source-page wikilink occurrences **+31** (additional backlinks in existing pages excluded from this count) · orphans **+0** · patterns **+0**. No model evaluation executed.

## [2026-11-02] ingest | frozen accessible-chat conversation-learning corpus

- Completed [[projects/conversation-learning/runs/all-chats-20261102/README]]: **506 discovered, 498 model-reviewed, eight documented gaps, zero pending**. Scope: 494 local Codex roots plus 12 ChatGPT chats exposed by current tools; not an account-wide ChatGPT completeness claim. Internal subagent/guardian sessions inventoried as supporting evidence. Raw projections, title mapping and consolidated reviewer shards remain private outside Research; captures are frozen and owner-local, not a configured backed-up corpus.
- Added 786 intervention annotations, 640 scoped lesson candidates, 18 curated findings, eight longer episodes, 11 provisional task families and 14 synthetic development probes. [[projects/conversation-learning/runs/all-chats-20261102/learnings]] summarizes narrow checks and holistic mechanisms. Counts include reported agent corrections and changing requirements, not only confirmed human-identified failures. Canonical reviews generate annotation views and the catalog without parallel facts drifting.
- Reviewed ordinary dialogue throughout. Seventy-seven imported-history cases inventory every tool occurrence and inspect claim-supporting/user-facing payloads with explicit limits; large catalog/schema payloads are not falsely claimed as fully read. Exact repeated instruction bodies can be read once with occurrence/hash provenance. Attachments, hidden context and historical provider correctness remain bounded by capture/review limits.
- All labels remain model-authored, human-unreviewed, development-only, private-analysis-only and training-ineligible. No provider upload, training, executed model evaluation, global skill installation or publication. No new confirmed pattern.

## [2026-11-02] reflect | make conversation review structurally checkable

- Applied the provenance/contract refinements and capture, review, factoring, consolidation and derived-view tools recorded in [[meta/self-improvements]]. Final QA caught and fixed silently dropped optional recorder annotations/restrictions; the recorder now rejects unsupported fields. Removed three invalid secondary locators before the completion check passed. Compounding budget favors reproducible evidence checks over adding generic rules.

- Final verification: capture hashes, exact message-ID multisets, source locators and derived annotation lineage pass with **zero pending**; 1,477 derived records checked. **Nine** synthetic integrity tests and the 27-record pilot validator pass. A fourth occurrence of the same invalid secondary locator was removed from its canonical annotation, and the view builder now rejects unknown explicit locators instead of silently dropping them. Privacy-pattern scan found zero email, credential-token or private-user-path hits across 21 new project/evidence files; this is a bounded check, not a universal disclosure guarantee. `git diff --check` passes.
- Wiki doctor tracked+new overlay: **2,265 pages**, health **50/100 unchanged**; seven inherited broken links, zero new broken links, orphans, missing sections or gitlinks. No unrelated lint repairs applied. ratchet: new run/source-page wikilink occurrences **+553** · orphans **+0** · patterns **+0**. All work local and uncommitted.

## [2026-11-02] query | initial intent versus joint exploration

- Extended [[projects/conversation-learning/runs/all-chats-20261102/learnings]] after checking pilot decision evolution and five canonical chat observations. The earlier failure-focused synthesis cannot establish how much dialogue was specification versus exploration. No consistent corpus-wide opening-intent/phase labels or defensible percentage exist.
- Preserved concrete counterexamples: later clarified approval policy, user-origin numerical terms and reconsidered authorized edits; evolving planner requirements and messaging audience policy. Proposed phase-level classification and earliest-requirement provenance before any quantified claim. This adds a bounded qualitative finding, not 498 newly adjudicated intent labels or a training-ready dataset.

## [2026-11-02] query | finding unknowns before intent reclassification

- Applied the explicitly requested flex-finding-unknowns skill's blindspot pass to existing contract/protocol, pilot and canonical annotations. Added [[projects/conversation-learning/classification-discovery]] with six landmines, four missing concepts, five open questions, six core classification axes, conditional detail, 16 edge cases and a revised work order.
- Local structure audit: all 786 interventions have message links but unset normalized decision cutoffs/targets; 49 derive from observed agent corrections, not direct human feedback. All 640 lesson candidates remain chat-level. These are bounded structural observations, not independent validity or prevalence results.
- Proposed improvements prioritize information availability, decision provenance, productive exploration, justified disagreement, recovery/recurrence, selection denominators and additive rubric revisions. Proposed 24-window calibration is deliberately varied, not representative. Discovery changes no corpus labels, permissions or training eligibility; original reclassification authorization is preserved.

## [2026-11-02] ingest | Philipp Schmid — Code Mode

- Captured [[sources/philschmid--code-mode#root]] (published 2026-11-01): rendered article, code examples and two diagrams. Extended [[concepts/code-mode-capability-interface]] after subject/mechanism/role overlap review; added [[creators/philipp-schmid]] and propagated to Kody, dynamic workflows, OpenAI and two existing patterns plus indexes.
- Distinguished typed composition, output emission, host state and per-call authority. Article examples were not executed; adoption, Factory benchmark/spend claims, API/model identifiers and production isolation remain unverified. No new implementation counted and no pattern promoted.
- Quick REFLECT: selective mechanical execution is already embodied; recorded in [[meta/self-improvements]]. Compounding budget favors primary evidence validation over adding duplicate pages or speculative harness rules.
- ratchet: wikilink occurrences +57 (excluding this log entry) · orphans +0 (new pages linked from indexes and concept) · patterns +0. Local and uncommitted; verification results follow.
- Verification: doctor including this ingest’s three new Markdown files remains **50/100**, with zero new broken links, orphans, missing sections or gitlinks. All article citation anchors resolve; both PNG signatures pass. Existing Kody structural citation check: 21 anchors / 27 line ranges, zero errors. `git diff --check` passes. Inherited health findings were left unchanged.

## [2026-11-02] ingest | intent classification — 24-window calibration

- Continued the authorized second pass using [[projects/conversation-learning/runs/intent-pass-20261102/README]] and rubric revision 2. Read 24 deliberately selected source windows across nine corpus chats plus the SOW pilot, including expanded earlier-context evidence; added model-authored six-axis annotations, generated catalog/summary, eight-case human-review queue and an honest 506-source coverage ledger.
- Separated prior action, feedback and repair after catching a calibration framing error that could evaluate the corrected answer instead of the original action. Preserved the earlier calibration privately with hashes; froze original first-pass ledgers byte-for-byte. New labels distinguish no established violation, non-violation activities and uncertain reported incidents without erasing source observations or claiming a corpus-wide rate.
- Two concrete intent questions sent for human calibration. Eight source gaps remain; nine chats have selected windows only and 489 reviewable chats still need phase classification. No full-corpus second-pass completion, human adjudication, training target, provider upload or behavior improvement is claimed.

## [2026-11-02] reflect | keep original action distinct from its repair

- Grounded in [[patterns/quality-bar/revision-bound-review]], [[patterns/quality-bar/defect-derived-validation]] and the observed calibration correction. Added exact source/window/rubric checks, temporal violation gates and negative controls, including a test that a repair cannot replace the prior action. Model interpretation stays separate from structural validation. Compounding budget: preserve evidence and improve annotation machinery before widening uncertain labels.

- Calibration verification: 24 annotations pass source/window/rubric identity, original-baseline preservation and temporal checks; seven synthetic integrity tests pass. New run links resolve and scoped privacy-pattern scan finds zero email/credential/private-user-path hits. Doctor overlay: 2,272 pages, health 50/100 unchanged, seven inherited broken links, no new broken links/orphans/missing sections. Whitespace clean. ratchet: new run wikilink occurrences **+34** · orphans **+0** · patterns **+0**. Full-corpus phase classification remains pending, explicitly separate from first-pass completion.

## [2026-11-03] query | Code Mode interface — actual Kody registration

- While applying existing agent/harness research to Flex Stack, followed additional source paths at the unchanged Kody pin. Corrected [[artifacts/projects/kody]], [[concepts/code-mode-capability-interface]] and [[sources/kody-hq--kody#mcp-surface]]: actual MCP registration is `search`, `execute`, `api`; direct single-operation dispatch is distinct from composed execution. No benchmark, source refresh, installation or live tool listing was run.
- Current primary Cloudflare Code Mode articles/docs were checked for the Flex application brief; their full wiki ingestion remains open. The generic correction changes no Flex permissions or runtime. Scoped validation results are recorded below after verification.

- Code Mode correction verification: 22 registered anchors, 152 wiki citations, 24 source files and 30 pinned line ranges pass the scoped citation checker; whitespace checks pass. These are structural checks, not a runtime benchmark or proof of semantic correctness. Existing unrelated working changes and raw sources were preserved.


## [2026-11-03] query | Executor upstream refresh

- At Sidney's explicit request, fast-forwarded the clean Executor source clone from `9c67fd54e2ade308a925e5b956d99b132b4df98a` to `3cf6e54659cb34ac731fe3cf747ca139be769b93` with `git pull --ff-only origin main`: 139 commits, 703 files changed. Updated only its manifest row, retaining the old commit as historical evidence for the earlier Flex source review. Raw application files remain upstream-owned; no dependencies installed or source tests/apps executed.
- Relevant source changes: [search/invoke passthrough mode](https://github.com/UsefulSoftwareCo/executor/commit/3c263d758), [DCR registered-scope coverage](https://github.com/UsefulSoftwareCo/executor/commit/56aec8bd1), [OAuth token-destination restrictions](https://github.com/UsefulSoftwareCo/executor/commit/c03c9adc1), account-scoped policies and cross-session resume authorization fixes. Both Code Mode and direct JSON invocation remain useful comparison surfaces; this refresh is not a claim that Flex implements those upstream paths.
- The QuickJS adapter package is now 1.6.11. Its runtime implementation did not change in this range; its changelog lists codemode-core dependency propagation. A kernel result-type change adds optional successful tool-path reporting (`toolPaths`). The full SDK/MCP host has materially more changes. No Flex package upgrade, deployment, OAuth grant or live-provider acceptance was performed. Detailed Flex impact remains in its owning MCP rollout record; a full reusable Executor artifact/citation study is still a wiki gap.

## [2026-11-04] query | business platform API design

Compared business naming, retrieval, commands, long-running workflows, and uncertain future reuse. Existing agent lifecycle/vocabulary pages did not cover HTTP API contracts; added [[concepts/business-platform-api-design]], linked back from five related pages. Illustrative routes and deployment choices are labeled as our synthesis, not universal standards or tested implementation.

## [2026-11-04] ingest | primary API design guidance

Captured nine rendered-text primary sources: Google AIP 121/136/151; Microsoft domain analysis, CQRS, asynchronous request-reply, and REST API design; AWS retry/idempotency guidance; IETF RFC 9110. Added nine citation pages, four publisher pages, catalog/index entries, and lifecycle/vocabulary/capability cross-links. No source applications run, no live platform changes. Snapshots retain text; layout and diagram images are outside evidence relied on. ratchet: links +179 (wikilink occurrences) · orphans +0 intended, checked in scoped validation · patterns +0 (documentation agreement is not two inspected artifacts).

## [2026-11-04] reflect | stable wiki operation boundaries

Recorded an embodied reflection in [[meta/self-improvements]]: current QUERY/INGEST routing already separates lookup from source mutation. Compounding budget: no extra template or script promoted; this is the first API research pass and no repeated wiki move was established. Cross-link the reusable concept instead of growing the harness.

## [2026-11-04] lint | API design additions (scoped)

Validated 23 new files with the wiki doctor using a temporary Git index; the user's real index was unchanged. All new-page wikilinks and registered source anchors resolve; all nine immutable snapshot hashes match. Doctor before/after: 50/100, 2,251→2,274 pages, no added findings, no orphan or missing-section findings. Existing failures remain: imported `articles/every/` text contains seven unresolved link occurrences, and older schemas/catalog pages have stale review/signal dates. Suggestions: review imported links as quoted evidence versus real wiki links; review stale pages before refreshing dates. No unrelated lint fixes applied. Scoped semantic review checked resource/action conventions, HTTP safety, asynchronous lifecycle, retries, and evidence-versus-proposal boundaries. `git diff --check` passes after removing trailing blank lines introduced by this pass. Status: success for scoped additions; whole-wiki health remains below target.

## [2026-11-04] query | designing APIs for agents — research group

Created [[projects/designing-apis-for-agents/README]] as a growing navigation/research charter under the existing internal-project layout. Grouped the business-platform API foundation, Code Mode, control-plane, durable-runtime, and domain-vocabulary nodes; added an evidence map, eight research tracks, future investigations, and contribution guidance. Findings remain on their owning pages; no new factual source claims or confirmed patterns added. Registered in project/root indexes and linked back from the two central concepts. This is a local wiki group, with no external publication or new chat created.

## [2026-11-04] ingest | frontier and business API design — nine systems

Extended [[projects/designing-apis-for-agents/README]] with OpenAI, Anthropic, Business Central, SAP sales, Salesforce, Cloudinary, Gusto, ftrack and Stripe case studies. Captured 59 named text snapshots representing 58 distinct official documentation/article/abstract pages, plus preserved Toolformer v1 PDF and capture manifests; eleven source citation collections. The prior nine API foundation sources remain separate. Source authority/version and no-runtime boundaries are explicit. Added eight publisher/research-author pages, the learning/evolution concept, shared indexes and entity backlinks. No APIs, SDKs or business actions executed. ratchet: links +804 (wikilink occurrences introduced before this log entry) · orphans +0 intended, scoped checks recorded below · patterns +0 confirmed.

## [2026-11-04] query | frontier and business API design comparison

Added [[analyses/frontier-and-business-api-design]] as a **draft** comparative synthesis and [[concepts/agent-api-learning-and-evolution]] for training mechanisms, controlled tests and conditional 2027-11-04/2031-11-04/2036-11-04 scenarios. Case studies preserve distinct provider generations and completion/authority levels. Same-family independent reviews found no <=3 blockers; applied a more direct Gusto processing citation, ftrack local-state provenance example, and more precise Toolformer/client wording. Cross-family review required by [[analyses/_eval-rubric]] is not available from the current reviewer tools, so publication gate is not claimed and draft status remains.

## [2026-11-04] reflect | reusable API case-study contract

Applied [[_schemas/api-case-study]] after the same investigation structure repeated across nine systems. Captures exact effects, ownership, lifecycle, authority, concurrency, freshness and compatibility; requires recording extraction gaps and guarantee boundaries. Routing/project schema/hub registration and a definition of done ship together. Compounding budget spent on a reusable review structure rather than a new speculative pattern taxonomy.

## [2026-11-04] lint | frontier/business API research batch

Scoped link/registered-anchor and required-section checks pass for the new wiki pages. Verified 60 captured-file hashes (59 text snapshots plus the preserved paper PDF). Wiki doctor through a temporary Git index: 2,251→2,366 Markdown pages; score 50→50; no added findings, orphan or missing-section findings. Prior unrelated imported-link/staleness findings remain untouched. The user's real index was verified unchanged; no source snapshots edited. `git diff --check` passes. Judgment review checked source-version separation, hidden effects, authority, nested/completion semantics, documentation conflicts, training-data uncertainty and alternative futures; no new confirmed pattern inferred. Analysis peer review is same-family only (lowest dimension 4/5), so cross-family publication gate remains pending and the synthesis stays draft. Scoped research status: success; no live platform or agent-usability verification claimed.

## [2026-11-04] ingest | Shopify business APIs and agent commerce

Added [[artifacts/projects/shopify-api]] as the tenth case study with sixteen immutable official documentation captures across two citation collections and [[creators/shopify]]. Covers merchant/Admin GraphQL, async bulk reads, scoped idempotency, version/grant drift, UCP profiles/catalog/cart/checkout/order, WebMCP and developer toolkit context. Recorded auth-intro/matrix, raw-update/CLI shorthand and Admin guide/reference tensions without altering snapshots. Added [[patterns/composition/negotiated-capability-intersection]] as **proposed**, one documented system. Updated hub/indexes, synthesis (still draft) and related entities. No live APIs, purchases, installations or credentials used. ratchet: links +199 (wikilink occurrences counted from new wiki pages and inserted blocks) · orphans +0 intended, checked below · patterns +1 proposed / +0 confirmed.

## [2026-11-04] reflect | declared, negotiated and callable API capabilities

Refined [[_schemas/api-case-study]] using Shopify’s documented profile intersection, separate trust/action permissions and WebMCP toolchange behavior. Discovery now records three capability sets and refresh triggers; grounded change logged in [[meta/self-improvements]]. Existing schema adequate for the rest of the study, so no extra operation/tooling added.

## [2026-11-04] lint | Shopify API addition

Verified all sixteen immutable snapshot hashes, new-page wikilinks/registered source anchors, artifact required sections and proposed-pattern sections/status. Temporary-index wiki doctor: 2,366→2,387 Markdown pages, score 50→50, no added findings or orphans. Prior unrelated findings unchanged; real Git index unchanged; `git diff --check` passes. Same-family scoped review found no blocking factual issues (lowest dimension 4/5); incorporated CLI/raw-payload tension and discovery three-set refinement. Comparison remains draft under existing cross-family gate. Scoped ingest status: success; live behavior, general availability and agent usability remain untested.


## [2026-11-04] ingest | MCP core, official extensions and OpenAI host extensions

- Added [[concepts/model-context-protocol]], [[concepts/mcp-extension-architecture]], [[concepts/skills-over-mcp]], [[concepts/mcp-enterprise-managed-authorization]], [[artifacts/projects/mcp-apps]], [[artifacts/projects/openai-mcp-extensions]] and [[creators/model-context-protocol]]. Four citation maps back 54 immutable document captures plus OpenAI repo `9e6d418`; manifest/ignore, domain/root indexes, inventory and entity/pattern backlinks updated. No source application or provider flow executed.
- Preserved modern core `2026-07-28`, stable Apps wire `2026-01-26`, SDK and host versions separately. Recorded unresolved Server Cards stage, obsolete Skills spec links, ID-JAG draft pair, auth endpoint/revocation and client-secret example disagreements. Review corrected data-channel conflation, state-handle scope, Elicitation classification and MRTR caching wording.
- ratchet: links +407 (distinct file→wikilink-target edges in new pages and this ingest’s additions) · orphans +0 · patterns +0; existing negotiated-capability pattern stays proposed.

## [2026-11-04] query | MCP capabilities, apps, identity and build choices

- [[analyses/mcp-and-extensions]] connects the new evidence to Kody, Shopify and HumanLayer/control-plane research and proposes a version-qualified pilot. Three independent same-family reviewers scored every rubric dimension at least 4/5; corrections applied. Synthesis stays **draft** pending the unavailable cross-family gate; no runtime recommendation is represented as verified support.

## [2026-11-04] lint | MCP ingest scope

- [[meta/2026-11-04-mcp-ingest-lint]] records citation/range/hash/link verification, reviewer findings and next evidence. All 54 capture hashes/sizes and 38 OpenAI immutable line ranges verify. Disposable-index doctor 2,407→2,465 Markdown pages, score 50→50, no added findings; real index unchanged. Inherited seven imported-article link occurrences and stale metadata remain; no new broken links/orphans/missing sections/gitlinks. No inherited findings auto-fixed.

## [2026-11-04] reflect | Versioned protocol evidence and capture verification

- Applied [[patterns/quality-bar/revision-bound-review]] and [[patterns/behavioral/context-is-not-authority]] to [[_schemas/source]]: separate core, extension wire/stage, SDK, host/build and exercised behavior; trace model/host/view disclosure. Skillified repeated hash checks as `scripts/check-document-captures.py`, documented through existing INGEST/tooling routes; eight temporary corruption/receipt scenarios passed. See [[meta/self-improvements]].
- Compounding budget: one existing schema refinement and one reusable read-only integrity checker; no new operation, duplicated template or speculative confirmed pattern. Terminal state **success** for source/wiki work; cross-family synthesis review and actual host/auth acceptance remain explicitly open.

## [2026-11-04] query | Executor general capabilities

- Traced the existing pinned clone at `3cf6e5465`: plugin-produced tool definitions, per-connection persisted catalog, keyword discovery/exact description, lazy sandbox path/args proxy and host policy/credential dispatch. Added [[sources/rhys-sullivan--executor]] and extended [[concepts/code-mode-capability-interface]]; seven registered anchors and 15 immutable source ranges pass structural checks. Public helper package compatibility and consuming-app enforcement remain separate qualification. No source app or provider was executed.

- Follow-up: isolated public OpenAPI package fixtures and Flex MCP PR #66 qualified compiler/request-builder reuse behind consuming-app enforcement. Added the chained/escaped parameter-reference lesson; source citation structure still passes. No provider or actual-client success is inferred from those fixtures.


## [2026-11-04] query | MCP Apps implementation and component reuse

- Reviewed Research MCP and all six MCP studies plus their synthesis for Flex's desktop-first UI direction. Captured four current official OpenAI guides/policies and two exact public npm metadata records without replacing original evidence; the follow-up hash receipt records all six.
- Extended [[artifacts/projects/mcp-apps]] and [[artifacts/projects/openai-mcp-extensions]] with component-versus-full-page reuse, app-only versus model tool inventories, outer-tool rendering and current source discrepancies. Registry metadata confirms publication but not a working combined SDK installation. Updated the stale MCP consumer routing row in `for-builders.md`; no new wiki node or promotion of the draft synthesis.
- No package installation, host connection, OAuth exchange, deployment or business operation was performed. Flex-specific architecture and candidate module choices stay in Flex Stack.

## [2026-11-03] ingest | tibo.dog — executable engineering principles

- Pulled `origin main` in `sidneyswift/research` (fast-forward `f69f7e7` → `258b514`) before ingestion. Added [[sources/poteto--tibo-engineering]] and [[artifacts/projects/tibo-dog]]: full `note_tweet.text`, parent announcement, four visually inspected images with hashes, and dated game-home/About captures. Ordinary API text was truncated; the full post contains 14 bullets.
- Extracted 16 portable principles with adoption triggers/limits, including defect → guard, path-scoped lint, subsystem formal checks, deterministic replay, server-side recomputation, payload budgets, outcome-driven headless tuning, procedural assets and distribution-aware design. Connected creator, pstack/poteto-mode/statechart, verification fidelity, durable execution and three existing patterns. All game implementation/performance claims remain author reports; no game code, model checker or benchmark ran.
- Kept [[patterns/quality-bar/defect-derived-validation]] proposed with one full corpus-scale example: a local issue-to-lint loop does not establish measured corpus validation. Preserved the post's ten-language claim and the later site's 27-language description separately.
- Validation: staged whole-wiki doctor checked 2,255 pages, score 50/100 unchanged; zero new broken links, orphans, missing sections, stale findings or gitlinks. Existing backlog: 7 broken links, 87 stale-review entries, 39 stale-signal entries. Targeted check passed 89 added unique page→target links, including 51 registered source-anchor references; four asset hashes, snapshot line bounds, 14 source bullets and 16 extracted principles verified. Authored-file whitespace check passed; immutable raw captures retain upstream formatting. Ratchet: links +89 (unique per page, excluding raw captures) · orphans +0 · patterns +0 (three existing pattern comparisons extended). Terminal state: success for the requested author-report ingestion; game implementation/runtime validation remains explicitly unverified.

## [2026-11-03] reflect | complete social-source evidence

- Applied [[patterns/behavioral/evidence-gated-completion]] to source acquisition: [[_schemas/source]] now checks expanded text, relevant conversation context, meaningful attachments and separately dated linked pages. Grounded in the actual truncated preview and image-only counterexamples; ledger entry 55 in [[meta/self-improvements]]. No new agent workflow or speculative validator built.

## [2026-11-03] ingest | verification over abstract adversarial review

- Preserved [[sources/poteto--verification-over-adversarial-review]] as the supplied screenshot, hash and visible-text transcription. Original post URLs/publication dates remain unknown (bounded X lookup unauthorized; public search empty). No private conversation metadata was published.
- Added principle 17 to [[artifacts/projects/tibo-dog]]; canonical operational synthesis in [[concepts/review-cost-aware-workflows#principle-verification-over-abstract-adversarial-review]]. Updated creator, toolkit/skill qualification, verification-fidelity and evidence-gating links, indexes and inventory. Kept the pinned pstack source intact: reported reduced Interrogate usage is not verified removal.
- Validation: 50 added unique page→target links checked, including 21 registered source-anchor references and 9 section-heading references; screenshot SHA-256 and 17-principle/36-source counts verified. Staged wiki doctor checked 2,257 pages, score 50/100 unchanged, with zero new broken links, orphans, missing sections, stale findings or gitlinks. Whitespace check passed; earlier immutable game captures unchanged. Ratchet: links +50 (unique per page, excluding raw capture) · orphans +0 · patterns +0. Terminal state: success for screenshot-scoped ingestion; canonical post URLs/dates and current-package change remain explicitly unverified.

## [2026-11-03] reflect | verification-budget routing

- Added a focused `for-builders.md` route to the existing canonical principle and fidelity concept; recorded in [[meta/self-improvements]]. The evidence loop here is source/readback plus mechanical link checks, not speculative review fan-out. No new validator or installed skill change was needed.

## [2026-11-04] ingest | persistent domain orchestrator plus sandboxed factory

- Added [[sources/mattpocock--domain-orchestrator-factory]] with the supplied screenshot, SHA-256 and visible-text transcription. Original URL/publication date unavailable; a bounded public lookup returned no result. The screenshot describes a possible trial, not a demonstrated deployment.
- Extended [[concepts/agent-control-plane#principle-persistent-domain-orchestration-with-sandboxed-execution]] with the six-part principle: one-domain continuity, separate worker lifetimes, explicit CLI control, real isolation, retrospective/recurring-work loop and plain-language human steering. Linked super-agent architecture, execution-durability limits, Matt's creator/pack pages and indexes. Did not attribute Matt's proposal to the tibo game or alter pinned skill inventories.
- Validation: 39 added unique page→target links checked, including 17 registered source-anchor references and 9 section-heading references; screenshot SHA-256 and 37-source/20-concept counts verified. Staged wiki doctor checked 2,259 pages, score 50/100 unchanged, with zero new broken links, orphans, missing sections, stale findings or gitlinks. Whitespace check passed; tibo page and earlier raw captures unchanged. Ratchet: links +39 (unique per page, excluding raw capture) · orphans +0 · patterns +0. Terminal state: success for screenshot-scoped proposal ingestion; canonical post URL/date and runtime outcomes remain unverified.

## [2026-11-04] reflect | domain-orchestrator builder route

- Added the canonical architecture-principle route to `for-builders.md`, distinguishing proposal from implementation evidence and linking durability limits; recorded in [[meta/self-improvements]]. No new runtime, cron, agent or installed skill changes were needed.

## [2026-11-04] ingest | Ankur Goyal — The Trace Lake

- Added [[concepts/trace-lake]] with 18 portable principles: queryable execution history, cohort investigation, reproducibility context and focused recurring evals. Connected verification-first review, persistent orchestration, compounding, model fidelity and existing quality patterns without promoting proposed patterns. Added Ankur Goyal and Braintrust creator pages.
- Preserved [[sources/ankrgyl--trace-lake]]: all 34 article blocks, both embedded SQL examples, official post metadata, full public-mirror JSON, inspected title cover and eight linked primary-page captures. Separated author/vendor assertions from executed evidence; recorded retention-window, inference-residency, query-grain, benchmark-scope and automation-lifetime limits. No product or benchmark was run.
- REFLECT applied: builder route for production-trace → evaluation work, recorded in [[meta/self-improvements]]. Validation: 34/34 text/atomic blocks preserved, 2/2 SQL blocks exact, 16 captured asset hashes verified, new wiki links/anchors resolve, staged whitespace check passes. Doctor remains 50/100 with zero new findings (existing link/staleness debt unchanged). Inventory: 21 concepts, 16 creators, 38 sources.
- ratchet: links +91 · orphans +0 · patterns +0 (existing patterns compared; no promotion).

## [2026-11-04] ingest | Skill++ — lifelong skill routing

- Added [[concepts/lifelong-skill-routing]] and [[creators/hanrong-zhang]] from [[sources/zhang--skill-plus-plus]] (arXiv 2611.00544v1). Read all 20 pages, references and Appendices A–C; inspected the method diagram, error chart and result tables. Distilled 21 portable lessons, with method details, baselines, random-addition comparison, plasticity, ablations and native-harness limits.
- Kept the headline 36.4%→76.3% full required-skill coverage separate from the smaller random-stream effect and the distinct +4.0/+0.7-point hidden-test pass gains. Reported experiments are not independent replication; no author implementation release was located in the bounded source/search pass.
- Preserved 31 full-source/derived evidence files locally with hashes and version-pinned restoration instructions; the public repository contains original synthesis and provenance, not the full paper. Updated routing, authoring, invocation, evaluation, trace-loop and model-provider cross-links; existing pattern counts/statuses unchanged.
- Validation: 20/20 PDF page extractions match readback; all 31 capture hashes match; 21-principle and 22-concept/17-creator/39-source inventories verified. New links and registered source anchors resolve. Staged doctor remains 50/100 across 2,272 Markdown files, with no new findings (existing line-offset shifts normalized); whitespace checks pass. Ratchet: links +96 (unique page→target) · orphans +0 · patterns +0. Terminal state: paper ingestion complete; experimental replication remains unperformed.

## [2026-11-04] reflect | routing-neighborhood evidence

- Applied a library-relative routing check to [[_schemas/skill]] and a targeted consumer route in `for-builders.md`; grounded in [[concepts/lifelong-skill-routing]], [[patterns/composition/resolver-routing-table]] and [[patterns/quality-bar/complexity-ratchet]]. Recorded in [[meta/self-improvements]] Pass 21. Installed skills, production routing and runtime infrastructure unchanged.

## [2026-11-04] ingest | NVIDIA Auto-Ontology

- Added [[artifacts/projects/auto-ontology]] and [[creators/nvidia]] from two pinned source repositories: [[sources/nvidia--auto-ontology]] at `caced11e69e19663dfa0f73778dbecbcb71e87a0` and [[sources/nvidia--auto-ontology-eval]] at `ec41b2c5b795637759297b90c1d19b42693200f9`. Source clones remain ignored, restorable evidence; citation maps and dated GitHub/structural metadata are committed.
- Extracted 26 portable principles covering business question/measure/relationship contracts, parallel extraction with ordered mutation, curated MCP, caller identity, evidence-bearing answers, bounded recovery, exact publication readback and run-health-aware evaluation. Integrated seven existing concepts and five existing patterns without promoting statuses or changing example counts.
- Recorded implementation-versus-guidance limits: connection configuration is not liveness; entity coverage is not correctness; certification flags are not atomic promotion or a certified-only serving policy. SQL remains model-generated; soft checks may be skipped. The evaluator compares a full agent with a one-shot schema control and pins a different application revision; no isolated causal accuracy claim is made.
- Offline structural checks counted 119 HTTP operations, seven generated and two custom MCP tools, and verified canonical/packaged OpenAPI byte parity. Selected code, docs, skill guidance, architecture image and test assertions inspected. No application installed, source database connected, model job launched, benchmark run or upstream test suite executed.
- Validation: both source maps pass (36 registered anchors, 125 citation occurrences, 49 immutable line ranges across 42 files). Checked 124 added unique page→target links, including 73 source-anchor links, and all three new relative file links. Both clone pins are clean/ignored; 26-principle and 8-project/18-creator/22-concept/41-source counts verified. Staged doctor remains 50/100 across 2,276 Markdown files with zero new findings; inherited seven broken links and review/signal staleness remain. Whitespace check passes. Ratchet: links +124 · orphans +0 · patterns +0. Terminal state: source-investigation ingestion complete; runtime correctness and accuracy gains remain unverified.

## [2026-11-04] reflect | distinguish context status from guarantees

- Applied a context-system evidence prompt to [[_schemas/project]] and a semantic-query consumer route to `for-builders.md`, recorded in [[meta/self-improvements]] Pass 22. The trigger for an implementation experiment is observed ambiguity in representative business queries, gold results and a matched agent baseline with cost/latency tracking. Installed skills and runtime infrastructure unchanged.

## [2026-11-04] ingest | OpenAI Codex — harness and source preservation

- Added [[artifacts/projects/codex]] with 44 portable principles from [[sources/openai--codex]] at `021fccb046508938c4754982efccfb51d6e8356e`. Saved the complete 9,974-entry tracked source tree with Git metadata locally; ignored clone is restored by the committed manifest pin. Public research contains analysis, source map, tree identity, 38 scoped source hashes and restoration instructions, not a vendored copy of the entire source.
- Inspected selected runtime/protocol/client, tool admission/approval, platform-policy docs, history/metadata storage, compaction/replay, Goals, skill selection/rendering, child ownership and trace writer/reducer paths. Read focused test assertions; no source build, upstream tests, model call, login or deployment run. This is not an exhaustive repository or security audit.
- Extended the existing Goals study with current state/handler boundaries: legal completion is not independent acceptance evidence; blocked/user-requested pause now appear in the tool contract. Connected nine concepts, six existing patterns, OpenAI and the separately pinned marketplace. Preserved older product/distribution claims as historical rather than silently refreshing them.
- Git object connectivity, clean-tree and selective restore-availability checks passed. New source ranges, links and inventories are checked as part of final validation; runtime outcome/performance claims remain unverified.
- Final validation: 37 registered anchors, 168 citation occurrences and 48 immutable line ranges across 38 source files pass; all 38 scoped hashes match pinned Git objects. Checked 142 added unique page→target links (88 source-anchor links), the new relative capture link, 44-principle count and 9-project/18-creator/22-concept/42-source inventory. Doctor remains 50/100 across 2,278 Markdown files with no new findings; inherited link/staleness debt unchanged. Staged whitespace clean; no nested source gitlink. Ratchet: links +142 · orphans +0 · patterns +0. Terminal state: source-preserved ingestion complete; runtime validation remains unperformed.

## [2026-11-04] reflect | observation and recovery units

- Applied [[patterns/behavioral/evidence-gated-completion]] to [[_schemas/project]]: distinguish model-visible evidence, runtime activity, persisted state and recovery units; recording complete and lifecycle complete are not synonymous with task success. Added the focused builder route and recorded Pass 23 in [[meta/self-improvements]]. No installed skill or runtime setting changed.

## [2026-11-04] ingest | Open Inspect background agents

- Added [[artifacts/projects/background-agents]] with 43 portable principles and [[creators/open-inspect]], grounded in [[sources/open-inspect--background-agents]] at `4b7f4e430dbb5c29cf776de41151365d1196d737`. Complete 3,239-entry tracked source tree saved in an ignored local clone; committed source map, scoped hashes and restore manifest, not a vendored source tree.
- Inspected selected session/harness/lifecycle, child admission, automation, memory, skill-installation and export paths plus focused assertions. No application install/build/test execution, model job, live provider or deployment. Retained doc/code conflicts and single-tenant, cached-credential, pinned-context and best-effort bulk-export limits.
- Connected eight concepts, six existing patterns, Codex/HumanLayer/Eve comparisons and creator integrations. No new pattern promotion or duplicate concept.
- Validation: 31 registered source anchors, 171 citation occurrences, 58 immutable line ranges and all 37 source-file hashes pass. Checked 156 added unique page→target links (95 source-anchor links), the capture link, 43-principle count and 10-project/19-creator/22-concept/43-source inventory. Git connectivity, clean source and selective restore-availability checks passed. Doctor stays 50/100 with no new findings; inherited debt unchanged. Ratchet: links +156 · orphans +0 · patterns +0.

## [2026-11-04] reflect | unknown outcomes and retained authority

- Extended [[_schemas/project]] and builder routing from [[artifacts/projects/background-agents]]: retry boundaries and source retirement are distinct from acceptance, and revocation cannot retract retained context. Pass 24 in [[meta/self-improvements]]; no installed skill or deployed system changed.

## [2026-11-04] ingest | SuperPlane source and software-factory architecture

- Preserved all 10,205 tracked entries at `7d755d16b8ae836ecebf61639efc6266d74a4b0b` locally, with Git metadata; committed source map, capture hashes and restoration registration, not the ignored checkout. [[sources/superplanehq--superplane]].
- Added [[artifacts/projects/superplane]] and [[creators/superplane]]: 42 portable principles covering durable work identity, event/queue/finalization, live-versus-pinned configuration, bounded PR repair, exact-head merge gates, approvals and runner completion. Docs/draft/test/code evidence distinguished; no source application tests or performance claims.
- Extended related concepts, four comparison artifacts, pattern notes and builder navigation. Validation: 31 registered source anchors, 58 pinned line ranges, 36 file hashes and 156 new page/target links checked; restore availability and clean source tree confirmed. Wiki doctor stayed 50/100 with no new findings; pre-existing findings remain.
- ratchet: links +156 · orphans +0 · patterns +0 (existing concepts extended; narrow analogues remain scoped).

## [2026-11-04] reflect | snapshot granularity

- Applied the per-task/run/node/action snapshot question to `_schemas/project.md`; added a factory/repair build-intent route. [[meta/self-improvements]] Pass 25. No runtime or installed skill changed.


## [2026-11-04] query | Flexy harness and remote-computer platform breadth

- Queried builder routes and Eve, HumanLayer, managed agent API and durable/control-plane/context studies; followed selected task/execution citations. Flagged June Eve limits as historical and added qualification questions to [[artifacts/projects/eve]]. The wiki does not yet comprehensively cover current VM/sandbox providers or benchmark whole stacks; project-specific provider research and proposed choices remain in Flex Stack.
- No source re-ingest, provider execution, deployment, new confirmed pattern or whole-wiki lint was performed; preserved existing concurrent changes.

## [2026-11-04] query | consolidate and merge pending Research work

User authorized committing, pushing and merging all pending Research work. Consolidated API/agent-commerce, MCP/extensions, conversation-learning sanitized metadata/tooling, and source updates; preserved newer upstream research through SuperPlane and runtime freshness notes. Private chat projections remain outside the public repository; ignored source clones and scratch artifacts remain local. Reconciled shared indexes and refreshed combined inventory counts. All 36 unit tests pass after reconciliation; wiki doctor reports 50/100 with the same seven imported-article broken-link occurrences, no orphan/missing-section/gitlink findings, and existing stale dates. Manifest-indexed capture hashes pass. Mutable wiki/code whitespace checks pass; whitespace in immutable captured sources is preserved. Analyses remain draft where review gates are pending. No provider execution or live business change implied by Git merge.

## [2026-11-05] ingest | developer documentation design

- Added [[projects/writing-amazing-developer-docs/README]], the owning [[concepts/developer-documentation-design]] synthesis and proposed [[projects/writing-amazing-developer-docs/page-blueprints]]. Studied reader/task modes, precise prose and procedures, examples, business/async contracts, troubleshooting, navigation, accessibility, maintenance/release workflow, agent access and evaluation.
- Nine source collections: 37 documentation-page captures, two version-pinned paper metadata captures and two original paper-reading notes. SHA-256/byte receipts verify all 41 files. Long GitLab/multi-language pages have section-level reviewed scope; HTML-extracted text can lose link targets/code layout. Failed guessed URLs are excluded. No product code executed, visual usability audit performed or documentation effectiveness measured.
- Product-example contributor performed a second review; corrected successful completion versus generic terminal state, added sentence/step guidance and direct Stripe version evidence. Existing patterns reused as applications; no documentation-only agreement promoted to a confirmed implementation pattern.
- Ratchet before log/lint report: links +351 · orphans +0 · patterns +0. Domain/root indexes, creators, related concepts/artifacts/patterns and builder routes updated. [[meta/2026-11-05-developer-docs-ingest-lint]] records scope and inherited findings.

## [2026-11-05] reflect | documentation review coverage

- Applied [[patterns/quality-bar/revision-bound-review]] to [[_schemas/source]]: record reviewed sections, extraction limitations and guidance/documented/runtime/outcome boundaries. Ledger in [[meta/self-improvements]]. This small schema improvement addresses an actual long-page capture ambiguity; no additional harness/checklist system needed.

## [2026-11-05] ingest | developer documentation deeper and wider

- Extended [[concepts/developer-documentation-design]] through architecture/ADRs/diagrams, runbooks/live incident records/postmortems, mixed-state migrations, SDK semantics, executable examples, search/versioning/reuse/accessibility and empirical authoring/use research. Added [[projects/writing-amazing-developer-docs/platform-documentation-system]] as a proposed operating model and extended authoring blueprints.
- Added35unique documentation pages and five paper investigations in five source collections.50preserved files:35page captures, four separate UTF8 supplements, four diagram assets, five original paper notes, one restoration manifest and one correction. Full papers remain local reading aids; notes retain PDF version/hash restoration. No vendor runtime, migration, incident drill, visual accessibility audit or human/agent usability experiment executed.
- Executed [[projects/writing-amazing-developer-docs/experiments/README]]: five synthetic doctest cases distinguish injected versus promised context and broad output matching versus expected-success output. Python3.12.4 and exact script hash preserved. Demonstrates mechanics, not prevalence or effectiveness.
- Added randomized2020intervention evidence: better task accuracy for a bundled redesign, no significant overall task-time effect; preconfigured authentication/small sample/single API and bundle limits retained. Preserved differences between AWS/GDS ADR policies, captured versus reviewed scope, old/new benchmark surfaces and local-trace observation limits. Domain contributors reviewed source-faithfulness; precision corrections incorporated.
- Ratchet before log/lint-report: links +337 · orphans +0 · patterns +0. No new confirmed documentation-only implementation pattern. Validation/remaining inherited findings in [[meta/2026-11-05-developer-docs-expanded-lint]].

## [2026-11-05] reflect | reusable documentation investigation

- Skillified the repeated comparison as [[_schemas/documentation-case-study]] with input/output, evidence matrix and definition of done. Registered in AGENTS/CLAUDE Routing and builder/root indexes; grounded in [[patterns/composition/resolver-routing-table]] and [[patterns/quality-bar/revision-bound-review]]. [[meta/self-improvements]] records the applied change. This compounds the investigation workflow without adding another facts catalog or a generic tool gate.

## [2026-11-05] ingest | Mintlify agentic documentation

- Added [[artifacts/projects/mintlify]] with20current product docs/index pages,13first-party research/blog/report captures and six figures. Two receipts verify39files. Study distinguishes machine discovery, Markdown assembly, capability skills, assistant/authoring instructions, retrieval/feedback/admin authority, maintenance and measurement proxies.
- Pinned [[sources/mintlify--docs-url-discovery-bench]] at5f055a89336cb94050e36eaa479374b390e92462; clean ignored clone and manifest restoration verified. Selected source/grade/report/proxy/audit and static data inspected; no benchmark/harness execution. Own inventory confirms2400valid+272error core rows and3600valid+156error replication rows; claimed proxy logs absent, limiting decomposition reproducibility. Historical Index discontinuation and dated Score/report changes preserved.
- No installation, external feedback, authenticated calls, configuration/publication change or live task experiment. Research contributor checked research-related claims; source/capture scopes remain explicit. Related concept, hub, creator, patterns and catalogs updated without promoting a new confirmed implementation pattern.
- Ratchet before this log/report: links +190 over the preceding wider-pass state · orphans +0 · patterns +0. Scoped validation and inherited health findings recorded in [[meta/2026-11-05-mintlify-ingest-lint]].

## [2026-11-05] reflect | actual reproducibility inputs

- Added actual-artifact availability and excluded-attempt checks to [[_schemas/documentation-case-study]], grounded in [[patterns/quality-bar/revision-bound-review]] and [[patterns/behavioral/evidence-gated-completion]]. [[meta/self-improvements]] records the specific missing-log evidence and applied change. Reused existing capture, citation and restoration tooling rather than adding a duplicate validation system.

## [2026-11-05] ingest | frontier agent documentation interfaces

Expanded beyond Mintlify into Context7, Fern, ReadMe, WebMCP, Intel Dokimi, Anthropic tool-design reports and three primary API-agent papers. Added [[concepts/agent-documentation-interfaces]], five source-specific case studies and four collections with31 receipt-verified files. Findings distinguish retrieval/synthesis/execution, requested/served versions, retrieval-triggered indexing, browser lifecycle, schema/example/error semantics and familiarity-aware task evaluation. No provider/runtime/benchmark execution. Existing wider research preserved; no commit/push/merge. [[meta/2026-11-05-frontier-docs-lint]] records checks and inherited50/100 health. ratchet: links +400 or more · orphans +0 · patterns +0 (existing patterns cross-linked; no promotion).

## [2026-11-05] reflect | documentation interface roles and controlled comparisons

Applied [[patterns/behavioral/context-is-not-authority]] and [[patterns/behavioral/evidence-gated-completion]] to [[_schemas/documentation-case-study]]: classify actual effect-bearing roles and record treatment controls, selection/exposure, rubric identities and unmeasured checks. [[meta/self-improvements]] owns grounding. Reused receipt/link tooling; a new validator would not resolve the remaining semantic/runtime questions.

## [2026-11-06] ingest | Cloudflare security-audit skill

- Added [[artifacts/skills/security-audit]] with **48 portable principles**, distinct unvalidated/unresolved/confirmed/rejected states, evidence ownership, coverage critics, verification-budget reserves, material-change reverification and domain-boundary guidance. Extended existing review/evidence/context/routing concepts and patterns; no duplicate concept or pattern promotion.
- Preserved all **22 tracked files** locally at `c1c8a8c1471069fb0e188eeaff69b8e8db6564a8`, with shallow Git metadata; committed [[sources/cloudflare--security-audit-skill]] plus 37 anchors, 49 pinned ranges, all-file hashes, restore registration and validator test output. Checkout remains ignored; restoration depends on upstream availability.
- Executed both bundled Node validator suites: **65 passed / 0 failed / 0 skipped**. Checks support fixture behavior and record consistency, not vulnerability recall, physical evidence existence, host isolation or complete audit execution. No skill installation or target audit. Historical fleet-harness claims remain separate.
- REFLECT applied: added claim-lifecycle/enforcement boundaries to `_schemas/skill.md` and the security-review builder route; [[meta/self-improvements]] records the adoption trigger. Citation/hash/link checks passed with no new wiki-doctor findings versus the pulled baseline (score 50 unchanged; pre-existing issues retained).
- Quality ratchet: at least **140 new page→target links** before this log/index follow-through; **orphans +0**, **new patterns +0**, existing comparisons extended. Terminal state: success for research ingestion and source preservation, not completion of a security audit.

## [2026-11-06] ingest | managed agent environments and Agent Habitat

- Read Chávez’s complete 57-block X article and all three images; captured twelve supporting references plus the separate living Replit white paper. Two linked captures are partial and labeled; white-paper diagrams and downstream reference tree not exhaustively inspected.
- Added [[concepts/agent-habitat-architecture]] with 44 portable principles, two citation pages and two creators; propagated authority, recovery, evidence and containment comparisons without claiming deployed conformance or comparative breach rates. Incident allegations, research demonstrations, vendor reports and the non-AI signing analogy stay distinct.
- Validation: all 57 article blocks and two captions retained; 20 capture hashes/byte counts, 69 new source-anchor links and 39 new relative links pass. Wiki doctor stays at its baseline score 50 with no new findings. No controls installed, exploits run or user-system security settings changed.
- ratchet: page-target links +124 · new orphans +0 · confirmed patterns +0 (proposal not promoted).

## [2026-11-06] reflect | security-state restore and downstream revocation

- Applied the source-grounded project-schema check and builder routing; see [[meta/self-improvements]]. Proposal-derived assessment criteria remain distinct from implementation evidence.

## [2026-11-06] ingest | Vercel Schedules

- Added [[artifacts/projects/vercel-schedules]] with 44 principles and two source citation pages; full requested announcement/two examples plus seventeen primary documentation/resources preserved. Linked integrations/navigation not all read; full-corpus attempt timed out; selected Queues contract sections explicitly recorded.
- Captured target-specific retries, current-deployment selection, duplicate/overlapping/late occurrences, cancellation cutoff, OIDC/tenant scope, API unknown-write outcomes and experimental eve identity/approval/session contracts. Recorded skill/docs/changelog discrepancies instead of resolving them by assumption.
- Validation: 18 immutable capture hashes/byte counts, 66 source-anchor links and 22 relative links pass; wiki doctor remains baseline50 with no new findings. All captured Markdown code fences are paired. No installed skill, scheduled job, deployment or migration changed; documentation study, not runtime benchmark.
- ratchet: page-target links +110 · new orphans +0 · confirmed patterns +0.

## [2026-11-06] reflect | discover time-shifted execution contracts

- Added source-grounded builder route; existing project/API schemas already cover lifecycle and revision scope, so no duplicate checklist. See [[meta/self-improvements]].

## [2026-11-06] ingest | Inkling 2 Small

- Added [[artifacts/projects/inkling-2-small]], [[creators/thinking-machines]] and two source maps with 44 principles. Full announcement/HTML, 12 tables, replay JSON, seven chart fragments and two images preserved; model card, release policy, financial-task study, Tinker contracts/pricing and selected pinned cookbook code/license included (25 evidence files).
- Distinguished hosted access from planned Apache weights, context from cumulative trajectory/service limits, normalized score from raw error, validation from unseen results, skill selection from execution, author-reported monitoring from enforced controls. PMPP body unavailable; videos not reviewed; partial visual rendering noted. No model invoked or training expense incurred.
- Validation: 25 capture hashes/byte counts, 12-table structure, exact embedded replay JSON, complete extracted article, five pinned source ranges, 29 registered anchors and 108 new page-target links (62 source-anchor links) checked; no new wiki-doctor findings. No orphan introduced or pattern promoted. Source tables/JSON support numeric claims; no model performance test claimed.

## [2026-11-06] reflect | model selection is an evaluation-contract decision

- Added a grounded builder route, preserving complete comparison conditions and availability state. Existing templates suffice; no speculative new pattern or duplicated schema checklist. See [[meta/self-improvements]].

## [2026-11-07] ingest | Anthropic components of agent memory

- Added [[concepts/agent-memory-consolidation]] with 40 reusable principles and two source maps. Full article/HTML, cover and all fifteen figures plus supporting docs, cookbook and pinned quickstart README/license preserved: 31 hashed evidence files.
- Kept search-only baseline, task scope, trial/error-bar definitions, budget-versus-spend distinction and bundled intervention limits explicit. Documented clone-and-adopt versus in-place dreaming, sync conflict/read-only boundaries, retention and nightly input gaps. Partial CL-Bench release marked; no model/dream invoked or live memory changed.
- Cross-linked seventeen existing entity/concept/artifact/pattern pages, both indexes and builder guidance. Validated 31 capture hashes, 78 source-anchor links and 17 relative links; wiki-doctor 50→50, no new findings. ratchet: new page-target links +129 · orphans +0 · patterns +0. Checks establish preserved bytes and structural integrity, not replicated model performance.

## [2026-11-07] reflect | memory accumulation must earn its maintenance cost

- Added the evidence-grounded memory-design route and an explicit adoption trigger; no duplicate generic pattern or live consolidation machinery. See [[meta/self-improvements]].

## [2026-11-07] ingest | T3 Code service, runtime and agent-interface practices

- Cloned `pingdotgg/t3code` to an ignored live shallow source at `33f85846be8bc4bc592f0e621d6f0313e5abd4a4`; preserved77 cited-file hashes,66 anchors and173 source ranges. [[artifacts/projects/t3code]] extracts79 practices across domain services, transactional intent/outbox, recovery, provider authority, review/checkpoints, context and engineering. Implementation, documentation and inspected tests retain different evidence classes; no app/provider/test/model execution.
- Propagated to existing API/docs/control-plane/durability/review/context/authorization concepts, related artifacts, creators, patterns and builder routes. Preserved outbox/handoff/context doc/code disagreements and non-atomic restore, permissive defaults, partial projection and revocation limits. [[meta/2026-11-07-t3code-ingest]] owns checks and delivery scope. ratchet: links +257 · orphans +0 · patterns +0 (existing applications, no promotion).

## [2026-11-07] reflect | authoritative absence and applied cursor boundaries

Applied [[patterns/behavioral/evidence-gated-completion]] from T3's partial shell snapshots and unknown/deleted file revisions to [[_schemas/project]]'s existing observation questions. [[meta/self-improvements]] records grounding; reused existing checks rather than adding a speculative validator.

## [2026-11-08] ingest | Rubric always-on agents and discernment

- Added [[concepts/proactive-agent-discernment]] with 32 principles, [[creators/rubric-labs]] and three article citation maps. Preserved 18 evidence files: full prose/original HTML, primary banner/seven figure fragments/labels, metadata and the Jev table. Both substantive primary links read; external second-level links and live animations/demos untested.
- Separated user-facing continuity from concurrency, wake/action/message decisions, relevance from mandate, application thresholds from calibration, reaction memory from permission and exploratory classifier scores from production outcomes. Cross-linked fifteen existing concept/artifact/pattern pages.
- Validation: 18 capture hashes, 68 new source-anchor links, 15 relative links, full three-body and seven-figure readback, Jev table integrity; wiki-doctor 50→50 with no new findings. ratchet: new page-target links +136 · orphans +0 · patterns +0. Structural validation, not replicated model performance. No installed policy, memory workflow, schedule or external integration changed.

## [2026-11-08] reflect | always-on is not always-acting

- Added a scoped builder route with abstention and decision-boundary evidence, not a new autonomy rule. See [[meta/self-improvements]].

## [2026-11-08] instructions | Engineering coordination

- Added scoped Flex Engineering epic/issue and handoff rules without changing research evidence, scheduled routines or source permissions.

## [2026-11-09] ingest | typed decision cascades and Jev cost evidence

- Added [[concepts/typed-decision-cascades]] with 40 principles, three source maps and three creators. Read all 115 article blocks, ten embedded Markdown tables/code blocks and nine images; preserved 27 external captures plus a full ignored demo checkout at `9b015f5782f555424107f6b4bb9d67811df62b7d` and two tracked verification/hash records.
- Kept confidence/probability/calibration, historical/current API contracts, illustrative savings/equal-quality costs and announcement/recorded demo outcomes distinct. The article reports 96/100; the pinned recording contains 92/100, 84% fraud recall and a mixed reported/estimated cost basis. Twelve mock tests passed; recorded aggregates and cost arithmetic checked offline. No fresh inference, production routing or policy change; capture and evidence limitations documented.
- Cross-linked fourteen existing pages, indexes and builder guidance. Validation: 27 capture hashes, eleven selected source hashes, nine pinned ranges and all new wiki links pass; source checkout clean. Wiki-doctor 50→50 with no new findings. ratchet before log additions: page-target links +148 · orphans +0 · patterns +0. Structural checks and mocks do not establish model accuracy or calibration.

## [2026-11-09] reflect | pin confidence units and cost-comparison contracts

- Added a conditional evidence question to [[_schemas/concept]] and a focused builder route, grounded in existing revision-bound-review and latent/deterministic patterns. [[meta/self-improvements]] records scope and adoption trigger; no installed skill or live model gateway changed.

## [2026-11-09] ingest | Caldo untangle-codebase

- Added [[artifacts/skills/untangle-codebase]] with 32 portable principles, [[creators/caldoai]] and [[sources/caldoai--skills]]. Read all four tracked source files; preserved the full local Git checkout at `f3cf47774975a7d9fca45730babf4ff7ad765ada`, all-file hashes, GitHub metadata, restoration manifest and structural-check receipt.
- Captured change-affinity diagnostics, grouped problem-to-fix decisions, separately scoped comment/test cleanup, regression safety-net ordering, context compression and Git/import evidence. Kept qualitative completion, unbounded iteration, necessary exceptions and unmeasured productivity claims explicit. No skill installation, target refactor, subagent workflow or model benchmark performed; no bundled executable test suite exists at the pin.
- Extended sixteen related concept/artifact/pattern pages plus indexes and builder guidance. Validated four source hashes, nineteen source anchors, seventeen pinned ranges, local marketplace paths and the exact trigger; new wiki links resolve and wiki-doctor remains 50→50 with no new findings. ratchet before final log/receipt links: +107 page-target links · orphans +0 · patterns +0. Structural checks are not refactor safety or behavioral-equivalence evidence.

## [2026-11-09] reflect | evidence-backed architecture cleanup

- Added a scoped refactor builder route through existing context, completion and review concepts; [[meta/self-improvements]] records the rationale and adoption trigger. Existing schemas already own evidence checks, so no duplicated checklist or speculative refactor automation was added.

## [2026-12-31] ingest | Autonomous engineering

- [[projects/autonomous-engineering/README]] connects [[sources/poteto--parallel-engineering]] and [[sources/julius-marminge--code-is-cheap]] to integration, application replay and durable handoffs. The public evidence consists of original notes, image identifiers, timestamps and fingerprints. No publisher media or full transcript is bundled. Queue logs, incident rates and operator time remain unknown.
- The SQLite replay reproduced the expected job counts for both individual changes, their combination and the expiry controls. Wiki doctor reported the same 55 pre-existing broken links and zero orphan pages. Ratchet: 84 additional wiki links, zero additional orphans, no new pattern pages.

## [2026-12-31] reflect | Route builders to a counterexample

- Linked the offline failure example from the builder guide. [[meta/self-improvements]] records how to judge whether it helps a new reader.
