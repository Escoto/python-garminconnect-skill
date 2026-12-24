# Activity methods

Run each method as `garminconnect-for-agents call METHOD [ARG ...]`. An activity ID comes from `metrics activities`.

Use a metric first, because it uses fewer tokens:

- `metrics activities` replaces the methods that list activities.
- `metrics activity` replaces the methods for laps and zones.

In these methods, distance is in metres, duration in seconds and speed in metres per second, unless the table gives a different unit.

## Lists and totals

| Method | Arguments | Result | Size |
|---|---|---|---|
| `count_activities` | none | The number of activities in the account. | small |
| `get_activities` | `[start], [limit], [activitytype], [activitysubtype]` | Newest activities: `activityId`, `activityName`, `startTimeLocal`, `activityType.typeKey`. `start` is the number of activities to skip. Each activity uses 5 KB. Use it to find the latest activities without a date. | large |
| `get_activities_by_date` | `startdate, [enddate], [activitytype], [sortorder]` | The same fields for a period. Always give `enddate`. Without it, the period continues to today. `asc` gives the oldest first. | large |
| `get_activities_fordate` | `fordate` | One day: `ActivitiesForDay.payload`, together with heart rate and sleep times. Use `metrics activities` instead. | large |
| `get_last_activity` | none | The newest activity, with the same fields as `get_activities`. | medium |
| `get_training_load_activities` | `startdate, enddate` | Each activity: `activityId`, `activityTrainingLoad`, `trainingEffectLabel`, `startLocal`. | small |
| `get_progress_summary_between_dates` | `startdate, enddate, [metric], [groupbyactivities], [aggregation]` | Totals for a long period: `stats` with `count`, `min`, `max`, `avg` and `sum`. For the number of activities, add the `count` of each type. Do not use `countOfActivities`. `metric` is `distance`, `duration`, `movingDuration` or `elevationGain`. Distance and elevation gain are in centimetres. Duration is in milliseconds. `aggregation` is `lifetime` (default), `daily`, `weekly`, `monthly` or `yearly`. It needs `garminconnect` 0.3.23. | small |
| `get_fastest_splits` | `start, end, [activity_type], [number_of_bests]` | Best times for each distance: `distance`, `time`, `activityId`, `activityDate`. The default type is `running`. | small |

For `activitytype`, use `cycling`, `running`, `swimming`, `multi_sport`, `fitness_equipment`, `hiking`, `walking` or `other`.

## One activity

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_activity` | `activity_id` | Summary in `summaryDTO`: `duration`, `distance`, `averageHR`, `activityTrainingLoad`, `trainingEffectLabel`, `differenceBodyBattery`. | medium |
| `get_activity_exercise_sets` | `activity_id` | Strength sets in `exerciseSets`: `exercises` (`category`, `name`), `setType`, `repetitionCount`, `weight` in grams, `duration`. | large |
| `get_activity_weather` | `activity_id` | `temp` and `apparentTemp` in °F, `relativeHumidity`, `windSpeed`, `weatherTypeDTO.desc`. The values are `null` for an indoor activity. | small |
| `get_activity_laps` | `activity_id` | Laps in `lapDTOs`, with more fields than the metric: `maxHR`, `calories`, `movingDuration`. | medium |
| `get_activity_splits` | `activity_id` | The same result as `get_activity_laps`. Use `get_activity_laps`. | medium |
| `get_activity_typed_splits` | `activity_id` | Parts of a run in `splits`: `type`, `duration`, `distance`, `averageHR`, `averagePower`. Other sports can give an empty list. | medium |
| `get_activity_split_summaries` | `activity_id` | Totals for each type of split: `splitType`, `noOfSplits`, `duration`. Use it before `get_activity_typed_splits`. | medium |
| `get_activity_hr_in_timezones` | `activity_id` | Each heart rate zone: `zoneNumber`, `secsInZone`, `zoneLowBoundary`. Use it only if you need the zone limits. | small |
| `get_activity_power_in_timezones` | `activity_id` | The same fields for power zones. | small |
| `get_activity_details` | `activity_id, [maxchart], [maxpoly]` | Time series: `metricDescriptors` gives the name and unit of each column in `activityDetailMetrics`. It can use more than 1 MB. Give `100 0` as the optional arguments to get fewer points and no map. | large |
