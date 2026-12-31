# Multi-day activity methods

Run each method as `garminconnect-for-agents call METHOD [ARG ...]`.

A multi-day activity is a group of activities, for example a trip of one week. The other groups do not contain these methods.

1. Run `get_multi_day_activities`. If the list is empty, the user has none. Stop.
2. Use its `multiDayActivityUUID.uuid` as `multi_day_activity_id`.

An incorrect ID can give the message "Garmin has a server error. Try again later." Do not try again. Check the ID.

The methods that need an ID were not tested with real data. Their fields come from the library.

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_multi_day_activities` | `[start], [limit]` | Newest first: `multiDayActivityUUID.uuid`, `name`, `startDate`, `endDate`, `activityIds`. | small |
| `get_multi_day_activity_for_activity` | `activity_id` | The multi-day activity that contains this activity. | small |
| `get_multi_day_activity_lifetime_stats` | `[metrics]` | Totals of all multi-day activities: `count`, `days`, `stats.all`. | small |
| `get_multi_day_activity` | `multi_day_activity_id` | One multi-day activity. | not known |
| `get_multi_day_activity_totals` | `multi_day_activity_id, [metrics]` | Totals in `stats.all`: `count`, `min`, `max`, `avg`, `sum`. | not known |
| `get_multi_day_activity_daily_stats` | `multi_day_activity_id, [metrics]` | Each day: `date`, `countOfActivities`, `stats` for each activity type. | not known |
| `get_multi_day_activity_activities` | `multi_day_activity_id` | Its activities, with the fields of `get_activities`. | not known |
| `get_multi_day_activity_notes` | `multi_day_activity_id, [start], [end]` | `date` and `note` for each day. Give the two dates or none. | not known |
| `get_multi_day_activity_elevation` | `multi_day_activity_id` | The elevation profile. | not known |
| `get_multi_day_activity_map` | `multi_day_activity_id` | The encoded tracks. They show where the user was. | not known |

`metrics` is a list, for example `'["distance", "duration"]'`. Other values are `avgSpeed`, `avgPower`, `avgHr`, `maxHr` and `calories`. Distance and elevation are in centimetres. Duration is in milliseconds.
