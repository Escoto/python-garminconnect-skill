# Performance history methods

Run each method as `garminconnect-for-agents call METHOD [ARG ...]`.

An empty result means that Garmin has no data for the account or the watch. Do not try other dates more than one time.

## Power and strength

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_power_curve` | `start, end, [sport]` | Best cycling power in `entries`: `duration` in seconds, `power` in watts, `activityId`, `activityDate`. Use the default sport. | small |
| `get_activity_power_curve` | `activity_id` | Best power of one activity: `maxAvgPower_60` is the value for 60 seconds. Empty without power data. | small |
| `get_power_to_weight_range` | `start, end, [aggregation], [sport]` | `series` (sport), `from`, `value` in watts per kilogram. Maximum 367 days. | small |
| `get_power_zones_for_sport` | `sport` | Power zones of one sport, for example `RUNNING` or `CYCLING`: `zone1Floor` to `zone7Floor`. | small |
| `get_exercise_stats` | `start, end, [aggregation], [activity_type]` | Strength totals in `exerciseSummaries`: `category`, `subCategory`, `totalSets`, `totalReps`, `maxWeight` in kilograms. `aggregation` is `daily` or `monthly`. | medium |
| `get_one_rep_max` | `[cdate], [exercise_type]` | Estimated one-rep maximum for each exercise. | small |
| `get_one_rep_max_history` | `exercise_type, start, end, [aggregation]` | The same for a period. Exit code 6 if there is no data. Not tested with real data. | not known |

## Fitness age

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_fitnessage_data` | `cdate` | One day: `fitnessAge`, `chronologicalAge`, `achievableFitnessAge`, `components`. | small |
| `get_fitness_age_daily` | `start, end` | Each day in `values`: `fitnessAge`, `rhr`, `bmi`. Maximum 29 days. | small |
| `get_fitness_age_weekly` | `[end], [weeks]` | The same for each week. Maximum 52 weeks. | medium |

## Heart rate zones, heat and altitude

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_heart_rate_zones_v2` | `[generate_defaults]` | Each sport: `zone1Floor` to `zone5Floor`, `restingHeartRateUsed`, `lactateThresholdHeartRateUsed`. | small |
| `get_heat_altitude_acclimation` | `[cdate]` | `heatAcclimationPercentage`, `altitudeAcclimation` and `currentAltitude` in metres. | small |
| `get_heat_altitude_acclimation_range` | `start, end, [aggregation]` | The same fields. `aggregation` is `daily` or `weekly`. | medium |
| `get_spo2_acclimation_data` | `[cdate]` | One day: `averageSpO2`, `lowestSpO2`, `avgSleepSpO2`, with acclimation. | medium |
| `get_acclimation_stats` | `start, end` | `overallSpo2Average` and `spo2DailyAverageArray`. | large |

## Swimming, cycling and running

Only some watches and sports have these values.

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_critical_swim_speed` | `[cdate]` | Latest critical swim speed. | small |
| `get_critical_swim_speed_range` | `start, end, [aggregation]` | The history in `criticalSwimSpeedDTOList`. | small |
| `get_cycling_ability` | `[cdate]` | Latest cycling ability. | small |
| `get_cycling_ability_range` | `start, end, [aggregation]` | `cyclingAbilitiesMap`, with the date as key. Maximum 31 days. | small |
| `get_running_economy` | `[cdate]` | Latest running economy. | small |
| `get_running_economy_range` | `start, end, [aggregation]` | The history. `aggregation` is `daily` or `weekly`. Maximum 366 days. | small |
| `get_stamina_curve_change` | `start, end` | The first and the last stamina curve of a period. | small |
