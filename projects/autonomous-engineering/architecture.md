---
domain: projects
type: research-note
name: autonomous-engineering-architecture
status: research
last-reviewed: 2026-12-31
---

# A workflow that remembers the problem

[Project](README.md) · [Runnable example](experiments.md) · [Unresolved choices](open-questions.md)

**Proposal.** Keep the work item stable while agents, branches and revisions change. A worker may disappear. The next worker should be able to discover the outstanding promise, inspect the evidence and know which action is allowed.

## Follow one incident

A customer asks for one poster. Sometimes the printer queues two. The team can change either the retry policy or the printer's storage policy.

| Event | What the system records | Next permitted action |
| --- | --- | --- |
| Report arrives | One work item. The expected result is one stored print job after a lost reply and retry. | Reproduce it with a synthetic request. Escalate if the expected behavior is disputed. |
| Two agents propose changes | Two attempts linked to the same item, each with a base, a patch and a scoped assignment. | Check each claim independently. Preserve a failing baseline. |
| Main changes | The previous result still describes the old candidate. | Construct the new candidate, determine required checks and reject any unexplained absence. |
| The combination fails | The reported reply is accepted but the spool contains two jobs. Both changes in isolation passed. | Keep the combination as a regression fixture. Never infer that splitting the batch cleared the interaction. |
| A replacement passes | The exact candidate, observed job count, test inputs and review are attached to the work item. | Recheck current authority and base before integration. Flag competing attempts for comparison. |
| The worker stops during integration | The intended operation and its stable key survive. Its outcome is unknown. | Read the destination first. Resume from a confirmed result, retry only with safe semantics, or hold for investigation. |
| The change lands | The integrated revision is known. Delivery and user acceptance can still be outstanding. | Check the target environment if required. Resolve only the claims covered by evidence. |

## What has to survive a restart?

- **Work item** — objective, acceptance conditions, exclusions, decision owner, current state and next trigger.
- **Attempt** — work item, owner, lease expiry, base revision and candidate identity. An expired lease permits reassignment only after checking for outstanding effects.
- **Evidence** — candidate, environment, expected and observed results, test counts, negative control and artifact location. A reviewer needs enough context to reproduce the observation.
- **Action** — operation identity, authority for that scope, expected prior state, destination receipt and unresolved outcome. A duplicate event should lead back to the same operation.

A tracker and an existing CI service can host these records. Start by reading them. Build another service only after identifying a transition the existing systems cannot preserve.

## Three decisions for the operator

1. **Does the requested behavior belong in the product?** Show the disputed case and competing interpretations.
2. **Is the consequence authorized?** Show the affected environment and proposed action. Code review and deployment approval can have different owners.
3. **Did an ambiguous action already happen?** Show the last confirmed observation and the cost of a duplicate. Exhaust safe readback options first.

A missing runner is a routing problem. A failing test is evidence for an implementer. Neither automatically requires a person to move the work along.

This design combines [[concepts/agent-control-plane]], [[concepts/durable-agent-execution]] and [[concepts/completion-contract]]. The [case studies](README.md) motivate it. The [replay](experiments.md) exercises only the retry and receipt example, leaving the scheduler, permissions and deployment path unimplemented.
