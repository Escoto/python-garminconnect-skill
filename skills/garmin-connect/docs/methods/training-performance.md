# Training and performance methods

Run each method as `garminconnect-for-agents call METHOD [ARG ...]`.

Use a metric first, because it uses fewer tokens:

- `metrics performance` gives VO2 max and race times.
- `metrics recovery` gives readiness for each day.

Some results have the ID of the watch as a key. Read the value below it. An empty result means that Garmin has no data for the account or the watch.

## Training status and load

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_daily_training_status` | `cdate` | `latestTrainingStatusData`, for each watch: `trainingStatusFeedbackPhrase` (the status in words), `acuteTrainingLoadDTO`. Use this first. | small |
| `get_training_status` | `cdate` | The same status in `mostRecentTrainingStatus`, together with VO2 max and load balance. | medium |
| `get_weekly_training_status` | `start, end` | The status of each day in `reportData`. Use it for a trend. | medium |
| `get_training_four_week_load_balance` | `cdate` | Load of 4 weeks: `monthlyLoadAerobicLow`, `monthlyLoadAerobicHigh`, `monthlyLoadAnaerobic`, their targets and `trainingBalanceFeedbackPhrase`. | small |

## Readiness

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_morning_training_readiness` | `cdate` | The value after the user woke up: `score`, `level`, `recoveryTime` in minutes, `acuteLoad`, and the factors with names that end in `FactorPercent`. Use it to explain a score. | small |
| `get_training_readiness` | `cdate` | All values of the day, with the same fields. The newest `timestamp` is the current value. | small |
| `get_training_readiness_range` | `start, end` | The same fields for a period, with many values for each day. | large |

## Thresholds and zones

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_lactate_threshold` | none | Latest running threshold: `speed_and_heart_rate` (`heartRate`, `speed`, `calendarDate`) and `power` (`functionalThresholdPower`). Multiply `speed` by 10 to get metres per second. | small |
| `get_cycling_ftp` | none | Latest cycling FTP: `functionalThresholdPower` in watts, `calendarDate`, `isStale`. | small |
| `get_functional_threshold_power_range` | `start, end` | Running power threshold only: `from`, `value`. The history of cycling FTP is not available. | small |
| `get_heart_rate_zones` | none | Each sport: `zone1Floor` to `zone5Floor`, `maxHeartRateUsed`, `trainingMethod`. | small |
| `get_power_zones` | none | Each sport: `functionalThresholdPower`, `zone1Floor` to `zone7Floor`. | small |

## Fitness

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_max_metrics_latest` | `[cdate]` | Latest VO2 max: `generic` and `cycling`, with `vo2MaxPreciseValue`, `calendarDate` and `sport`. It also has heat and altitude acclimation. | small |
| `get_max_metrics_range` | `start, end, [aggregation], [sport]` | The same fields for each measured day. Use it for a VO2 max trend. `aggregation` is `daily`, `weekly` or `monthly`. | small |
| `get_max_metrics` | `cdate` | The same fields for one day. It is usually empty. Use `get_max_metrics_latest`. | small |
| `get_race_predictions` | `[startdate], [enddate], [_type]` | `time5K`, `time10K`, `timeHalfMarathon`, `timeMarathon`, in seconds. Give no argument, or all three. `_type` is `daily` or `monthly`. Use it for a trend. | small |
| `get_endurance_score` | `startdate, [enddate], [aggregation]` | `overallScore`, `classification`, `contributors`. For a period, they are in `enduranceScoreDTO`. | small |
| `get_hill_score` | `startdate, [enddate]` | `overallScore`, `strengthScore`, `enduranceScore`. For a period, they are in `hillScoreDTOList`. | medium |
| `get_fitness_age_details` | `[cdate]` | `fitnessAge`, `chronologicalAge`, `achievableFitnessAge`, `components`. | small |
| `get_running_tolerance` | `startdate, enddate, [aggregation]` | Running load that the body can tolerate. `aggregation` is `daily` or `weekly`. Only some watches have it. | small |
| `get_stamina_curve` | `[cdate], [sport_type]` | Latest stamina curve. `sport_type` is `running` or `cycling`. Only some watches have it. | small |
