---
name: delegated_coding_job_verification
description: |
  Verify delegated coding-agent jobs before and after they run: pin the exact model identifier and probe it in the worker's launch form, keep worker artifacts out of the branch, check diffs and merge conflicts on the authoritative surface, and diagnose failures in the worker's launch context. Use when dispatching work to, or accepting deliveries from, coding agents.
---

# Verify Delegated Coding Job Deliveries

## Pin and probe the model before dispatch

- Write the exact model identifier into every job instruction instead of relying on the agent CLI default on that host, because a default can silently point at a model whose launch window ended or whose usage credits are empty.

- Probe the pinned identifier with a trivial run in the same launch form the worker will use before dispatching real work, and treat a model name you have not probed as unverified even when a sibling identifier looks symmetric.

- Record which identifier the probe confirmed, so a later correction to the identifier updates future job instructions and does not leave already queued jobs ambiguous.

## Keep worker artifacts out of the branch

- Tell the worker in the job instruction which files are deliverables and that its own working notes, run summaries and logs are not deliverables and must never be committed.

- Check the branch diff and the commit list yourself before creating or updating a pull request, and remove any worker generated file that is not part of the task before the branch goes any further.

- Repeat the diff check after every fix round, because a cleanup commit on one branch does not stop the next job from committing its summary again.

## Verify the delivery and any conflict resolution

- Read the actual diff, build result and test result for the delivery instead of accepting the worker summary, and reproduce at least the headline claim, such as a regression test failing on the old code and passing on the fix.

- After resolving merge conflicts, diff the resolved files against both parents and search the result for content that a merged pull request deliberately removed, such as a feature that was blocked or hidden, because a clean mergeable status and passing tests do not catch a removed feature leaking back in.

- Send any leak or regression you find back to the original implementer session for the fix, then re-verify the resolved result yourself before reporting it as clear.

## Diagnose failures in the worker launch context

- Require the worker summary to carry the raw error text verbatim, and never let a summary replace the raw error with the worker's own diagnosis of the cause.

- Reproduce a failure such as a push or CLI rejection in the exact launch form the worker used, with the same permission mode and environment, before attributing it to credentials, permissions or the remote service.

- Probe in layers when the first attribution is uncertain, checking the credential on its own, then a read call, then a harmless dry run write, and withdraw the earlier attribution in the record when a layer contradicts it.

- Fall back to a coordinator relay only after the in-context probe confirms the write path is blocked, and state the confirmed raw error in the handoff when you do.

## Verify chain state on the authoritative surface

- Before launching a chain, verify on the target host itself that every input the jobs will consume is present there, such as data files, a checkout or a prepared workdir, and name the host you checked in the chain record.

- Stop the chain before dispatch when an input is missing on the target host, and fix the placement first instead of letting a worker discover the absence or work around it with fabricated data.

- When a job reports failure, check the pushed branch head, the commit list, CI status and the pull request state before re-running any implementation, because the failure may have happened at the final reporting stage after the work already landed.

- Re-register only the stages that are actually missing when that check shows the work landed, such as review or publish, and record the pushed head you verified so the replacement stages target it.

- Verify a publish step on GitHub itself, by reading the pull request draft flag and mergeable state, and never treat a worker summary, a PASS label or a summary file as proof that a pull request was readied or merged.

- Treat summary files in a shared workdir as untrusted for state, because a later job in the same workdir can overwrite or leave stale the summary an earlier job wrote, so size or content matching another job is a reason to check the external surface directly.

## Record the delivery for the next round

- Record the pull request, job, agent, host, workdir, branch and session identifier in the project ledger at delivery time, so a later fix round can resume the original implementer instead of starting cold.

- Leave findings that need a human decision on the pull request itself rather than stopping the pipeline, and report the delivery with what you verified, what you did not verify and what remains open.

## Finding tools and references

- Check the agent's available tools, installed skills, and official documentation for the task.
- If the task requires an integration and none is available, look for a maintained API or MCP server and follow the host environment's setup instructions. If setup is unavailable, use the inputs and tools you have for the steps they support and report any checks you could not perform.

## Alternatives for better results

- Verify a small sample of low risk deliveries lightly and reserve the full diff, conflict and probe routine for branches that touch shared files, resolve conflicts or carry a failure, so verification effort tracks the stakes.

- Ask the reviewer agent to run the same removed feature search on conflict resolutions, so the leak check does not depend on one reader remembering it.
