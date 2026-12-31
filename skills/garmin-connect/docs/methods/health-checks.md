# Health status, snapshots, ECG, jet lag and lifestyle

Run each method as `garminconnect-for-agents call METHOD [ARG ...]`.

An empty result means that there is no data. Do not make a medical diagnosis from these values.

## Health status and snapshots

Health status compares the values of a night with the usual values of the user. A health snapshot is a short measurement that the user starts on the watch.

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_health_status` | `[cdate]` | Each value in `metrics`: `type` (`HR`, `HRV`, `SPO2`, `RESPIRATION`, `SKIN_TEMP_C`), `value`, `baselineLowerLimit`, `baselineUpperLimit`, `status`. | small |
| `get_health_status_range` | `start, end` | The same for each day. | medium |
| `get_health_snapshots_range` | `start, end` | Snapshots: `calendarDate`, `activityUuid.uuid`, `summaryTypeDataList` (`summaryType`, `minValue`, `maxValue`, `avgValue`). Use this first. It accepts a period of one year. | medium |
| `get_health_snapshots` | `[cdate]` | The same for one day. | small |
| `get_health_snapshot` | `cdate, snapshot_uuid` | The same for one snapshot. An incorrect ID gives an empty result. | small |
| `get_health_snapshot_epochs` | `snapshot_uuid` | The values during the snapshot in `epochArray`: time, heart rate, stress, SpO2, respiration. | medium |

## ECG

Garmin refused these methods in the test, probably because the account has no ECG data. If Garmin refuses them, tell the user that ECG data is not available. Do not try again.

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_ecg_list` | `[start], [end], [page_size], [page]` | ECG recordings. | not known |
| `get_ecg_daily` | `start, end` | ECG recordings for each day. | not known |
| `get_ecg` | `ecg_id` | One recording with its waveform. | not known |

## Jet lag

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_jetlag_status` | `[cdate]` | The jet lag advice of the day. It is empty without a trip. | small |
| `get_jetlag_trips` | none | The trips of the user. | small |

## Lifestyle and stress from the user

The user writes this data in the Garmin app.

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_lifestyle_logging_data` | `cdate` | Behaviors of one day in `dailyLogsReport`: `name`, `category`, `details`. Use this first. | medium |
| `get_lifestyle_logging_stats` | `start, end` | Each day in `completionStats`: `totalTracking`, `completedTracking`. `end` is 31 days after `start` at most. | small |
| `get_lifestyle_behaviors` | `cdate` | All possible behaviors: `behaviourId`, `name`, `category`, `tracked`. | large |
| `get_lifestyle_auto_logging` | none | `value` is `true` if the watch logs behaviors automatically. | small |
| `get_manual_stress_levels` | `start, end` | Stress that the user wrote: `calendarDate`, `manualStressLevel`. | small |
