---
domain: creators
type: index
last-reviewed: 2026-12-31
---

# Creators

- [[creators/timo-schick]] — tool-learning/evaluation evidence.

- [[creators/berkeley-function-calling]] — tool-learning/evaluation evidence.

- [[creators/julius-marminge]] — T3 Code engineering and operator decisions.

- [[creators/lauren-tan]] — pstack author; engineering judgment, parallelism, and verification.


The people and orgs producing the artifacts we study. Context, not the main event — but useful for spotting house styles and tracking who's worth following.

Each creator page uses [../_schemas/creator.md](../_schemas/creator.md).

## Orgs

- [[creators/caldoai]] — Caldo Skills publisher; untangle-codebase methodology.

- [[creators/typesafe-ai]] — Jev typed-decision API and model-contract documentation.

- [[creators/shopify]] — commerce APIs and negotiated agent-facing shopping capabilities.

- [[creators/stripe]] — API case study: [[artifacts/projects/stripe-api]].

- [[creators/ftrack]] — API case study: [[artifacts/projects/ftrack-api]].

- [[creators/gusto]] — API case study: [[artifacts/projects/gusto-api]].

- [[creators/cloudinary]] — API case study: [[artifacts/projects/cloudinary-api]].

- [[creators/salesforce]] — API case study: [[artifacts/projects/salesforce-api]].

- [[creators/sap]] — API case study: [[artifacts/projects/sap-sales-api]].
- [[creators/ietf]] — API design evidence in [[concepts/business-platform-api-design]].

- [[creators/aws]] — API design evidence in [[concepts/business-platform-api-design]].

- [[creators/microsoft]] — API design evidence in [[concepts/business-platform-api-design]].

- [[creators/google]] — API design evidence in [[concepts/business-platform-api-design]].

- [[creators/superplane]] — workflow engine, software factory and integrated runners.

- [[creators/open-inspect]] — background coding-session control plane and multi-harness sandbox runtime.

- [[creators/nvidia]] — Auto-Ontology semantic context, curated MCP and companion evaluation tooling.

- [[creators/braintrust]] — trace-query infrastructure, investigations and evaluations; studied through article and vendor docs.

- [[creators/humanlayer]] — org behind the HumanLayer/Riptide collaborative coding-agent platform and RPI workflow; source investigation emphasizes human review cost, task continuity, and runtime boundaries.

- [[creators/anthropic]] — sets the Agent Skills spec; ships demonstration skills + plugins + Cowork marketplace + the Claude API + the Managed Agents API + the financial-services reference marketplace
- [[creators/every]] — a media-and-software company that both writes about and builds with agents; origin and home of **compound engineering**. Ships [[artifacts/plugins/compound-engineering]] (Kieran Klaassen, GM of Cora) + the essays/guide behind it (amplified by CEO Dan Shipper). The wiki's first non-Garry tested skill pack.
- [[creators/openai]] — frontier lab behind GPT and the **Codex** agentic-coding CLI. The wiki's first OpenAI entry, via the Codex **Goals** feature ([[artifacts/projects/codex-goals]]) and the cookbook guide documenting it; supplied the non-Garry example that confirmed [[patterns/behavioral/skill-as-method-call]]. Counterweight to Anthropic for testing whether a "pattern" is field-level or one ecosystem's house style.
- [[creators/vercel]] — the frontend-cloud company behind Next.js, the AI SDK, and the Workflow SDK; ships **eve** ([[artifacts/projects/eve]]), an open-source filesystem-first framework for durable backend AI agents ("Next.js for agents"). The wiki's first **platform/infra** creator (not a model lab, not a skill author) and first artifact at the **harness/runtime tier** — the long-missing "thin harness" middle. Grounds [[concepts/filesystem-first-agent-framework]] + [[concepts/durable-agent-execution]].
- [[creators/forward-future]] — **Matthew Berman**'s AI media brand ("Make the future legible"). Ships the open-source **Loop Library** ([[artifacts/skills/loop-library]]) — a curated, submission-driven catalog of repeatable agent **loops** + an installable find/adapt/design skill. The wiki's first **curator/aggregator** creator (a cross-builder anthology, not a single-author pack) and first whose artifact is a *catalog of prompts*. House style: bounded autonomy (every loop names how it verifies and when it stops), plain-language onboarding that hides the jargon.

- [[creators/ahrefs]] — the largest SEO tooling company; publishes large-scale data studies on AI search citation behavior. Tim Soulo (CMO) is the public voice. Contributes research/data (not agents/skills) that informs how content and documentation should be designed for AI discoverability.
- [[creators/prodmgmt-world]] — independent commercial publisher of [[artifacts/plugins/pm-os]] (paid PM skill bundle, claude-code + cursor + cowork). The wiki's first **commercial** creator — sells agent content as a versioned product (CHANGELOG, upgrade-migration skill) rather than sharing a repo.

## Individuals

- [[creators/mr-buzzoni]] — Jev engineering/cascade playbook, with cost and version claims qualified.
- [[creators/nutlope]] — source and recorded evidence for the Jev/Kimi fraud demo.

- [[creators/luis-hector-chavez]] — Replit-affiliated author of the managed-agent-environment advisory.

- [[creators/hanrong-zhang]] — co-first author of Skill++ with Minghao Liang; skill access stability/plasticity.

- [[creators/ankur-goyal]] — author of The Trace Lake; production evidence and evaluation loops.

- [[creators/garry-tan]] — President & CEO of Y Combinator. Ships `gstack` and `gbrain`; author of the 8-part **"AI Explainer" essay series** (the source for the wiki's `thin-harness-fat-skills` / `resolver-routing-table` / `latent-vs-deterministic` / `diarization` / `complexity-ratchet` / `skill-pack-bundle` patterns). Bridge between Anthropic's ecosystem and the founder/builder community.
- [[creators/prodmgmt-world]] — George Nurijanian (gnurio / @nurijanian), New Zealand. Sells **PM OS** ($99 one-time; [[artifacts/plugins/pm-os]]) — the wiki's first **commercial, closed-source** creator and first **non-engineering vertical** auteur. House style: *enforcement over suggestion* (pre-flight attestation, Context Guard, imperative hook directives) + a coach-not-doer product philosophy.
- [[creators/matt-pocock]] — Matt Pocock (@mattpocock, UK), TypeScript educator (Total TypeScript / AI Hero). Ships [[artifacts/plugins/mattpocock-skills]] — at **135K★**, the wiki's highest-starred source and first **individual-engineer pack via skills.sh**. House style: *fundamentals over frameworks*, small/composable/model-agnostic skills grounded in classic SWE books, **predictability** as the root virtue — the near-perfect inverse of prodmgmt.world's enforcement-heavy approach. Defines [[concepts/skill-invocation-axis]] + [[concepts/ubiquitous-language-for-agents]].
- [[creators/shl0ms]] — GitHub handle `SHL0MS` (real name undisclosed). Ships [[artifacts/projects/skill-diffs]] — a commit-history mining pipeline + dataset + companion linter/eval tools for training a "skill curator" model. The wiki's first **dataset-and-tooling-pipeline** creator (not a skill/plugin/framework author) and lowest-traction source to date (0★, 75 HF downloads/month) — cited for evidence quality, not adoption. House style: evidence-first and unusually self-skeptical about its own training gold. Defines [[concepts/commit-history-as-training-data]] + [[concepts/imitation-vs-correctness-eval]].

- [[creators/deepseek]] — Harness team, super-agent essay and companion prototype.
- [[creators/kody-hq]] — agent cloud and compact capability interface.

- [[creators/philipp-schmid]] — Code Mode article author; typed execution bridges and context control.

## MCP project — 2026-11-04

- [[creators/model-context-protocol]] — protocol and official extension maintainers; separate from vendor-specific [[creators/openai]] extensions.

- [[creators/daniele-procida]] — documentation research contributor/publisher.

- [[creators/writethedocs]] — documentation research contributor/publisher.

- [[creators/gitlab]] — documentation research contributor/publisher.

- [[creators/cloudflare]] — documentation research publisher and creator of [[artifacts/skills/security-audit]].

- [[creators/jeremy-howard]] — documentation research contributor/publisher.

- [[creators/github]] — documentation research contributor/publisher.

- [[creators/twilio]] — documentation research contributor/publisher.

- [[creators/alex-cummaudo]] — documentation research contributor/publisher.

- [[creators/daye-nam]] — documentation research contributor/publisher.

- [[creators/michael-nygard]] — documentation research creator/maintainer context.

- [[creators/simon-brown]] — documentation research creator/maintainer context.

- [[creators/arc42]] — documentation research creator/maintainer context.

- [[creators/backstage]] — documentation research creator/maintainer context.

- [[creators/pagerduty]] — documentation research creator/maintainer context.

- [[creators/kubernetes]] — documentation research creator/maintainer context.

- [[creators/django]] — documentation research creator/maintainer context.

- [[creators/rust]] — documentation research creator/maintainer context.

- [[creators/python]] — documentation research creator/maintainer context.

- [[creators/sphinx]] — documentation research creator/maintainer context.

- [[creators/algolia]] — documentation research creator/maintainer context.

- [[creators/docusaurus]] — documentation research creator/maintainer context.

- [[creators/read-the-docs]] — documentation research creator/maintainer context.

- [[creators/w3c]] — documentation research creator/maintainer context.

- [[creators/martin-robillard]] — documentation research creator/maintainer context.

- [[creators/michael-meng]] — documentation research creator/maintainer context.

- [[creators/frances-liu]] — documentation research creator/maintainer context.

- [[creators/zhijun-gao]] — documentation research creator/maintainer context.

- [[creators/mintlify]] — agent documentation platform and first-party engineering research.

- [[creators/upstash]] — publisher of a studied agent documentation/evaluation platform.
- [[creators/fern]] — publisher of a studied agent documentation/evaluation platform.
- [[creators/readme]] — publisher of a studied agent documentation/evaluation platform.
- [[creators/intel]] — publisher of a studied agent documentation/evaluation platform.

- [[creators/replit]] — publisher of the proposed Agent Habitat architecture and maturity rubric.

- [[creators/thinking-machines]] — Inkling 2 Small and scoped Tinker supporting evidence.

- [[creators/pingdotgg]] — Ping.gg organization; T3 Code publisher.

- [[creators/rubric-labs]] — architecture/decision-model field guides; no runtime audited.
