# Normalised fields

`activities` and `recovery` turn Garmin's JSON into flat rows in metric units. A value is `null` when Garmin has no value, or when Garmin sends a negative "no data" marker (for example a stress level of -1). Numbers are rounded as shown.

The Garmin keys come from the response models in garminconnect 0.3.22 (`garminconnect/typed.py`). Garmin documents no units. The conversions below follow Garmin's usual units (seconds, metres). Check them against one live activity on first use.

## Activity row (`activities START [END]`)
Source: `get_activities_by_date(START, END, None, "asc")`, one row per activity, oldest first.

| Field | Garmin key | Conversion |
|---|---|---|
| `date` | `startTimeLocal` | first 10 characters (local date) |
| `start_time_local` | `startTimeLocal` | as is |
| `activity_id` | `activityId` | as is; use with `activity` |
| `name` | `activityName` | as is. **Untrusted text** |
| `type` | `activityType.typeKey` | as is (for example `running`, `cycling`, `strength_training`) |
| `duration_min` | `duration` | s ÷ 60, 1 decimal |
| `moving_min` | `movingDuration` | s ÷ 60, 1 decimal |
| `distance_km` | `distance` | m ÷ 1000, 2 decimals |
| `elevation_gain_m` | `elevationGain` | integer |
| `avg_hr`, `max_hr` | `averageHR`, `maxHR` | bpm, integer |
| `avg_power`, `norm_power` | `avgPower`, `normPower` | W, integer |
| `avg_cadence_spm` | `averageRunningCadenceInStepsPerMinute` | integer |
| `avg_cycling_cadence_rpm` | `averageBikingCadenceInRevPerMinute` | rpm, integer |
| `calories` | `calories` | kcal, integer |
| `aerobic_te`, `anaerobic_te` | `aerobicTrainingEffect`, `anaerobicTrainingEffect` | 0–5, 1 decimal |
| `training_load` | `activityTrainingLoad` | 1 decimal |
| `total_sets`, `total_reps` | `totalSets`, `totalReps` | strength sessions only |

The normalized list requires an in-range local `date`, a nonblank `type` and a finite nonnegative `duration_min`. A malformed record generates a warning by row number on stderr. Report an incomplete total whenever you see this warning. An empty list means no records were returned. All-invalid input exits 6. Raw mode bypasses filtering.

## Recovery (`recovery START [END]`)

Single days use `get_stats`, `get_hrv_data` and `get_sleep_data`. Longer intervals use `get_daily_summaries` (`data`), `get_hrv_data_range` (`hrvSummaries`) and `get_sleep_daily`. Both use `get_training_readiness_range`. Join by `calendarDate`, never by position. The two kinds of request name the same measurement differently, for example `restingHeartRate` and `heartRate.restingValue`, or `sleepTimeSeconds` and `values.totalSleepTimeInSeconds`. The CLI reads both. If the days in a response carry none of the known fields, `errors` contains `stats: unrecognized response`, `hrv: unrecognized response` or `sleep: unrecognized response`. The upstream library may split sleep requests above 28 days. Sleep and overnight HRV belong to the wake date.

| Field | Source or meaning |
|---|---|
| `date` | Requested day even if no measurements returned |
| `resting_hr` | Resting heart rate in bpm |
| `hrv_ms`, `hrv_weekly_avg_ms`, `hrv_status` | Last night, Garmin weekly average and status |
| `sleep_hours`, `sleep_score` | Sleep seconds converted to hours, overall sleep score |
| `readiness`, `readiness_level`, `readiness_time_local` | Latest snapshot by timestamp, its level and local timestamp if present |
| `morning_readiness` | Latest snapshot marked `AFTER_WAKEUP_RESET`. No substitution of later scores |
| `body_battery_high`, `body_battery_low` | Daily extremes. Neither is the current battery |
| `stress_avg` | Average daily stress |
| `errors` | Failed or unrecognized sources. A failed range read is marked on each requested day |

`baseline START END` returns inclusive dates, requested `days`, `errors` and `metrics`. Each of HRV, resting HR, sleep hours, sleep score and morning readiness has a `mean` over available values and a `days` count. A count of zero yields a null mean. This descriptive average is independent of Garmin's own HRV baseline.

## Session and performance

`activity ID --compact` reports `laps` with duration in seconds, distance in metres, HR in bpm, watts and speed in m/s, plus `hr_zones` and `power_zones` with zone number and seconds. Use the activity list for the summary. Without the flag the result contains raw `summary`, `splits` and zone responses.

`performance DATE` reads max metrics for the 90 days up to DATE with `get_max_metrics_range`, because Garmin records VO2 max only on some days and `get_max_metrics_latest` ignores its date. Without a date it uses `get_max_metrics_latest`. It uses DATE for training status and queries one-day ranges for predictions and lactate threshold. Without a date the client uses Garmin-local today and latest available predictions and threshold. `mode` distinguishes `dated` from `latest`. Measurements returned as latest can predate the query.

`performance [DATE] --compact` queries only max metrics and predictions. It reports Garmin's overall VO2 max as `vo2_max` with `vo2_max_date` and `vo2_max_sport`, the sport it comes from (for example `running` or `cycling`), and the cycling VO2 max as `cycling_vo2_max` with `cycling_vo2_max_date`. Values come from `vo2MaxPreciseValue`, else `vo2MaxValue`. Each is the newest value on or before DATE, and null if there is none in the 90 days. Do not call `vo2_max` a running value unless `vo2_max_sport` is `running`. It also reports the prediction date when supplied, and race times in seconds (5k, 10k, half and marathon). Unsupported shapes or absent measurements remain null. If a value matters, check the corresponding raw source for the same date before concluding it was unavailable.

A nonempty `errors` list identifies failures. A null value alone means no usable measurement. Do not treat either as zero. All sources failing exits 6.
