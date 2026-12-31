---
domain: sources
type: index
last-reviewed: 2026-12-31
---

# Sources

Primary evidence backing every claim in the wiki. Snapshotted, not just linked. Each source page uses [../_schemas/source.md](../_schemas/source.md).

## Citation convention

Wikilinks to sources use **anchors that are defined on the source page itself**. Don't invent anchor names ad-hoc — register them in the source's "Anchor map" section first.

✅ `[[sources/anthropic--skills#SKILL.md-L1-L20]]`
✅ `[[sources/joe-dev--my-skill-pack#manifest]]`
❌ `[[sources/anthropic--skills#somewhere-near-the-top]]` — anchor not registered

## Source cache and remote setup

See [remote setup](../remote-setup.md) for `./setup.sh`, selective restores, preserved forks, and sources moved from the former standalone `Projects/Sources` collection. Cache membership does not mean a source has received a full wiki investigation.

## Cloned repos

- [[sources/caldoai--skills]] — full four-file source pinned at `f3cf477`; refactor procedure, metadata, license and all-file hashes.

- [[sources/nutlope--jev-fraud]] — pinned implementation and stored recording; twelve mock tests passed, no fresh inference.

- [[sources/rhys-sullivan--executor]] — selected capability contracts, OpenAPI compilation, persisted catalog, discovery and sandbox dispatch at `3cf6e5465`; source inspection, with package reuse qualification separate.

- [[sources/superplanehq--superplane]] — full local source at `7d755d1`; workflow/runner investigation, pinned citations, hashes and restoration manifest.

- [[sources/open-inspect--background-agents]] — complete local source tree at `4b7f4e4`; architecture and lifecycle study with pinned evidence hashes.

- [[sources/openai--codex]] — harness source at `021fccb`; complete local checkout, source/tree identity and scoped hashes, restorable from the manifest.

- [[sources/nvidia--auto-ontology]] — application at `caced11e`; scoped architecture, semantics, tools and publication study.
- [[sources/nvidia--auto-ontology-eval]] — evaluation harness at `ec41b2c`; distinct pinned treatment revision and run-health boundaries.

- [[sources/cursor--plugins-pstack]] — pstack 0.15.32 at `9580c23`; canonical skills and packaging, orchestration, and verification evidence.

- [[sources/humanlayer--humanlayer]] — `humanlayer/humanlayer` at `2f66a45` (2026-10-23): current Riptide platform and RPI workflow; 175 source anchors across 150 files, with code/prompt/docs/test-inspection boundaries. See [[artifacts/projects/humanlayer]] and [[artifacts/plugins/humanlayer-rpi]].

Repos sit at `sources/<creator>--<repo>/` (an ignored Git clone with its `.git/` retained) and have a corresponding `sources/<creator>--<repo>.md` page that is the citation target.

- [[sources/anthropic--skills]] — `anthropics/skills` (11 MB, commit `690f15c` of 2026-05-19). The official Anthropic skills + spec + template.
- [[sources/garrytan--gstack]] — `garrytan/gstack` (41 MB, commit `029356e` of 2026-05-20). Garry Tan's 23-skill engineering-team pack.
- [[sources/garrytan--gbrain]] — `garrytan/gbrain` (71 MB, commit `1580c6d` of 2026-05-20, version 0.36.4.0). Garry Tan's memory system.
- [[sources/anthropic--financial-services]] — `anthropics/financial-services` (2.7 MB, commit `120a31d` of 2026-05-29, Apache 2.0). Anthropic's FSI reference marketplace — 20 plugins, dual-runtime (Cowork plugin + Managed Agents API), 10 managed-agent cookbooks with trust-tiered subagents.
- [[sources/every--compound-engineering-plugin]] — `everyinc/compound-engineering-plugin` (11 MB, commit `3e77a7b` of 2026-06-01, MIT). Every's official Compound Engineering plugin — 38 skills + 43 sub-agents authored once in Claude format and converted to ~11 agent platforms; dogfoods its own loop (27 brainstorms + 57 plans + 30 solutions). The wiki's first **non-Garry tested skill pack**.
- [[sources/openai--plugins]] — `openai/plugins` (57 MB, 4,580 files, commit `bebc3d6` of 2026-06-01, 1,334★). OpenAI's official **Codex** plugin marketplace — **167 plugins** (mostly hosted-connector `.app.json` wrappers + 479 skills), the `.codex-plugin/` manifest with a productized storefront, the `plugin-creator` meta-skill. The wiki's first **non-Claude-Code / non-Anthropic** marketplace; grounds [[concepts/convergent-agent-plugin-spec]].
- [[sources/mattpocock--skills]] — `mattpocock/skills` (1.0 MB, 84 files, commit `6eeb81b` of 2026-06-18, v1.0.1, MIT, **135,831★ / 11,770 forks** as-of 2026-06-19). Matt Pocock's "Skills For Real Engineers" — ~17 small, composable, model-agnostic skills in invocation-typed buckets, built *against* process frameworks (GSD/BMAD/Spec-Kit). The wiki's first **individual-engineer pack via the skills.sh installer** and **highest star count to date**; ships **no tests** (the counter-example to [[patterns/quality-bar/skill-pack-bundle]]); grounds [[concepts/skill-invocation-axis]] + [[concepts/ubiquitous-language-for-agents]].
- [[sources/vercel--eve]] — `vercel/eve` (monorepo, commit `bfc7191` of 2026-06-19, Apache-2.0, **1,671★ / 106 forks** as-of 2026-06-20). Vercel's open-source **filesystem-first framework for durable backend AI agents** ("Next.js for agents," public preview 2026-06-17). 37 bundled docs (~55.7K words) + a real `packages/eve/src/harness/`. The wiki's first **agent framework / harness** (the long-missing "thin harness" middle of [[patterns/structural/thin-harness-fat-skills]]) and first **Vercel** source; grounds [[concepts/filesystem-first-agent-framework]] + [[concepts/durable-agent-execution]].
- [[sources/forward-future--loop-library]] — `Forward-Future/loop-library` (commit `6ee3345` of 2026-06-19, MIT, **92★ / 14 forks** as-of 2026-06-20, repo one week old). Forward Future's (Matthew Berman's) Loop Library — 31 curated **loops** (copy-ready agent prompts pairing a task with an observable verification check and a named stopping condition) authored by ~14 builders, plus the installable `loop-library` skill (find/adapt/design). One canonical `loop-data.mjs` fanned out to site + `catalog.json`/`catalog.md` + skill fallback behind a drift check. Grounds [[concepts/agentic-loop]] and the confirming 2nd artifact for [[patterns/behavioral/evidence-gated-completion]].
- [[sources/SHL0MS--skill-diffs]] — `SHL0MS/skill-diffs` (924 KB, single commit `2ded6c0` of 2026-05-04). A commit-history mining pipeline that turns four platforms' `SKILL.md` revision history into a published HuggingFace dataset (v0.5: 664,872 unique skills, 130,631 clean diff pairs) plus two companion tools — a defect-derived rule-based linter and a skill-patch eval harness. The wiki's first **dataset-and-tooling-pipeline** source (0★/0 forks; 75 HF downloads/month as-of 2026-07-22 — low traction, cited for evidence quality not adoption). Grounds [[concepts/commit-history-as-training-data]] + [[concepts/imitation-vs-correctness-eval]]; founding example of [[patterns/quality-bar/defect-derived-validation]].

## Papers

- [[sources/zhang--skill-plus-plus]] — Skill++, arXiv 2611.00544v1; all 20 pages read, local full source preserved, public version/hash provenance and original synthesis.

## Articles, posts, threads

- [[sources/philschmid--code-mode]] — Philipp Schmid, 2026-11-01; article and two diagrams captured 2026-11-02. Extends [[concepts/code-mode-capability-interface]]; illustrative code, unverified adoption/performance claims.

- [[sources/ankrgyl--trace-lake]] — Ankur Goyal, 2026-11-03: full X article with both SQL examples and eight linked primary pages, retrieved 2026-11-04. Grounds [[concepts/trace-lake]].

External writing we cite. Always include retrieval date and a snapshot path (PDF / screenshot / archive.org URL).

**Garry Tan's "AI Explainer" series (8 essays, @garrytan, ~April–May 2026).** Retrieved 2026-06-01; each held verbatim at `sources/garrytan--<slug>/snapshot.md`. A longitudinal record of building `gstack`/`gbrain` (gstack stars climb 72K→75K→87K→93K→105K across the run, gbrain 14K→20K) and the source for the series' patterns. ⚠ Canonical URLs + exact dates are TODO (estimated from internal evidence).

- [[sources/garrytan--thin-harness-fat-skills]] — **#1** *"Thin Harness, Fat Skills"* — the architecture overture: five primitives (skill files, thin harness, resolvers, latent-vs-deterministic, diarization) + the three-layer model. (~Apr 2026; cites the 2026-03-31 Claude Code npm leak.)
- [[sources/garrytan--resolvers]] — **#2** *"Resolvers: The Routing Table for Intelligence"* — the resolver as the governance layer (trigger evals, `check-resolvable`, fractal resolvers). (gstack 72K stars.)
- [[sources/garrytan--loc-controversy]] — **#3** *"On the LOC controversy"* — defends the 600K-LOC/60-day claim with deflation math + quality data (reverts, slop-scan, tests). (~2026-04-18, "day 108"; gstack 75K stars / 14,965 installs.)
- [[sources/garrytan--naked-models]] — **#4** *"Naked Models Are Stupider"* — rebuttal to Kyle Kingsbury (Jepsen): the model is the engine, the harness is the car. (cites the 512K-line Claude Code leak.)
- [[sources/garrytan--skillify-manifesto]] — **#5** *"How to really stop your agents from making the same mistakes"* — the 10-step skillify checklist; LangChain-vs-workflow critique; GBrain-vs-Hermes. The richest [[patterns/quality-bar/skill-pack-bundle]] articulation.
- [[sources/garrytan--meta-meta-prompting]] — **#6** *"Meta-Meta-Prompting"* — compounding skills + diarization at scale (book-mirror, 100K-page brain). Credits Karpathy's LLM Wiki (this wiki's own pattern) as GBrain's inspiration. (gstack 87K stars.)
- [[sources/garrytan--complexity-ratchet]] — **#7** *"The AI Agent Complexity Ratchet"* — 90% coverage as the AI-affordable threshold; everything-harnessable-is-testable. (2026-05-12; gstack 93K stars / 701K LOC.)
- [[sources/garrytan--foxconn-factories]] — **#8** *"Stop building Foxconn factories for your agents"* — the skill-pack primitive, "just-in-time software," "tokenmaxxing," the verified ~105K-star figure, and the OpenClaw=Steinberger correction.

**Every — compound engineering.** Kieran Klaassen (GM of Cora) + Dan Shipper (CEO); the methodology's origin and home. ⚠ Partial captures (`every.to` is a subscription publication) — confirmed metadata + verbatim fragments + outline; full-text paste is TODO.

**Anthropic — dynamic workflows.** The first official Anthropic technical deep-dive on how the Claude Code harness works, by Thariq Shihipar and Sid Bidasaria (Anthropic Claude Code team). Published 2026-06-02.

- [[sources/anthropic--dynamic-workflows]] — **article** (X article + Claude Blog mirror), Thariq Shihipar (@trq212) + Sid Bidasaria (@sidbid), 2026-06-02. "A harness for every task: dynamic workflows in Claude Code" — model writes JS harness on the fly, 6 composable orchestration patterns, 3 named failure modes. 3,340 likes / 7,574 bookmarks. Grounds [[concepts/dynamic-workflows]].

- [[sources/every--compound-engineering-gets-an-upgrade]] — **article**, Kieran Klaassen, 2026-05-29 (updated 2026-06-01). The 4-step → 8-step evolution; "AI is the stuff in the middle. Humans are the bread on either end."

- [[sources/poteto--parallel-engineering]] — Lauren Tan on independent review and batched integration.

- [[sources/julius-marminge--code-is-cheap]] — Julius Marminge on T3 Code maintenance at Effect Days 2026.

- [[sources/poteto--tibo-engineering]] — Lauren Tan, 2026-11-01 long-form X engineering post; retrieved 2026-11-03 with full expanded text, parent, four images, and dated linked-game pages. Grounds [[artifacts/projects/tibo-dog]].

- [[sources/poteto--verification-over-adversarial-review]] — supplied screenshot received 2026-11-03: Lauren prefers empirical/formal verification to abstract adversarial review, with Thorsten Ball endorsement; exact dates/URLs unknown. Extends [[concepts/review-cost-aware-workflows]].

- [[sources/mattpocock--domain-orchestrator-factory]] — screenshot received 2026-11-04; proposed local domain orchestrator + CLI-managed sandboxed factory, with plain-language human steering. Extends [[concepts/agent-control-plane]].

## Release artifacts (ZIP / packaged products)

Paid or otherwise non-clonable products distributed as packages. The extracted tree is **committed** (immutable evidence — unlike repo clones, there is no upstream to rebuild from); version stamp = the package version.

- [[sources/prodmgmt-world--pm-os-cowork]] — **PM OS for Claude Cowork v2.2.1** (prodmgmt.world / George Nurijanian; retrieved 2026-06-11 from Sid's licensed copy; 5.5 MB extracted). 235 skills + 12 agents + 2 SessionStart hooks + 6 MCP servers + the paired workspace (364-line harness, 🧠 Knowledge base, templates/examples). The wiki's first **paid, ZIP-distributed, private-upstream** source.

## Marketplace listings

Marketplace pages capture install counts, ratings, descriptions — popularity signals decay so we capture values *at retrieval date*.

*(none yet)*

## Purchased / proprietary bundles

Paid products studied under license. Raw content is held **locally outside the wiki** (never committed — republishing paid material); the citation page anchors claims to file paths inside the licensed copy.

- [[sources/prodmgmt-world--pm-os]] — **purchased bundle** (PM OS 2.2.1, prodmgmt.world, retrieved 2026-06-10). 235 skills + 12 sub-agents + 2 hooks + 6 MCP configs, shipped as claude-code + cursor + cowork zips. Grounds [[artifacts/plugins/pm-os]]. The wiki's first paid proprietary source.

## Social

Tweets, Reddit threads, HN comments. Capture full text + author + date.

- [[sources/ahrefs--ai-search-optimization-research]] — **tweet** (+ LinkedIn cross-post), Tim Soulo (@timsoulo, CMO of Ahrefs), 2026-06-02. Synthesis of 14 Ahrefs studies analyzing 1 billion data points on AI search optimization — how ChatGPT, AI Overviews, and AI Mode cite web content. 2,576 likes / 5,348 bookmarks. Grounds [[concepts/ai-search-as-parallel-discovery-layer]].

## Docs

Official Anthropic / Cowork / vendor docs we cite as authoritative. Living pages — pin claims to the retrieval date.

- [[sources/anthropic--plugins-reference]] — Claude Code "Plugins reference" (`code.claude.com/docs`, retrieved 2026-05-31). The mechanism layer: `plugin.json` schema, `${CLAUDE_PLUGIN_ROOT}` file resolution, and the `~/.claude/plugins/cache` caching behavior. Partial verbatim snapshot.
- [[sources/every--compound-engineering]] — Every's living "Compound Engineering" guide (`every.to/guides`, retrieved 2026-06-02; **partial capture**). The loop, the 80/20 + 50/50 rules, the eight beliefs to "unlearn," "taste belongs in systems, not review," the 5-stage adoption ladder.
- [[sources/openai--using-goals-in-codex]] — OpenAI Cookbook guide *"Using Goals in Codex"* (`developers.openai.com/cookbook`, retrieved 2026-06-02; captured verbatim from the notebook source). Pinned to `openai/openai-cookbook` commit `9b4e627` (2026-05-13; page published 2026-05-09, authors Raj Pathak & Stefano Fabbri). Documents Codex **Goals** — persistent, evidence-gated objectives via `/goal`. The wiki's first **OpenAI** source.
- [[sources/agentskills--specification]] — the **Agent Skills open standard** (`agentskills.io/specification`, retrieved 2026-06-04, verbatim from the site's markdown endpoint). The formal SKILL.md spec (required `name`+`description`, progressive disclosure ~100 tokens → <5,000 → on-demand), released 2025-12-18 and donated to the Linux Foundation-backed AAIF; 40+ adopting clients. Supersedes the "no joint spec" framing on [[concepts/convergent-agent-plugin-spec]].
- [[sources/openai--codex-skills-doc]] — OpenAI Codex docs *"Agent Skills"* (`developers.openai.com/codex/skills`, retrieved 2026-06-04, verbatim). The Codex skills system: named adoption of the open standard, the 4-tier scope ladder (repo `.agents/skills` → user → admin `/etc/codex/skills` → system), the ~2%/8K-char context budget, "skills are the authoring format, plugins the installable distribution unit," `agents/openai.yaml` extension.
- [[sources/openai--chatgpt-skills-help]] — OpenAI Help Center *"Skills in ChatGPT"* (article 20001066, retrieved 2026-06-04; ⚠ **secondary-fidelity** — Cloudflare-gated, reconstructed from search extraction, quoted strings verbatim across two passes; browser re-capture TODO). Skills inside ChatGPT itself (beta: Business/Enterprise/Edu/Teachers/Healthcare): workspace skill library, auto-invocation, five admin permissions incl. **"Enable skills installing"** (install for other members, auto-applied).

## Added 2026-11-02 — persistent agents and portable infrastructure

- [[sources/deepseek--super-agent-design]] — full rendered English machine translation + 13 figures.
- [[sources/deepseek-ai--dsh-superagent-prototype]] — pinned MIT prototype at `6337fc8`.
- [[sources/kody-hq--kody]] — pinned FSL platform at `9d96cfb`.

## Internal project briefs

- [[sources/sidney-swift--conversation-learning-brief]] — originating requirements for [[projects/conversation-learning/README]]; not a capture of the suggested private pilot.

- [[sources/codex--commercial-redline-pilot]] — bounded sanitized conversation evidence for the first [[projects/conversation-learning/pilots/commercial-redline-001/README]]; private projection staged outside Git.

- [[sources/codex--conversation-corpus-20261102]] — frozen accessible-chat inventory and provenance for the [[projects/conversation-learning/runs/all-chats-20261102/README]] review.

## Business platform API design — 2026-11-04

- [[sources/google--aip-121]] — evidence for [[concepts/business-platform-api-design]].
- [[sources/google--aip-136]] — evidence for [[concepts/business-platform-api-design]].
- [[sources/google--aip-151]] — evidence for [[concepts/business-platform-api-design]].
- [[sources/microsoft--async-request-reply]] — evidence for [[concepts/business-platform-api-design]].
- [[sources/microsoft--cqrs]] — evidence for [[concepts/business-platform-api-design]].
- [[sources/microsoft--domain-analysis]] — evidence for [[concepts/business-platform-api-design]].
- [[sources/microsoft--web-api-design]] — evidence for [[concepts/business-platform-api-design]].
- [[sources/aws--idempotent-apis]] — evidence for [[concepts/business-platform-api-design]].
- [[sources/ietf--http-semantics]] — evidence for [[concepts/business-platform-api-design]].

## Frontier and business API contracts — 2026-11-04

- [[sources/openai--agent-api-design]] — [[analyses/frontier-and-business-api-design]] (working draft).
- [[sources/anthropic--agent-api-design]] — [[analyses/frontier-and-business-api-design]] (working draft).
- [[sources/microsoft--business-central-api-design]] — [[analyses/frontier-and-business-api-design]] (working draft).
- [[sources/sap--business-api-design]] — [[analyses/frontier-and-business-api-design]] (working draft).
- [[sources/salesforce--business-api-design]] — [[analyses/frontier-and-business-api-design]] (working draft).
- [[sources/cloudinary--business-api-design]] — [[analyses/frontier-and-business-api-design]] (working draft).
- [[sources/gusto--business-api-design]] — [[analyses/frontier-and-business-api-design]] (working draft).
- [[sources/ftrack--business-api-design]] — [[analyses/frontier-and-business-api-design]] (working draft).
- [[sources/stripe--business-api-design]] — [[analyses/frontier-and-business-api-design]] (working draft).
- [[sources/schick--toolformer]] — [[analyses/frontier-and-business-api-design]] (working draft).
- [[sources/berkeley--function-calling-evaluation]] — [[analyses/frontier-and-business-api-design]] (working draft).

## Shopify API design — 2026-11-04

- [[sources/shopify--agent-commerce-api-design]] — nine agent-commerce/UCP/toolkit documentation captures.
- [[sources/shopify--admin-api-design]] — seven Admin/business API documentation captures.

[[artifacts/projects/shopify-api]] owns findings; [[analyses/frontier-and-business-api-design]] compares the contracts.

## MCP and extension evidence — 2026-11-04

- [[sources/modelcontextprotocol--mcp-core-and-extensions-docs]] — versioned core, governance, Tasks, Skills and Server Cards; immutable document collection.
- [[sources/modelcontextprotocol--mcp-apps-docs]] — stable/draft UI specifications, SDK and security docs.
- [[sources/modelcontextprotocol--mcp-authorization-docs]] — core OAuth, stable auth profiles, exact ID-JAG dependency and current draft.
- [[sources/openai--mcp-extensions]] — ignored live clone pinned at `9e6d418`; citation page is the durable wiki record.

## Developer documentation research — 2026-11-05

- [[sources/answerai--llms-txt]] — collection scope and registered anchors.
- [[sources/cloudflare--docs-for-agents]] — collection scope and registered anchors.
- [[sources/cummaudo--api-documentation-knowledge]] — collection scope and registered anchors.
- [[sources/developer-docs--product-examples]] — collection scope and registered anchors.
- [[sources/diataxis--documentation-framework]] — collection scope and registered anchors.
- [[sources/gitlab--documentation-engineering]] — collection scope and registered anchors.
- [[sources/google--developer-documentation]] — collection scope and registered anchors.
- [[sources/nam--documentation-use]] — collection scope and registered anchors.
- [[sources/writethedocs--documentation-practice]] — collection scope and registered anchors.

## Developer documentation research — wider pass

- [[sources/docs-research--architecture-20261105]] — second-pass collection; exact reviewed scope and evidence limits on the citation page.
- [[sources/docs-research--operations-20261105]] — second-pass collection; exact reviewed scope and evidence limits on the citation page.
- [[sources/docs-research--executable-reference-20261105]] — second-pass collection; exact reviewed scope and evidence limits on the citation page.
- [[sources/docs-research--discovery-governance-20261105]] — second-pass collection; exact reviewed scope and evidence limits on the citation page.
- [[sources/docs-research--empirical-20261105]] — second-pass collection; exact reviewed scope and evidence limits on the citation page.

## Mintlify agent-documentation evidence

- [[sources/mintlify--agent-documentation-docs]] — scope, evidence and registered source anchors.
- [[sources/mintlify--agent-docs-research]] — scope, evidence and registered source anchors.
- [[sources/mintlify--docs-url-discovery-bench]] — scope, evidence and registered source anchors.

## Security audit skill — 2026-11-06

- [[sources/cloudflare--security-audit-skill]] — pinned local source at `c1c8a8c`, all 22 file hashes, 49 line ranges and executed validator-test receipt; findings in [[artifacts/skills/security-audit]].

- [[sources/lhchavez--managed-agent-environments]] — complete X advisory and three images, twelve supporting captures with partial/evidence limits.
- [[sources/replit--agent-habitat-architecture]] — separate dated white-paper capture; proposed controls and maturity criteria.

- [[sources/vercel--introducing-schedules]] — full official announcement and both examples.
- [[sources/vercel--schedules-docs]] — seventeen named captures; retry/cancellation/version/time/identity contracts and documented conflicts.

- [[sources/thinking-machines--inkling-2-small]] — full article/HTML, 12 tables, embedded replay, seven chart fragments and two images.
- [[sources/thinking-machines--inkling-2-support]] — model card, release policy, Bridgewater study, Tinker contracts/pricing and pinned cookbook file; incomplete PMPP capture marked.

- [[sources/anthropic--components-of-agent-memory]] — full article/HTML and all fifteen figures; 20 hashed files.
- [[sources/anthropic--agent-memory-support]] — eleven supporting evidence files; partial CL-Bench capture explicitly marked.

## T3 Code — 2026-11-07

- [[sources/pingdotgg--t3code]] — full pinned shallow Git clone;66 registered anchors,173 source ranges and77 cited-file hashes. Ignored clone restored by manifest; case study in [[artifacts/projects/t3code]].

- [[sources/rubriclabs--always-on-agents]] — full article and seven static figure fragments; Nov 8 capture.
- [[sources/rubriclabs--agent-harness]] — full harness article/HTML.
- [[sources/rubriclabs--jev-use-cases]] — full Jev examples/HTML and comparison table; live demos not run.

## Typed decision cascade evidence — 2026-11-09

- [[sources/buzzoni--jev-engineering]] — full 115-block article, ten embedded Markdown entities and nine images.
- [[sources/typesafe--decision-model-docs]] — November contracts, confidence semantics and batching evidence; historical drift explicit.
