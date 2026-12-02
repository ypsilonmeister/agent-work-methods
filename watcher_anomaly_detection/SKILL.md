---
name: watcher_anomaly_detection
description: |
  Detect stalls and anomalies in watchers and long-running jobs: define progress (not just liveness), bound the stall interval, preserve the last progress evidence, and verify a new check by replaying the recorded miss. Use when a watcher, cron job, or long-running process may be silently stuck.
---

# Detect Anomalies in Watchers and Long Running Jobs

## Define progress, not just liveness

- Define what progress looks like for the watched thing before relying on a watcher, such as a new output file, a log line advancing, a commit appearing, CPU time rising, or a state timestamp changing.

- Treat a process that is alive but shows no progress signal for a bounded interval as stalled, and report it as stalled rather than as running.

- Set the stall interval from the work itself, such as the longest normal gap between test output and a commit, and state the interval in the watcher so a later reader can judge it.

- Preserve the last progress evidence when you declare a stall, including the last log time, the accumulated CPU time and whether any deliverable appeared, so recovery can keep uncommitted work instead of discarding it.

## Watch for state jumps the rules did not predict

- Check watched state for discontinuities as well as for the threshold you armed on, such as a reset time moving forward, a remaining balance jumping by an amount below an alert threshold, or a cycle anchor changing weekday or hour.

- Treat a predicted event that can no longer happen because the underlying date or anchor moved as an anomaly worth reporting, even when no threshold was crossed.

- Record the old and new anchor, the size of the jump and the time you first observed it, and update any downstream window that was computed from the old anchor.

- Recompute spend down, expiry and reminder windows from the new anchor in the same pass, because a watcher that notices the jump but leaves the old window in place still misses the action it exists to trigger.

## Audit the watcher after a miss

- Ask who detected the problem first whenever a watcher, gate or monitor is involved, and treat detection by the user as a defect in the watcher itself rather than as a normal report.

- Name the exact condition that let the anomaly pass, such as an arming threshold that was never met or a jump size that fell just under an alert threshold, and add a check for that shape before closing the incident.

- Test the new check against the recorded miss by replaying the old values through it, and say plainly when you could only reason about the replay rather than run it.

- Check sibling watchers for the same shape, because a gate that only watches thresholds and a job monitor that only watches liveness often share the same blind spot.

## Report an anomaly

- Report the anomaly with what the watcher saw, what it missed, what changed in the underlying state and what you changed in the watcher, in that order.

- Stay silent on routine passes and speak only on a detected anomaly or a confirmed stall, so the watcher does not train the user to ignore it.

## Finding tools and references

- Check the agent's available tools, installed skills, and official documentation for the task.
- If the task requires an integration and none is available, look for a maintained API or MCP server and follow the host environment's setup instructions. If setup is unavailable, use the inputs and tools you have for the steps they support and report any checks you could not perform.

## Alternatives for better results

- Add one cheap progress or discontinuity check to an existing watcher before building a new monitor, because most misses in this record came from a narrow condition in a watcher that was otherwise running on schedule.

- Keep the raw state snapshots that fed a missed detection until the audit is done, because without them the replay test becomes a reconstruction from memory.
