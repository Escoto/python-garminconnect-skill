# Women's health methods

Run each method as `garminconnect-for-agents call METHOD [ARG ...]`.

This data is very sensitive. Use these methods only if the user asks for this data. Show only the field that the user needs.

An empty result means that there is no data. Do not make a medical diagnosis. Do not tell the user that they are pregnant or not pregnant because of a result.

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_menstrual_data_for_date` | `fordate, [today_date]` | The cycle on one day. Use this first. | small |
| `get_menstrual_cycle_summary` | `fordate` | A summary of the cycle on this date. | small |
| `get_menstrual_calendar_data` | `startdate, enddate` | The cycles in a period of 92 days at most. They can include predictions. | small |
| `get_menstrual_last_confirmed` | `fordate` | The last cycle that the user confirmed until this date. | small |
| `get_menstrual_reports` | `fordate, [number_of_cycles]` | A report of the last cycles. `number_of_cycles` is 1, 6 or 12. The default is 6. | small |
| `get_pregnancy_summary` | none | The pregnancy data that the user wrote. | small |

The fields are not in this guide. Read the field names in the result. With more data, the results can be larger.
