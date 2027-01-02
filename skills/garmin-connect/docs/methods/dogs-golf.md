# Dog and golf methods

Run each method as `garminconnect-for-agents call METHOD [ARG ...]`.

## Dogs

Run `get_dogs` first. If the list is empty, the account has no dog. Stop.

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_dogs` | `[status]` | The dogs of the user. Weight is in grams. `status` is `active` or `retired`. | small |
| `get_dog` | `dog_id` | One dog. Garmin refuses an ID that does not exist. | not known |
| `get_dog_stats` | `dog_ids, start, end` | Activities with dogs for each day: `date`, `countOfActivities`, `stats`. Give the IDs as a list: `'[123]'`. | small |
| `get_dog_lifetime_stats` | `[metrics]` | Totals of all activities with dogs: `countOfActivities`, `stats.all.distance`, `stats.all.duration`. | small |
| `get_dog_activities_enabled` | none | If the user enabled activities with dogs: `userOptionType`. | small |
| `get_dog_breeds` | none | The name of each breed ID. | large |

## Golf

Run `get_golf_user_stats` first. If `numRounds` is 0, there are no rounds. Then only `get_golf_club_stats` can have data.

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_golf_user_stats` | none | The number of rounds in `numRounds`. With rounds, also the handicap and other statistics. | small |
| `get_golf_summary` | `[start], [limit]` | The list of rounds. The default limit is 100. | small |
| `get_golf_club_stats` | `[limit]` | The clubs of the user: `clubTypeId`, `averageDistance`, `adviceDistance`, `retired`. `limit` has no effect. | medium |
| `get_golf_scorecard` | `scorecard_id` | One round. An ID that does not exist gives an empty result. | not known |
| `get_golf_shot_data` | `scorecard_id, [hole_numbers]` | The shots of one round. Write holes as `1,2,3`. If you give a hole from 10 to 18, the result has all 18 holes. | not known |

The sizes of the dog and golf methods are for an account without a dog and without rounds. With data, the results can be larger.
