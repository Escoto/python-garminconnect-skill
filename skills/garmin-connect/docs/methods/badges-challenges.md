# Badge and challenge methods

Run each method as `garminconnect-for-agents call METHOD [ARG ...]`.

## Badges

The important fields are `badgeName`, `badgeEarnedDate`, `badgeEarnedNumber` (how many times), `badgePoints`, `badgeProgressValue` and `badgeTargetValue`. Each badge uses approximately 1 KB, so filter the long lists.

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_latest_earned_badges` | `[limit]` | The newest badges. The default is 5. Use this first. | medium |
| `get_earned_badges` | none | All badges that the user earned. The result can be 300 KB. | large |
| `get_in_progress_badges` | none | Badges that the user started. | large |
| `get_available_badges` | none | Badges that the user did not earn yet. The result can be 300 KB. | large |
| `get_badge_detail` | `badge_id` | One badge. The ID is `badgeId`. | medium |
| `get_badges_for_activity` | `activity_id` | Badges that one activity gave. | small |
| `get_badges_for_day` | `[cdate]` | Badges of one day. | small |
| `get_badge_attributes` | none | The names of the type, category, difficulty and unit IDs. | medium |

## Challenges

`start` is 1 or more. Each challenge uses approximately 1 KB, so give a small `limit`. The important fields are `badgeChallengeName`, `startDate`, `endDate`, `userJoined`, `badgeProgressValue` and `badgeTargetValue`.

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_badge_challenges` | `start, limit` | Badge challenges of the user. | medium |
| `get_non_completed_badge_challenges` | `start, limit` | Badge challenges that are not complete. | small |
| `get_available_badge_challenges` | `start, limit` | Badge challenges that the user can join. | medium |
| `get_badge_challenge` | `challenge_uuid` | One badge challenge. The ID is `uuid`. | small |
| `get_inprogress_virtual_challenges` | `start, limit` | Expeditions that the user started. | small |
| `get_completed_virtual_challenges` | `[start], [limit]` | Completed expeditions. | medium |
| `get_available_virtual_challenges` | `[start], [limit]` | Expeditions that the user can join. The default limit is 100. | large |

## Challenges with friends

These results can contain the names of other people. Show them only if the user asks.

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_active_adhoc_challenges` | none | Challenges that are not complete. | small |
| `get_adhoc_challenges` | `start, limit` | Old challenges: `adHocChallengeName`, `startDate`, `endDate`, `userRanking`, `playerCount`. `start` is 1 or more. | medium |
