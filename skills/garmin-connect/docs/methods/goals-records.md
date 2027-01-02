# Goal and record methods

Run each method as `garminconnect-for-agents call METHOD [ARG ...]`.

An empty result means that there is no goal or no record.

## Goals

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_effective_goals` | `[cdate]` | The daily goals of a day: `goalType`, `goalValue`. It has floors, hydration and intensity minutes. For steps, use `get_steps_goal`. | small |
| `get_effective_goal` | `goal_type, [cdate]` | One of these goals: `FLOORS_CLIMBED`, `HYDRATION`, `INTENSITY_MINUTES` or `STEPS`. | small |
| `get_steps_goal` | `[cdate]` | The step goal of a day: `effective`, `deviceGoal`, `userGoal`. | small |
| `get_pushes_goal` | `[cdate]` | The same for wheelchair pushes. | small |
| `get_weight_goal` | `start, end` | The weight goals in a period: `userGoals`, `userGoalRanges`. | small |
| `get_user_goals` | none | All goals that the user made, also old ones: `userGoalType`, `goalValue`, `startDate`, `endDate`, `trackingPeriodType`. | medium |
| `get_user_goal` | `goal_type, [tracking_period]` | The current goal of one type, for example `STEPS`. For `INTENSITY_MINUTES`, give `SEVEN_DAYS`. The default is `DAILY`. | small |
| `get_goals` | `[status], [start], [limit]` | Goals for activities. `status` is `active`, `future` or `past`. `start` is 1 or more. | small |

## Personal records

`typeId` shows the record. For running, 1 is 1 km, 2 is 1 mile, 3 is 5 km, 4 is 10 km, 5 is a half marathon, 6 is a marathon and 7 is the longest run. `value` is in seconds for 1 to 6, and in metres for 7. For other records, use `get_personal_record_types`.

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_personal_record` | `[include_history], [months]` | Current records: `typeId`, `value`, `activityType`, `activityId`, `activityName`, `activityStartDateTimeLocalFormatted`. `true` adds the old records, and the result is approximately 40 KB. `months` has no effect. | large |
| `get_personal_records_for_activity` | `activity_id` | The records that one activity set. The fields are the same. | medium |
| `get_personal_record_types` | none | The meaning of each `typeId`: `id`, `key`, `sport`. | medium |
| `get_personal_record_candidates` | none | Records that Garmin found and that the user did not accept yet. | small |
| `get_personal_record_candidates_for_activity` | `activity_id` | The same for one activity. | small |
