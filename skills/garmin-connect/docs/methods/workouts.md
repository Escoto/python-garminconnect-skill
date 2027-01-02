# Workout methods

Run each method as `garminconnect-for-agents call METHOD [ARG ...]`.

A workout is a plan for one training session. For completed activities, use the metrics.

## Planned workouts

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_scheduled_workouts_by_period` | `start, end` | Planned workouts: `calendarDate`, `workoutScheduleId`, `workout`, `associatedActivityId` (the completed activity). Use this first. | medium |
| `get_scheduled_adaptive_plan_workouts` | `start, end` | Planned Garmin Coach workouts: `workoutUuid`, `fbtAdaptivePlanId`. `get_scheduled_workouts_by_period` does not give them. An empty list means that there are none. | not known |
| `get_adaptive_workout` | `workout_uuid` | One Garmin Coach workout with its steps. The ID is `workoutUuid`. | not known |
| `get_next_scheduled_workout` | none | The next workout of this month or the next month. It can miss the workouts of an adaptive plan. | small |
| `get_workout_schedule_summary` | `[start], [end]` | `scheduleWorkoutCount`, and the first and last date. Give the two dates or none. | small |
| `get_scheduled_workout_by_id` | `scheduled_workout_id` | One planned workout with its steps. The ID is `workoutScheduleId`. | medium |
| `get_workout_schedule_export` | `[start], [end]` | Planned workouts with all steps in `workoutScheduleDTOList`. Each workout uses approximately 6 KB. If you give no `end`, the result has approximately five weeks. | large |
| `get_scheduled_workouts` | `year, month` | All calendar items of a month in `calendarItems`, not only workouts. `month` is 1 to 12. Use `get_scheduled_workouts_by_period` instead. | large |

## Workout library

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_workouts` | `[start], [limit]` | Saved workouts: `workoutId`, `workoutName`, `sportType.sportTypeKey`, `estimatedDurationInSecs`. Each workout uses 1 KB. The default limit is 100. Give a smaller one. | large |
| `get_workout_by_id` | `workout_id` | One workout with its steps in `workoutSegments`. | medium |
| `get_workout_count` | `[include_atp]` | The number of workouts: `totalCount`, `runningCount`, `cyclingCount`, `otherCount`. `true` includes the workouts of adaptive plans. | small |
| `get_workout_sport_type_counts` | none | The number of saved workouts for each sport. | small |
| `get_workout_sport_types` | none | The sports of the saved workouts. | small |

## Lists from Garmin

These lists are the same for all users. They explain IDs and names.

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_workout_sports` | none | All sports that a workout can have. | small |
| `get_workout_types` | none | The names of steps, targets, conditions and equipment. | medium |
| `get_strength_benchmarks` | none | The benchmark exercises for strength: `benchmarkKey`. | small |
