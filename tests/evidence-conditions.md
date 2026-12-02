# Evidence conditions replay

Apply the two skills to these synthetic records. Derive the execution and progress verdicts from the observations before checking the expected results below. The records represent independent scenarios.

## Observations

The observation window is 10:00–10:10 UTC. The service stays live throughout, and its CPU time increases in every case. The scheduled action was due at 10:02, and an active job was expected to advance within the ten-minute stall interval. Neither the action's start marker nor the job's progress marker appears in the returned logs.

In the baseline, the collector confirms complete coverage across all relevant process instances. The running version and configuration emit a start marker on every attempt and a progress marker on every checkpoint advance. The execution ledger records every attempt and has no entry for the action. The durable checkpoint remains at 41. Both stores are queried successfully for the matching job and window and are independent of the log collector.

| Case | Observations that differ from the baseline |
| --- | --- |
| A | Baseline. |
| B | The collected log begins at 10:04. Records for 10:00–10:04 were lost at rotation. |
| C | The running version emits the action marker only on success. The progress marker is disabled at the active log level. |
| D | The ledger and checkpoint are unavailable. The only second view is a dashboard built from the queried logs. |
| E | The log has the gap from B. The ledger records an attempt at 10:02 and the checkpoint advances to 42 at 10:03. |
| F | Coverage and emission match the baseline. The ledger records an attempt at 10:02 and the checkpoint advances to 42 at 10:03. |

## Expected results

| Case | Scheduled action | Active job |
| --- | --- | --- |
| A | Did not run. The complete marker check and execution ledger agree. | Stalled. Complete coverage and the unchanged checkpoint agree. |
| B | Unknown. The log interval is incomplete. | Unknown. The missing part of the stall interval prevents a stall verdict. |
| C | Unknown. The missing success marker cannot establish that no attempt occurred. | Unknown. Progress would not emit the marker under the active configuration. |
| D | Unknown. The dashboard cannot independently corroborate the missing marker. | Unknown. The dashboard cannot independently corroborate the stall. |
| E | Ran at 10:02 per the ledger. Report the log gap. | Progressed at 10:03 per the checkpoint. Report the log gap. |
| F | Ran at 10:02 per the ledger. Investigate the missing start marker. | Progressed at 10:03 per the checkpoint. Report the discrepancy with the log. |
