# Calendar, event and training plan methods

Run each method as `garminconnect-for-agents call METHOD [ARG ...]`.

For planned workouts, use the file for workouts.

## Calendar and events

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_upcoming_events` | `[days_forward], [limit]` | Future races and goals. The default is 90 days. | small |
| `get_calendar_events` | `start, end` | Races and goals of a period: `eventName`, `date`, `eventType`, `location`, `completionTarget`, `eventCustomization.isPrimaryEvent`. | small |
| `get_primary_event` | none | The most important race of the user, or `null`. | small |
| `get_calendar_event` | `event_id` | One event. Garmin finds no data for the IDs from `get_calendar_events`. Use `get_calendar_events`. | small |
| `get_calendar_week` | `[cdate], [first_day_of_week]` | All items of a week in `calendarItems`: `itemType`, `title`, `date`, `duration`, `distance`. The first day is `0` for Sunday, `1` for Monday or `6` for Saturday. | medium |
| `get_calendar_year` | `year` | Totals for each activity type in `yearSummaries`: `numberOfActivities`, `totalDistance`, `totalDuration`. | large |

In `calendarItems`, distance is in centimetres and duration is in milliseconds.

## Training plans

1. Run `get_training_plans`. Use `trainingPlanId` as `plan_id`.
2. Read `trainingPlanCategory`. A name with `ADAPTIVE` shows an adaptive plan.

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_training_plans` | `[limit], [start], [status]` | The plans of the user in `trainingPlanList`: `name`, `trainingStatus.statusKey`, `startDate`, `endDate`, `durationInWeeks`. | medium |
| `get_active_training_plans` | `[cdate]` | The active plans on a date, with the same fields. | small |
| `get_adaptive_training_plan_by_id` | `plan_id` | One plan of each type, with its phases in `adaptivePlanPhases`. | medium |
| `get_training_plan_by_id` | `plan_id` | One plan that is not adaptive, with all its workouts. Garmin refuses adaptive plans. | large |
| `get_training_plan_tasks` | `plan_id, [locale]` | The workouts of a plan that is not adaptive: `calendarDate`, `weekId`, `taskWorkout`. Empty for an adaptive plan. | large |
| `search_training_plans` | `[start], [limit], [locale]` | The public plans from Garmin in `trainingPlanList`. `start` is 1 or more. There are no filters. | large |
