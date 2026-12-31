# Nutrition methods

Run each method as `garminconnect-for-agents call METHOD [ARG ...]`.

These methods give the food that the user logged. For the energy that the user burned, use `get_calories_daily` in [Daily health](daily-health.md).

Run `get_nutrition_status` first. If `hasUsedNutrition` and `hasUsedMFP` are `false`, there is no food data. Stop.

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_nutrition_status` | none | `currentStatus`, `hasUsedNutrition`, `hasUsedMFP` (MyFitnessPal). | small |
| `get_calorie_summary` | `start, end, [current_date]` | Totals for a period: `caloriesBurned`, `dailyNutritionContents`, `mealNutritionContents`, `averageNutritionContents`. | small |
| `get_nutrition_daily_food_log` | `cdate, [include_goals], [include_nutrition], [meal_id]` | Food of one day: `mealDetails`, `loggedFoodsWithServingSizes`. | small |
| `get_nutrition_daily_meals` | `cdate` | The `meals` of one day. | small |
| `get_nutrition_daily_settings` | `cdate` | The nutrition settings of the user. | small |

The sizes are for an account without food data. With food data, the results can be larger.
