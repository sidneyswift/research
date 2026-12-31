---
domain: projects
type: research-note
name: autonomous-engineering-experiments
status: research
last-reviewed: 2026-12-31
---

# Can a passing check miss a duplicate?

[Project](README.md) · [Source code](replay.py) · [Proposed workflow](architecture.md)

## Run the four combinations

From the repository root, with Python 3.9 or later and the standard SQLite module, run

```sh
python3 projects/autonomous-engineering/replay.py
```

A print spool accepts one poster request. Its first reply is lost after the database commits. The client retries with the same key. The printer remembers keys for a limited time. Each call opens a fresh database connection. The final reader counts queued jobs.

Patch A increases the retry delay. Patch B shortens receipt retention. Each change works on the original base. Apply both and the receipt expires before the retry.

| Version | Retry at | Receipt expires at | Reply seen | Stored jobs | Candidate |
| --- | ---: | ---: | --- | ---: | --- |
| Base | 5 s | 60 s | accepted | 1 | Pass |
| A alone | 30 s | 60 s | accepted | 1 | Pass |
| B alone | 5 s | 20 s | accepted | 1 | Pass |
| A and B | 30 s | 20 s | accepted | 2 | Reject |
| Boundary control | 30 s | 30 s | accepted | 2 | Reject |
| Repaired example | 30 s | 31 s | accepted | 1 | Pass |

**How to read the result.** The program exits successfully if it reproduces all six outcomes, including the expected failures. Every observed reply says the same thing. Reading the stored jobs distinguishes the outcomes. Checking the two patches individually misses the interaction. The boundary control exposes an off-by-one error because the spool discards a receipt at the instant it expires.

This is a synthetic demonstration of [Tan's combined revision check](case-studies/lauren.md) and [Marminge's application replay](case-studies/julius.md). The seconds are logical inputs. No printer, network, model or external service is involved. A 31-second lifetime only repairs this schedule. Real systems must account for the longest possible retry, delayed delivery and concurrent requests, or enforce uniqueness on the durable job itself.

## Studies to run next

These are proposals. The replay above does not establish any result for them.

| Question | Comparison and control | What would change the decision? |
| --- | --- | --- |
| Does durable scheduling help? | Give both a runbook-driven agent and a persisted scheduler the same work, permissions, tools, budget and interruptions. Drop an acknowledgement, terminate a worker and deliver one event twice. Include an uninterrupted control. | Compare missed items, duplicate effects, unauthorized transitions, human minutes and time to verified completion. Reject a faster approach that repeats an effect or skips a required check. |
| Does another reviewer pay for itself? | Randomize matched changes between one reviewer and two independent reviewers under equal total time. Include known defects and clean changes. Hide the author and the other reviews. | Count unique reproduced defects, false alarms, escaped defects and review time. If extra review mainly repeats findings, reserve it for the classes where it helped. |
| Does the skill earn its context? | Compare old, edited and removed instructions on held-out tasks. Randomize output order for blinded graders. Hold tools, model, budget and mandatory controls fixed. | Score the resulting artifact and correction time. Treat an inconclusive result as uncertainty. Never remove an authorization check on the basis of writing quality. |
| Is the performance change real? | Run baseline, candidate, candidate, baseline on an identical workload. Repeat with the order reversed. Separate cold starts from warmed runs. | Record memory, latency distribution, output equivalence and run-to-run variation. Reconsider a gain that vanishes when the order changes. |

For each trial, retain the version, conditions, failed runs and equal-budget baseline. Count completed user outcomes once even if multiple patches contributed.
