# Daily health methods

Run each method as `garminconnect-for-agents call METHOD [ARG ...]`.

Use `metrics recovery` first for resting heart rate, body battery and stress. It uses fewer tokens.

A negative value for stress means that there is no measurement.

## One value for each day

Use these methods for a period.

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_daily_steps` | `start, end` | `totalSteps`, `stepGoal`, `totalDistance` in metres. | small |
| `get_calories_daily` | `start, end` | `active`, `resting` and `total`, in kcal. | small |
| `get_rhr_daily` | `start, end` | Resting heart rate in `value`. Use it for a trend of many months. | small |
| `get_daily_heart_rate_stats` | `start, end` | `values`: `restingHR`, `wellnessMaxAvgHR`, `wellnessMinAvgHR`. Maximum 28 days. | small |
| `get_daily_body_battery_stats` | `start, end` | `values`: `lowBodyBattery`, `highBodyBattery`. Maximum 28 days. | small |
| `get_daily_stress_stats` | `start, end` | `values`: `overallStressLevel` and the duration of rest, low, medium and high stress. Maximum 28 days. | small |
| `get_body_battery` | `startdate, [enddate]` | `charged`, `drained`, and the activities and sleep that changed the value in `bodyBatteryActivityEvent`. Maximum 31 days. | large |
| `get_daily_summaries` | `start, end` | All daily values in `data`: `movement`, `calories`, `heartRate`, `intensityMinutes`, `stress`, `bodyBattery`. Use it only if you need many types of data. Maximum 366 days. | large |

## One value for a week

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_week_average_resting_hr` | `[cdate]` | `weekAvgRestingHR`: the 7-day average on this date. | small |
| `get_weekly_stress` | `end, [weeks]` | Average stress for each week in `value`. The default is 52 weeks. | small |

## Details of one day

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_stats` | `cdate` | Daily summary: `totalSteps`, `totalKilocalories`, `restingHeartRate`, `floorsAscended`, `moderateIntensityMinutes`, `vigorousIntensityMinutes`. | medium |
| `get_user_summary` | `cdate` | The same result as `get_stats`. Use `get_stats`. | medium |
| `get_intensity_minutes_data` | `cdate` | `moderateMinutes`, `vigorousMinutes`, `weeklyTotal`, `weekGoal`. | small |
| `get_rhr_day` | `cdate` | Resting heart rate of one day. Use `get_rhr_daily`, because its result is easier to read. | small |
| `get_spo2_data` | `cdate` | Blood oxygen: `averageSpO2`, `lowestSpO2`, `avgSleepSpO2`, `lastSevenDaysAvgSpO2`. | small |
| `get_respiration_data` | `cdate` | Breaths per minute: `avgWakingRespirationValue`, `avgSleepRespirationValue`, `lowestRespirationValue`, `highestRespirationValue`. | large |
| `get_heart_rates` | `cdate` | `restingHeartRate`, `minHeartRate`, `maxHeartRate`, and the values during the day in `heartRateValues`. | large |
| `get_steps_data` | `cdate` | Steps for each 15 minutes: `startGMT`, `steps`, `primaryActivityLevel`. | large |
| `get_stress_data` | `cdate` | `avgStressLevel`, `maxStressLevel`, and the stress and body battery values during the day. | large |
| `get_all_day_stress` | `cdate` | The same result as `get_stress_data`. Use `get_stress_data`. | large |
| `get_body_battery_events` | `cdate` | Each event that changed the body battery: `event.eventType`, `event.bodyBatteryImpact`, `averageStress`. For the events only, use `get_body_battery` with one day. | large |
