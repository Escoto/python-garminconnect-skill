# Floors, hydration, intensity and long periods

Run each method as `garminconnect-for-agents call METHOD [ARG ...]`.

If Garmin refuses a long period, use a shorter one. The methods for weeks and months end on `end`. The default is 52 weeks or 12 months. Give a smaller number to get a smaller result.

## One value for each day

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_daily_floors_stats` | `start, end` | `values`: `wellnessFloorsAscended`, `wellnessFloorsDescended`. Maximum 28 days. | small |
| `get_daily_hydration_stats` | `start, end` | `valueInML`, `goalInML`. Days without data are not in the list. Maximum 31 days. | small |
| `get_daily_intensity_minutes_stats` | `start, end` | `moderateValue`, `vigorousValue`, `weeklyGoal`. Maximum 31 days. | small |
| `get_daily_respiration_stats` | `start, end` | `avgWakingRespiration`, `avgSleepRespiration`. Maximum 31 days. | small |
| `get_daily_stats` | `start, end, [stats_type], [current_date], [aggregated]` | `values` and averages in `aggregations`. `stats_type` is `STEPS`, `CALORIES` or `PUSHES`. | small |

## One value for each week or month

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_weekly_steps` | `end, [weeks]` | `values`: `totalSteps`, `averageSteps`, `totalDistance`. | medium |
| `get_weekly_calories_stats` | `[end], [weeks]` | `values`: `totalCalories`, `activeCalories`, `averageDailyTotalCalories`. | medium |
| `get_weekly_heart_rate_stats` | `[end], [weeks]` | `values`: `avgRestingHR`, `wellnessMaxAvgHR`, `wellnessMinAvgHR`. | medium |
| `get_weekly_floors_stats` | `[end], [weeks]` | `values`: `wellnessFloorsAscended`, `wellnessFloorsDescended`. | medium |
| `get_weekly_hydration_stats` | `[end], [weeks]` | `value`, `goal`. | small |
| `get_weekly_intensity_minutes` | `start, end` | `moderateValue`, `vigorousValue`, `weeklyGoal`. | small |
| `get_monthly_steps` | `[end], [months]` | `values`: `totalSteps`, `totalDistance`. | small |
| `get_weekly_wellness_stats` | `start, end, [metric_ids]` | Resting heart rate in `allMetrics.metricsMap`. Do not give `metric_ids`. | small |
| `get_monthly_wellness_stats` | `start, end, [metric_ids]` | The same for each month. Use the first day of a month for the dates. | small |

## One value for the full period

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_stats_averages` | `start, end` | `averageSteps`, `averageRestingHeartRate`. | small |
| `get_lifetime_totals` | none | `totalSteps`, `totalCalories`, `totalActiveDays`, `totalGoalsMetInDays`. | small |

## Details of one day

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_hydration_data` | `cdate` | `valueInML`, `goalInML`, `sweatLossInML`, `activityIntakeInML`. | small |
| `get_hydration_all_data` | `[cdate]` | The same, with the containers of the user. | small |
| `get_floors` | `cdate` | Floors for each 15 minutes in `floorValuesArray`. | medium |
| `get_hourly_intensity_minutes` | `[end], [days]` | Intensity minutes for each hour in `dailyStats`. Maximum 7 days, all in the same calendar week. | medium |
| `get_daily_movement` | `[cdate]` | Movement during the day in `movementValues`. | large |
| `get_all_day_events` | `cdate` | Activities that the watch found automatically. | small |
| `get_body_battery_message` | none | The body battery message of today: `deltaValue`, `timeOfDay`. | small |
