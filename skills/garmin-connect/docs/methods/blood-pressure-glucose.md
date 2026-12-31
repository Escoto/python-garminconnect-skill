# Blood pressure and glucose methods

Run each method as `garminconnect-for-agents call METHOD [ARG ...]`.

The test account had no readings. Thus, the fields of one reading are not listed here. An empty list means that the user recorded no readings.

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_blood_pressure` | `startdate, [enddate]` | Each day with readings in `measurementSummaries`. Use this first. | small |
| `get_blood_pressure_day` | `[cdate]` | The readings of one day in `bloodPressureMeasurements`. | small |
| `get_daily_last_blood_pressure` | `start, end` | The last reading of each day. | small |
| `get_weekly_blood_pressure` | `[end]` | The 52 weeks that end on `end`, in `measurementSummaries`. | not known |
| `get_blood_pressure_categories` | none | The limits of each category: `category`, `systolic`, `diastolic`. | small |
| `get_glucose_data` | `cdate` | The glucose readings of one day in `glucoseList`, with `min` and `max`. | small |
| `get_glucose_data_range` | `start, end` | The same for a period. | small |

Give the values and the category from Garmin. Do not make a diagnosis.
