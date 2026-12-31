# Body and profile methods

Run each method as `garminconnect-for-agents call METHOD [ARG ...]`.

No metric has weight or body composition. `status` gives the unit system, the time zone and the date of today in one command. Use it for the profile data.

Weight is in grams, also if the user has a different unit system. Body fat and muscle mass are `null` if the user does not have a scale that measures them.

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_latest_weight` | `[cdate]` | The newest measurement on or before this date: `weight`, `date`, `bmi`, `bodyFat`, `muscleMass`. Use this first. | small |
| `get_body_composition` | `startdate, [enddate]` | Each measured day in `dateWeightList`, with `calendarDate` and the same fields. `totalAverage` has the averages. Use it for a trend. | medium |
| `get_weigh_ins` | `startdate, enddate` | Each measured day in `dailyWeightSummaries`: `minWeight`, `maxWeight`, `latestWeight`, `allWeightMetrics`. Use it if there is more than one measurement in a day. | medium |
| `get_daily_last_weight` | `start, end` | One value for each measured day: `date`, `weight`, `weightDelta`. Use it for a weight trend. | medium |
| `get_weekly_weight` | `[end]` | The 52 weeks that end on `end`, in `weeklyWeightSummaries`: `minWeight`, `maxWeight`, `averageWeight`. | large |
| `get_first_weight` | none | The oldest measurement in the account. | small |
| `get_daily_weigh_ins` | `cdate` | The measurements of one day in `dateWeightList`. | small |
| `get_weight_snapshot` | `start, end` | The same fields as `get_body_composition`. Use `get_body_composition`. | medium |
| `get_stats_and_body` | `cdate` | The daily summary of `get_stats` together with body composition. | medium |
| `get_current_biometrics` | none | Latest thresholds and FTP: `lactateThresholdHeartRate`, `functionalThresholdPower`. The weight can be `null`. | small |
| `get_biometric_stats` | `start, end, [aggregation], [user_first_day]` | `weight`, `bodyFat`, `bmi`, `ftp`, each with `min`, `max` and `avg`. Use `monthly` as `aggregation` for a long period. | medium |
| `get_unit_system` | none | The unit system of the user, for example `metric`. | small |
| `get_user_timezone` | none | The time zone of the user. | small |
| `today` | none | The date of today in the time zone of the user. | small |
| `get_sync_timestamp` | none | The time of the last sync of the watch. Use it if new data is missing. | small |
