# Course methods

Run each method as `garminconnect-for-agents call METHOD [ARG ...]`.

A course is a route that the user saved. Run `get_courses` to get `courseId`. Use it as `course_id`.

Courses show locations, for example the home of the user. Use the coordinates only if the user asks. Distance and elevation are in metres.

## Find a course

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_courses` | none | All courses of the user: `courseId`, `courseName`, `activityType.typeKey`, `distanceInMeters`, `elevationGainInMeters`. | large |
| `get_course_favorites` | none | The favorite courses. | small |
| `search_courses` | `north, south, east, west, [start], [limit], [course_types], [min_distance], [max_distance], [min_ascent], [max_ascent], [name]` | Public courses in an area: `courseSummaryDTOs` with the same fields. The area is in degrees. `course_types` is a list, for example `'["running", "road_biking"]'`. Garmin refuses an incorrect type. Write `null` for an argument that you do not need. | large |

## One course

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_course_metadata` | `course_id` | `name`, `activityType`, `distanceInMeters`. Use this first. | small |
| `get_course_demands` | `course_id` | Cycling courses only: `anaerobicCapacity`, `aerobicCapacity`, `aerobicEndurance`, each 0 to 100. Garmin refuses other courses. | small |
| `get_course_climbs` | `course_id` | Each climb: `startDistance`, `distance`, `elevationGain`, `avgGrade`, `category`. | large |
| `get_course_onroute_features` | `course_id, [climbs], [hazards], [unpaved_sections], [high_traffic_sections]` | `climbs`, `hazards`, `unpavedSections`, `highTrafficSections`. Write `false` for the parts that you do not need. | large |
| `get_course` | `course_id` | The full course with all points. It can use more than 700 KB. | large |
| `get_course_lines` | `course_id` | The track as lines. It can use more than 1 MB. | large |
| `convert_activity_to_course` | `activity_id` | A course from the track of an outdoor activity. It does not save the course. Garmin refuses an activity without a track. | large |

## Pace and power plans

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_pace_bands` | none | PacePro plans: `paceBandSummary` with `name`, `courseId`, `totalDistance`, `goalTime` in seconds, `goalSpeed` in metres per second, and `paceBandSplits`. | medium |
| `get_pace_band_summaries` | `course_id` | The PacePro plans of one course. | small |
| `get_power_guides` | `[course_id]` | The PowerGuide plans of the user or of one course. | small |
