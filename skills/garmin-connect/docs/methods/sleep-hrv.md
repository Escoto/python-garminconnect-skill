# Sleep and HRV methods

Run each method as `garminconnect-for-agents call METHOD [ARG ...]`.

Use a metric first, because it uses fewer tokens:

- `metrics recovery` gives sleep hours, sleep score and HRV for each day.
- `metrics baseline` gives their mean values.

A night belongs to the date when the user woke up. HRV is in milliseconds.

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_sleep_daily` | `start, end` | Each night in `values`: `totalSleepTimeInSeconds`, `deepTime`, `lightTime`, `remTime`, `awakeTime`, `sleepNeed`. Use this first for sleep stages. | medium |
| `get_sleep_scores_daily` | `start, end` | The sleep score of each night in `value`. Nights without a score are not in the list. | small |
| `get_sleep_stats_overall` | `start, end` | Averages in `overallStats`: `averageSleepSeconds`, `averageSleepScore`, `averageSleepNeed`, `averageRestingHeartRate`. It does not accept a period of one year. | small |
| `get_sleep_data` | `cdate` | All details of one night. It can use 200 KB. Print only `dailySleepDTO`: `sleepTimeSeconds`, `deepSleepSeconds`, `awakeCount`, `avgSleepStress`, `sleepScores`, `sleepScoreFeedback`. | large |
| `get_hrv_data_range` | `start, end` | Each night in `hrvSummaries`: `lastNightAvg`, `weeklyAvg`, `status`, `baseline` (`balancedLow`, `balancedUpper`). Use it for the HRV baseline of Garmin. | medium |
| `get_hrv_data` | `cdate` | One night: `hrvSummary` has the same fields. `hrvReadings` has the values during the night. The result can be `null` if there is no measurement. | large |
| `get_naps` | `[cdate], [include_overlaps]` | The naps of one day. | small |
| `get_sleep_scores_weekly` | `[end], [weeks]` | Average sleep score of each week in `value`. The default is 52 weeks, which is also the maximum. | medium |
| `get_sleep_stats_weekly` | `[end], [weeks]` | Each week in `individualStats`, and averages in `overallStats`. Give a small number of weeks. The default is 52. | large |
| `get_daily_sleep` | `[cdate], [non_sleep_buffer_minutes]` | The same data as `get_sleep_data`. Use `get_sleep_data`. | large |
