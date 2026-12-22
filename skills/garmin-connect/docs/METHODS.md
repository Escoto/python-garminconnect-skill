# Allowlisted read methods

`get METHOD [ARG ...]` accepts **only** the methods below. The names and signatures were checked against garminconnect 0.3.22. `tools/garmin_query.py` (`READ_METHODS`) is the source of truth. `methods` prints it.

Dates are `YYYY-MM-DD` strings. `cdate` is one day. `start`/`end` is a range. Positional arguments go in the order shown. Intervals are inclusive and capped at 31 days. Supplying only a start date for activities queries that day. IDs are positive decimal strings. Counts and offsets are integers. The CLI accepts only the positional subset below. Use `true` or `false` for grouping. Use `performance DATE` for historical lactate threshold rather than the latest-only generic read.

## Activities
| Method | Arguments |
|---|---|
| `get_activities_by_date` | `startdate, [enddate], [activitytype], [sortorder]`: `activitytype` is one of cycling, running, swimming, multi_sport, fitness_equipment, hiking, walking, other. `sortorder` `asc` gives oldest first |
| `get_activities` | `[start=0], [limit=20]` (offset 0–1000000, limit 1–1000): newest first, paged |
| `get_activities_fordate` | `fordate` |
| `get_last_activity`, `count_activities` | none |
| `get_activity` | `activity_id`: summary |
| `get_activity_details` | `activity_id`: time series (large) |
| `get_activity_splits`, `get_activity_typed_splits`, `get_activity_split_summaries`, `get_activity_laps` | `activity_id` |
| `get_activity_hr_in_timezones`, `get_activity_power_in_timezones` | `activity_id`: time in zones |
| `get_activity_weather`, `get_activity_exercise_sets` | `activity_id`: exercise sets are for strength sessions |
| `get_training_load_activities` | `startdate, enddate` |
| `get_fastest_splits` | `start, end, [activity_type=running], [number_of_bests=10]` |
| `get_progress_summary_between_dates` | `startdate, enddate, [metric], [groupbyactivities]` |

## Daily summaries and heart rate
| Method | Arguments |
|---|---|
| `get_stats`, `get_user_summary` | `cdate`: steps, calories, resting/min/max HR, stress, body battery |
| `get_daily_summaries` | `start, end` |
| `get_heart_rates`, `get_rhr_day` | `cdate` |
| `get_daily_heart_rate_stats`, `get_rhr_daily` | `start, end` |
| `get_week_average_resting_hr` | `[cdate]` |
| `get_steps_data`, `get_intensity_minutes_data`, `get_respiration_data`, `get_spo2_data` | `cdate` |
| `get_daily_steps`, `get_calories_daily` | `start, end` |

## Sleep and HRV
| Method | Arguments |
|---|---|
| `get_sleep_data` | `cdate`: summary under `dailySleepDTO` |
| `get_sleep_daily`, `get_sleep_scores_daily`, `get_sleep_stats_overall` | `start, end` |
| `get_hrv_data` | `cdate`: can return `null` when the watch recorded no HRV |
| `get_hrv_data_range` | `start, end` |

## Body battery and stress
| Method | Arguments |
|---|---|
| `get_body_battery` | `startdate, [enddate]` |
| `get_body_battery_events` | `cdate` |
| `get_daily_body_battery_stats`, `get_daily_stress_stats` | `start, end` |
| `get_stress_data`, `get_all_day_stress` | `cdate` |
| `get_weekly_stress` | `end, [weeks=4]` (1–4 weeks) |

## Training readiness, status and load
| Method | Arguments |
|---|---|
| `get_training_readiness`, `get_morning_training_readiness` | `cdate`: several snapshots a day are possible. The newest `timestamp` is current |
| `get_training_readiness_range` | `start, end` |
| `get_training_status`, `get_daily_training_status`, `get_training_four_week_load_balance` | `cdate` |
| `get_weekly_training_status` | `start, end` |
| `get_endurance_score`, `get_hill_score` | `startdate, [enddate]` |
| `get_running_tolerance` | `startdate, enddate, [aggregation=weekly]` |
| `get_stamina_curve` | `[cdate], [sport_type=running]` |

## Performance and zones
| Method | Arguments |
|---|---|
| `get_max_metrics` | `cdate`: VO2 max. `generic` is the overall value, and its `sport` names the sport it comes from. `cycling` is the cycling value. Do not call `generic` a running value unless its `sport` is `RUNNING` |
| `get_max_metrics_latest` | `[cdate]` |
| `get_max_metrics_range` | `start, end, [aggregation=daily]` |
| `get_race_predictions` | none for today, or `startdate, enddate, _type` (daily or monthly) |
| `get_lactate_threshold` | none, which gives the latest value |
| `get_cycling_ftp`, `get_heart_rate_zones`, `get_power_zones` | none |
| `get_functional_threshold_power_range` | `start, end, [sport=RUNNING]`. Use `CYCLING` for cycling FTP history |
| `get_fitness_age_details` | `[cdate]` |

## Body composition
| Method | Arguments |
|---|---|
| `get_body_composition` | `startdate, [enddate]` |
| `get_weigh_ins` | `startdate, enddate` |
| `get_latest_weight` | `[cdate]` |

## Profile

| Method | Arguments |
|---|---|
| `get_unit_system`, `get_user_timezone` | none |

## Never
The CLI excludes methods that write or download data (for example `delete_activity`, `add_weigh_in`, `upload_activity`, `set_activity_name`, `schedule_workout`). Never call them. To allow a new read method, add it to `READ_METHODS` and this file in the same change, after checking in the library source that it only reads.
