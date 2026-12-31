---
domain: projects
type: research-note
name: lauren-tan-parallel-engineering
status: research
last-reviewed: 2026-12-31
---

# Lauren Tan · What is allowed to land?

[First-person account and images](https://x.com/poteto/status/2137749795133354178) · [Image guide](../../../sources/poteto--parallel-engineering/snapshot.md) · [Research project](../README.md)

Tan describes staying close to the coordinator for research and direction. Four other people share the projects. A feature project and a performance project can work in parallel. The queue alone writes to main. This separates the number of people and agents exploring changes from the number of processes deciding what lands next. [[sources/poteto--parallel-engineering#roles]]

## Follow a change

1. **Explore independently.** The diagram assigns two builders and two reviewers to four models. The builders and reviewers are blinded. The slides favor reproducible findings and cap review at one or two rounds. They leave the exact information withheld and the method for choosing a winning patch unspecified. [[sources/poteto--parallel-engineering#integration]]
2. **Form a candidate.** Core changes travel alone. Other batches contain at most three changes. The queue checks one specific revision on Linux, macOS and Windows. If it fails, the queue splits the batch to isolate trouble. The project uses no PRs. That detail tells us the queue carries substantial responsibility for traceability and exclusion of other writers. [[sources/poteto--parallel-engineering#integration]]
3. **Challenge the tests.** Tan describes planting defects that the tests must detect, reproducing scheduling faults from seeds, proving bounded properties and rejecting empty runs. For performance work she alternates baseline and candidate measurements in A–B–B–A order and examines counters and memory. [[sources/poteto--parallel-engineering#checks]]
4. **Challenge the instructions.** Skills express goals, tradeoffs and review judgment. Tan describes comparing skill edits blind, including removal trials to identify rules that do no useful work. The source provides no sample sizes or scores. [[sources/poteto--parallel-engineering#skills]]

## Where this can fail

A failure that disappears when a batch is split can be an interaction. Each half might be safe on its original base. Once the first lands, the second has a new base. In the [print replay](../experiments.md), accepting the two original results would publish the exact combination that failed. Retain the failed pair and rerun the next candidate against the updated base. This is a stress test of the idea. The slides do not say how Tan handles this case.

Tan's [earlier account](../../../artifacts/projects/tibo-dog.md) describes using recorded inputs to replay a simulation. It offers a concrete illustration of reproducibility. The December post does not identify the new project as that game. [[sources/poteto--tibo-engineering#deterministic-replay]]

## What the numbers support

Tan reports 4,654 commits, one revert and 227 catches before integration over seven days. The charts mark a repository rewrite during that period. A revert count misses forward fixes, and the catch count does not establish how many distinct defects would have reached users. The [daily counts](../../../sources/poteto--parallel-engineering/snapshot.md) also illustrate why the time denominator matters. [[sources/poteto--parallel-engineering#counts]]

## What we'd steal

- ★ Test the exact combined revision. Carry forward the failed combination as a regression case.
- ★ Pick a plausible broken version in advance and require the verification to reject it.
- Give a reviewer the goal, constraints and diff before exposing the builder's rationale. Track unique reproducible findings per review hour.
- Keep a separate performance baseline, compare identical workloads and record tail latency and memory alongside average speed.
- Try deleting a skill instruction against held-out tasks. Keep the simpler version when the difference is negligible and no required protection is lost.

## Patterns demonstrated

[[patterns/behavioral/evidence-gated-completion]] explains the acceptance test. [[patterns/quality-bar/revision-bound-review]] is a related proposal about which version a review describes. An exact revision in CI alone does not prove that a reviewer inspected it.

## Open questions

Who chooses between builds, how are correlated errors detected, and what happens if all platforms pass but no relevant test ran? See the [study designs](../open-questions.md).
