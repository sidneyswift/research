---
domain: projects
type: research-note
name: julius-marminge-maintenance
status: research
last-reviewed: 2026-12-31
---

# Julius Marminge · Who remembers the next step?

[Effect Days talk](https://www.youtube.com/watch?v=fJNLcpE52qg) · [Timestamp guide](../../../sources/julius-marminge--code-is-cheap/snapshot.md) · [Research project](../README.md)

At [5:00](https://youtu.be/fJNLcpE52qg?t=300), Marminge describes a familiar maintenance job. He could ask an agent to audit a contribution and another to take it over. He still had to notice when the audit was finished, decide what happened next and start the next worker. Faster workers increased the number of handoffs competing for his attention. [[sources/julius-marminge--code-is-cheap#handoffs]]

He reports 4,173 merged PRs in October and 6,903 in November. He also describes stopping an early automation after regressions. The counts do not identify which changes were automated, how much rework followed or whether quality improved. [[sources/julius-marminge--code-is-cheap#volume]]

## Five changes to the workflow

| Point in the talk | What changed | A test of the claim |
| --- | --- | --- |
| [9:25](https://youtu.be/fJNLcpE52qg?t=565) | Recurring review comments become diagnostics. An API example adds schema decoding and tracing. Existing code teaches the next model which patterns to copy. | Feed the client a rate-limit response. Does it preserve the actual cause when no user data is returned? |
| [14:20](https://youtu.be/fJNLcpE52qg?t=860) | A recorded agent session replaces the variable model response. The application still orchestrates the work and persists its result. | Restart the reader and inspect what survived. A test of the outgoing call alone cannot answer this. |
| [15:50](https://youtu.be/fJNLcpE52qg?t=950) | A narrow assignment states the desired change, exclusions and verification. The reviewer sees matching search results before and after a Unicode highlighting fix. | Run both versions on the same query and text. Check the displayed highlight as well as the returned match. |
| [18:45](https://youtu.be/fJNLcpE52qg?t=1125) | Workers handle triage, implementation, review and evidence. Platform-specific failures need access to the affected environment. | Give a Linux worker a Windows-only symptom. Does it route the job to a suitable runner or silently report success? |
| [20:30](https://youtu.be/fJNLcpE52qg?t=1230) | A workflow engine takes over scheduling after agents skip checks and lose track of PRs. Operators decide ambiguous intent and sensitive actions. | Interrupt a worker after an external action but before it records success. Can the next worker recover without repeating the action? |

The last column contains proposed tests. Sources for the mechanisms are [[sources/julius-marminge--code-is-cheap#diagnostics]], [[sources/julius-marminge--code-is-cheap#replay]], [[sources/julius-marminge--code-is-cheap#proof]] and [[sources/julius-marminge--code-is-cheap#scheduler]].

## The important boundary

At [22:05](https://youtu.be/fJNLcpE52qg?t=1325) Marminge presents the T3 workflow feature as an early prototype. The wiki's [earlier T3 source study](../../../artifacts/projects/t3code.md) examines persistence and review at a pinned revision. It cannot establish what ran in the later maintenance operation. A durable local record can tell a worker to resume without telling it whether a remote action succeeded.

## What we'd steal

- ★ Rehearse a lost acknowledgement. Make the recovery path inspect the external result before issuing another write.
- ★ Retain the same scenario on both sides of a patch. Use a recording for motion, a persisted result for a state change and a trace for ordering.
- Substitute the uncertain dependency at its boundary. Keep cheap deterministic tests for local rules and exercise the surrounding system for consequential claims.
- Promote a diagnostic only when a violation should block work and a developer knows how to correct it. Repair the example that future agents will copy.
- Separate a missing tool from a judgment call. Route the first to a capable worker and the second to a person with a specific decision to make.

## Patterns demonstrated

[[patterns/behavioral/latent-vs-deterministic-split]] applies to who owns transitions. [[patterns/behavioral/evidence-gated-completion]] applies to what lets a transition proceed.

## Open questions

How many items waited for human judgment, which proposed fixes reopened, and what fraction of interrupted jobs resumed safely? Those measures would help compare the two schedulers. See [experiments](../experiments.md).
