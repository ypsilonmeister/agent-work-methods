---
name: live_service_state_checks
description: |
  Verify a running service's real state from its own source of truth (its database, processed/archive folders, daemon logs, and the running process's start time) before reporting or changing it. Git status, diffs and input-folder listings are hints only: files move after ingestion and committed code can differ from what the running process loaded. Use whenever you report on, restart, or modify a live service.
---

# Live Service State Checks

## Find the source of truth first

- Identify where the service itself records the state you are about to report or change, such as its database, its processed or archive folder, its daemon log and the start time of the running process.

- Treat git status, a git diff and a listing of the input folder as hints only, because untracked files can be moved after ingestion and committed code can differ from what the running process loaded.

- Check the running process start time against the time the code or prompt files changed, and say plainly when a restart is still needed before a change is live.

## Verify a claimed state change

- Confirm ingestion or completion in at least two places that the service writes itself, for example matching rows in its database and the moved files under its processed folder.

- Read the daemon log for the relevant marker lines in the same time window, and use the absence of those lines as evidence that an action did not run.

- Report what each source showed when you correct an earlier claim, and name the source you relied on too narrowly the first time.

## Stage a live mode change

- Read the design or handoff notes for the intended rollout sequence before changing a live mode, and follow a staged order such as shadow before decision when the notes specify one.

- Check for pending evaluations, baseline comparisons or sibling work that depends on the current mode, and hold the flip until those finish or the user decides with that conflict in view.

- Read an instruction to integrate or build a feature as permission to build and test it, not as permission to make it the live gate, unless the user names the live switch itself.

## Confirm the switch and be ready to roll back

- After any mode change or restart, verify the new process is running, the log shows the new mode and no unintended post or validation ran during the transition window.

- Record the exact window the new mode was live and the evidence you checked, so a later rollback claim of no mixed output can be verified rather than asserted.

- Roll back to the previous mode first and explain afterwards when a conflict surfaces, keeping the service in the safer staged state while the user redecides.

## Finding tools and references

- Check the agent's available tools, installed skills, and official documentation for the task.
- If the task requires an integration and none is available, look for a maintained API or MCP server and follow the host environment's setup instructions. If setup is unavailable, use the inputs and tools you have for the steps they support and report any checks you could not perform.

## Alternatives for better results

- Prefer a short read only probe of the database and log over asking the user whether a change took effect, because the user often cannot see ingestion or process state directly.

- Build and test on a host that can run the service when the production host cannot build from your session, then verify the deployed state on the production host itself.
