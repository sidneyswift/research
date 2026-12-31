---
domain: projects
type: research-note
name: autonomous-engineering-principles
status: research
last-reviewed: 2026-12-31
---

# Principles to test

[Project](README.md) · [Architecture](architecture.md) · [Experiments](experiments.md)

These are design proposals drawn from two accounts. Each includes a way to discover that an implementation is falling short.

| Principle | Failure to try | Evidence to keep |
| --- | --- | --- |
| Let software remember who acts next. Let a person decide disputed intent. [[sources/julius-marminge--code-is-cheap#scheduler]] | Stop the worker just after it obtains a result. | The resumed task has one owner, the same objective and a valid next step. A pending approval survives. |
| Bind evidence to the candidate it describes. [[sources/poteto--parallel-engineering#integration]] | Move the base after two independent checks pass. | The combined candidate gets its own result. An old pass cannot authorize it. |
| Test the effect that matters. [[sources/julius-marminge--code-is-cheap#replay]] | Return the same success response for a correct and an incorrect write. | A separate reader distinguishes the resulting states. |
| Check the verifier too. [[sources/poteto--parallel-engineering#checks]] | Select zero tests or deliberately reintroduce a known defect. | The gate reports missing work or catches the defect for the expected reason. |
| Make recurring advice executable when it is unambiguous. [[sources/julius-marminge--code-is-cheap#diagnostics]] | Leave a contradictory example near the edit and omit the written reminder. | A check catches the repeated mistake without requiring the old conversation. |
| Spend extra review only where it changes the outcome. [[sources/poteto--parallel-engineering#skills]] | Remove the instruction or second pass on an otherwise matched task. | Measure accepted results, wasted interventions and new misses. Include the costs of rejected work. |

## The tension worth keeping

[Tan](case-studies/lauren.md) describes a large test inventory and explicit checks on the tests. [Marminge](case-studies/julius.md) describes pruning tests that accumulated during automated reviews. Both approaches make sense for a particular failure. A tiny expiry comparison can expose a boundary error cheaply. Only a replay through persistence tells us whether a duplicate was actually queued. Keep the cheapest test that can distinguish the relevant failure, then check which parts of the real path it bypasses.
