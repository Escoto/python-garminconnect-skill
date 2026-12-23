# Metrics

Run each metric as `garminconnect-for-agents metrics NAME ...`.

## Rules for all metrics

- `null` means that there is no measurement. It does not mean zero or a rest day.
- `errors` lists the sources that failed. This is different from missing data. The other values are correct.
- Each row uses context. Use the shortest range that answers the question.

## `activities START [END]`

Use it for a list of activities or for totals. It gives one row for each activity, oldest first.

| Field | Meaning |
|---|---|
| `date`, `start_time_local` | Local date and start time |
| `activity_id` | Use it with `metrics activity` |
| `name`, `type` | Name from the user, and sport, for example `running` |
| `duration_min`, `moving_min` | Minutes |
| `distance_km`, `elevation_gain_m` | Kilometres, metres |
| `avg_hr`, `max_hr` | Beats per minute |
| `avg_power`, `norm_power` | Watts |
| `avg_cadence_spm`, `avg_cycling_cadence_rpm` | Running steps per minute, cycling revolutions per minute |
| `calories` | kcal |
| `aerobic_te`, `anaerobic_te` | Training effect, 0 to 5 |
| `training_load` | Training load from Garmin |
| `total_sets`, `total_reps` | Strength activities only |

If stderr has a warning, one or more activities are not in the list. Tell the user that the totals are not complete.

Calculate pace from `duration_min` and `distance_km`.

## `activity ID`

Use it for the laps and intensity of one activity. For the summary, use `activities`.

| Field | Meaning |
|---|---|
| `laps` | `lap`, `duration_s`, `distance_m`, `avg_hr`, `avg_power`, `avg_speed_m_s` |
| `hr_zones`, `power_zones` | `zone` and `seconds`. The list is empty if there is no data. |

## `recovery START [END]`

It gives one row for each day, also for a day without data. Sleep and HRV belong to the date when the user woke up.

| Field | Meaning |
|---|---|
| `resting_hr` | Beats per minute |
| `hrv_ms`, `hrv_weekly_avg_ms`, `hrv_status` | Last night, 7-day average, status from Garmin |
| `sleep_hours`, `sleep_score` | Hours, 0 to 100 |
| `morning_readiness` | Training readiness after the user woke up, 0 to 100 |
| `readiness`, `readiness_level`, `readiness_time_local` | Latest readiness of the day, its level and its time |
| `body_battery_high`, `body_battery_low` | Highest and lowest value of the day. They are not the current value. |
| `stress_avg` | Average stress, 0 to 100 |

Training during the day changes `readiness`. If `morning_readiness` is `null`, tell the user. Do not replace it with `readiness`.

The values of today are not final.

## `baseline START END`

Use it to compare a day with the usual values of the user, for example the last 28 days. `metrics` has `mean` and `days` for `hrv_ms`, `resting_hr`, `sleep_hours`, `sleep_score` and `morning_readiness`.

`days` is the number of measured days. Report it together with the mean. This mean is not the HRV baseline of Garmin.

## `performance [DAY]`

Use it for VO2 max and race predictions. Without DAY, it gives the latest values. With DAY, it looks for VO2 max in the 90 days that end on DAY.

| Field | Meaning |
|---|---|
| `mode` | `latest` or `dated` |
| `vo2_max`, `vo2_max_date`, `vo2_max_sport` | Newest overall value, its date and its sport |
| `cycling_vo2_max`, `cycling_vo2_max_date` | Newest cycling value and its date |
| `race_seconds` | Predicted times for `5k`, `10k`, `half` and `marathon`, in seconds |
| `prediction_date` | Date of the predictions |

`vo2_max` is a running value only if `vo2_max_sport` is `running`. Always name the sport and the date.
