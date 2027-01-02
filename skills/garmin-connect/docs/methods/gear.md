# Gear methods

Run each method as `garminconnect-for-agents call METHOD [ARG ...]`.

Gear is the shoes, bikes and other equipment that the user added to Garmin Connect. For watches and sensors, use [Devices](devices.md).

Run `get_gear_list` first. It gives the `uuid` for the other methods. Distances are in metres and durations are in seconds.

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_gear_list` | `[start], [limit], [gear_statuses], [gear_type], [sort_order]` | `uuid`, `gearType`, `name`, `brand`, `distanceUsedMeters`, `maxUsageDistanceMeters`, `numActivitiesLinked`. `name` is missing if the user did not give one. It has only active gear. For retired gear, give `0 20 '["RETIRED"]'`. | medium |
| `get_gear_details` | `gear_uuid` | The same for one item, with `countsByActivityType`. | small |
| `get_gear_stats` | `gearUUID` | `totalDistance` and `totalActivities` of one item. | small |
| `get_gear_activities` | `gearUUID, [limit]` | The activities with this item. Each activity uses approximately 6 KB, so give a small `limit`. The maximum is 1000. | large |
| `get_activity_gear_v2` | `activity_id` | The gear of one activity. The fields are the same as in `get_gear_list`. | small |
| `get_activity_gear` | `activity_id` | The same in an old format: `displayName`, `gearTypeName`. Use `get_activity_gear_v2` instead. | small |
| `get_user_gear_types` | none | The types of gear that the user has: `activeGearTypes`, `retiredGearTypes`. | small |
| `get_gear_types` | none | All types of gear in Garmin Connect. | small |
| `get_gear_make_models` | `keywords` | Searches the brands and models that Garmin knows: `makeModelName`. | medium |
| `get_gear` | `userProfileNumber` | Active and retired gear in an old format: `displayName`, `gearStatusName`, `dateBegin`, `maximumMeters`. It has no used distance. | medium |
| `get_gear_defaults` | `userProfileNumber` | The default gear for each activity type. | small |

`userProfileNumber` is `userProfileId` in the result of `get_user_summary`.

If a `uuid` does not exist, the exit code can be 0 and the result empty.
