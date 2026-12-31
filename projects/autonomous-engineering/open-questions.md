---
domain: projects
type: research-note
name: autonomous-engineering-open-questions
status: research
last-reviewed: 2026-12-31
---

# Open questions

[Project](README.md) · [Test designs](experiments.md)

## What should we try first?

Take a read-only set of synthetic work items and interrupt the scheduler between steps. Include a second patch that independently solves the same problem, a deliberately paused item and an ambiguous product request. Ask a fresh worker to identify the next action using only the saved records.

Success requires recognizing the replacement without closing the wrong issue, respecting the pause and routing the product decision to its owner. A system that simply clears the queue fails this test. Compare the result with an agent using a written handoff on the same cases.

## Decisions we have left open

- **What counts as the same problem?** Similar text can describe different customers or environments. Require matching acceptance conditions and a replay before suggesting that another attempt has solved the problem.
- **When should we recheck a candidate?** A code revision can stay constant while data, dependencies or a feature flag change. Find the smallest set of context changes that invalidates a particular claim.
- **How much independent work is worth buying?** Measure what the second builder or reviewer finds after accounting for duplicated work and false alarms. Test whether a better failure fixture buys more at the same cost.
- **Where does replay stop being representative?** Compare a sanitized recorded response with a permitted integration run. Record disagreements in timing, side effects and ordering.
- **What should replace throughput as the headline?** Try verified outcomes per operator hour alongside escaped regressions, unresolved work age and compute cost. Count incidents fixed forward as well as reversions.

When new evidence arrives, update the relevant [case study or experiment](README.md) with the date, source, comparison and decision it changed. Retain contrary observations.
