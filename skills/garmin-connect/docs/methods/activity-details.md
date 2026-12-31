# More activity methods

Run each method as `garminconnect-for-agents call METHOD [ARG ...]`. An activity ID comes from `metrics activities`.

An empty list means that the activity does not have this type of data.

## One activity

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_activity_swim_details` | `activity_id, [maxchart], [maxpoly]` | Time series of a pool swim. `metricDescriptors` gives the name of each column in `activityDetailMetrics`, for example `sumStrokes`. | large |
| `get_activity_rounds` | `activity_id` | Rounds of HIIT or boxing in `rounds`, with their exercise sets. | small |
| `get_activity_jump_details` | `activity_id` | Jump data, for example from a jump rope. | small |
| `get_activity_workouts` | `activity_id` | The planned workouts of the activity. | small |
| `get_activity_step_details` | `activity_id` | Data for each step of a planned workout, in `activityDetailMetrics`. | small |
| `get_activity_segments` | `activity_id` | Segments: `bestElapsedTime`, `bestUserRank`. It contains names of other persons. Do not show them. | large |
| `get_activity_time_in_gear` | `activity_id` | Time in each bike gear. Only for electronic shifting. | small |
| `get_activity_stamina_time_in_zones` | `activity_id, [metric]` | Time in each stamina zone. `metric` is `speed` or `power`. | small |
| `get_activity_subsecond_details` | `activity_id, [maxchart]` | Samples of less than one second. Only some activities have them. | small |
| `get_activity_connect_iq_fields` | `activity_id` | Names of the Connect IQ data fields. | small |
| `get_activity_images` | `activity_id` | Photos: `imageId`, `url`, `photoDate`. A `url` is valid for 24 hours. | small |
| `get_adjacent_activities` | `activity_id` | The IDs of the `previous` and the `next` activity. | small |

## Map

These results show where the user was. Use them only if the user asks for the route.

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_activity_polyline` | `activity_id` | The encoded track in `gPolyline`. | medium |
| `get_activity_map_details` | `activity_id, [maxpoly], [max_heat_map]` | The track and the heat map. | medium |
| `get_activity_polyline_full_resolution` | `activity_id` | Each point of the track in `polyline`. It can use 170 KB. | large |

## Lists and totals

| Method | Arguments | Result | Size |
|---|---|---|---|
| `search_activities` | `[start], [limit]` | The newest activities. Filters are not available. Use `metrics activities` or `get_activities` instead. | large |
| `get_favorite_activities` | `[limit]` | Favorite activities in `activityList`. | small |
| `get_user_statistics` | none | Totals for each type in `userMetrics`: `activityType`, `totalActivities`, `totalCalories`. | small |
| `get_weekly_activity_stats` | `start, end, [group_by_activity_type]` | Weekly VO2 max values in `allMetrics.metricsMap`. | small |
| `get_available_metrics` | `start, end, [activity_types]` | The metrics that have data for each type. Use it before `get_progress_summary_between_dates`. `activity_types` is a list, for example `'["running"]'`. | small |

## Names of types

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_activity_types` | none | All activity types: `typeId`, `typeKey`, `parentTypeId`. | large |
| `get_activity_event_types` | none | Event types, for example race or training. | small |
| `get_activity_type_for_fit_sport` | `sport, [sub_sport]` | The activity type for the sport numbers of a FIT file. | small |
