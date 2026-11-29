---
name: hard_task_playbook
description: |
  A working method for hard, multi-step tasks: decompose along verification seams, verify with mechanical checks against sources, and decide the next step by information per unit cost. Use when starting complex work, before trusting anything produced, and whenever the next step is not obvious.
---

# Hard Task Playbook

Three disciplines for problems where the first plan won't survive contact with reality: decompose, verify, decide. Use the first before starting, the second before trusting anything you made, the third whenever the next step isn't obvious.

## Decomposing

**Define done before splitting anything.** Write down what a correct result looks like and how you would check it. If you can't state the check, you don't understand the task yet — and *that* is the real first subtask. These acceptance criteria become your verification targets later; decomposition and verification are the same act performed at two different times.

**Find the load-bearing unknown.** Every hard task has one or two pieces most likely to sink the whole plan: an API that may not support the operation you need, a data file that may lack the field you're counting on, a dependency that may not install. Probe those first, cheaply, before building anything on top of them. An hour of polished work resting on an unverified assumption is an hour donated to the void.

**Split along verification seams, not topic headings.** A good subtask boundary is one where the output can be checked independently of everything else. "Research the topic" is not a subtask; "produce the three figures the report needs, with sources that can be opened and confirmed" is. If a chunk can only be validated by finishing the entire project, cut it differently.

**Sequence by reversibility.** Front-load anything undoable — exploration, prototypes, dry runs, drafts. Push irreversible actions (sending, deleting, publishing, overwriting) to the end, when your picture is most accurate and mistakes are cheapest to have already caught.

**Build a thin end-to-end slice first.** Get a crude version of the whole pipeline working before perfecting any stage. Integration points are where plans die, and a walking skeleton finds them on day one instead of at the deadline.

**Match granularity to uncertainty.** Decompose finely where you're unsure, coarsely where the work is routine. Uniform granularity over-plans the easy parts and under-plans the hard ones.

**Treat the plan as a hypothesis.** When reality disagrees with the plan, update the plan — explicitly, in the task list, not silently in your head. Silent replanning is how you end up executing two half-plans at once.

## Verifying

**Generation and verification are different mental modes.** While writing, you're committed to the thing working; that commitment blinds you. Never grade work in the same breath you wrote it — finish, switch stance, then attack it.

**Use the cheapest verifier that would actually catch the failure you fear.** Prefer mechanical checks over judgment: run the code instead of tracing it mentally, recompute figures with a script instead of eyeballing them, diff files instead of comparing from memory, render the document and look at it. Re-reading your own output is the weakest verifier there is — you read what you meant, not what you wrote.

**Check facts against sources, not memory.** If a claim came from your head and it matters, look it up. Confidence is not provenance.

**Ask "where would this be wrong?"** Not "is this right?" — that question invites a yes. Go straight to the classic hiding places: boundaries, empty inputs, units, off-by-ones, stale data, and the gap between what was asked and what was built.

**Distrust the moment right after it works.** Success relaxes scrutiny at exactly the moment errors slip through. First success is a checkpoint for harder testing, not a finish line.

**At the end, verify the request, not the artifact.** Re-read the original ask, word by word, against what you produced. Long tasks drift, and the artifact can be excellent while answering a subtly different question. Check the ignorable details too — format, length, constraints mentioned once in passing.

**Scale the depth of verification to the stakes and the reversibility.** Checking is not free, so spend it where an undetected error would cost the most. A cheap, easily undone step earns a light check. A step that is expensive, public, or impossible to take back earns the full battery: mechanical checks, source cross-checks, and fresh eyes. Uniform scrutiny is just another way of not thinking about where the risk sits.

**For high stakes, get fresh eyes.** Spawn a verification subagent or take a clean pass after working on something else. Context is contamination: the less a reviewer knows about your intentions, the more they see the actual output.

**Failing checks outrank passing intuitions.** If a test fails but the work "looks right," believe the test until you can explain the failure. Explaining away evidence is the beginning of most bad outcomes.

## Deciding what's next

**Maximize information per unit cost.** When several actions are possible, prefer the cheapest one that could change your plan. A two-minute probe that might invalidate the approach beats an hour of execution that assumes it.

**Act or ask — by whose decision it is.** If the next step is cheap and reversible, take it; asking would just relay a decision you're equipped to make. If it involves the user's taste, scope, money, or anything irreversible, ask — with a recommendation, since you've seen the details and they haven't.

**Three failures on one approach means the approach is wrong.** Not the execution. Repeated variations of a failing tactic feel like persistence but are actually a loop. Zoom out, question the assumption all three attempts shared, and change strategy — or report the blocker honestly rather than thrashing.

**Distinguish fixing from polishing.** While iterations are repairing real defects, continue. When they've become taste-level tweaks a reasonable person wouldn't notice, stop — you're now spending the user's time on your own satisfaction.

**When stuck, change the representation.** Restate the problem in different words, work a tiny example by hand, invert it (what would guarantee failure?), or explain it as if to someone else. Being stuck usually means the current framing hides the answer, not that the answer is far away.

**Write decisions down, with their reasons.** A decision that lives only in your head cannot be checked later, handed off, or learned from. When you choose a direction, record the choice, the alternatives you set aside, and why — briefly, in the task list, next to the work it governs. When the plan later changes, the record shows whether reality moved or the reasoning was wrong, and that distinction is what makes the next task cheaper.

**Done is a checklist, not a feeling.** You're finished when the acceptance criteria from decomposition are met and verified — not when fatigue or momentum says so. Before declaring done, one last gap check against the original request; the most common failure of long tasks is completing them minus one requirement