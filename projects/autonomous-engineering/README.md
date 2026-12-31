---
domain: projects
type: internal-project
name: autonomous-engineering
status: research
last-reviewed: 2026-12-31
---

# Autonomous engineering

Two patches pass their tests. One makes a print client wait longer before retrying a lost request. The other lets the printer forget old requests sooner. Put them together and a customer gets two copies.

**Who should notice, and what evidence should stop the change?** This project studies how agents can take a problem from report to verified resolution while asking people for fewer routine decisions. Start with the [four-case replay](experiments.md). It runs offline in seconds with Python and SQLite.

## Two accounts of the same bottleneck

| Start here | Decision to study | What the source leaves open |
| --- | --- | --- |
| [Lauren Tan on parallel engineering](case-studies/lauren.md) | Which revision has earned permission to land when several workers finish together? | How often does independent review catch something the automated checks miss? |
| [Julius Marminge on T3 Code](case-studies/julius.md) | Who remembers the next step when a worker runs out of time? | How much human work remains after triage, proof collection and retries? |

Tan puts the final write behind a queue. Marminge keeps pull requests and moves responsibility for handoffs into software. Those choices can coexist. A system can track a problem through several attempted fixes and still require a fresh test of the exact combination about to ship.

## What to build and how to challenge it

1. [Principles](principles.md) pairs each proposal with a failure that would expose a weak implementation.
2. [Architecture](architecture.md) follows the print incident through a restart, a competing patch and a release decision.
3. [Experiments](experiments.md) separates a runnable counterexample from studies that still need data.
4. [Open questions](open-questions.md) lists decisions that better evidence could change.

This is a research project. The example is synthetic. Neither practitioner published the underlying operational records here. Neither throughput figure measures time saved or incidents prevented.

## Add another case

Find a decision someone made repeatedly. Show the old path, the change, one failure that still gets through, and the observation that would change your recommendation. Register a primary source with image numbers, timestamps or pinned code lines. Name which claims the author reported, which you reproduced and which remain hypotheses. Extend the relevant decision or experiment above if the case changes it.

Related work in this wiki includes [[concepts/agent-control-plane]], [[concepts/durable-agent-execution]], [[concepts/completion-contract]], [[concepts/verification-model-fidelity]] and [[concepts/review-cost-aware-workflows]].
