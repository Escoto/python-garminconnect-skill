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
| `get_nutrition_meals_range` | `start, end, [enabled_only]` | The meals of each day in `dailyMeals`, for 182 days at most. | small |
| `get_weekly_calorie_summary` | `[end]` | Averages for the 52 weeks before `end`: `averageBurnedCalories`, `averageNutritionContents`, `averageDailyGoal`. | small |

The sizes are for an account without food data. With food data, the results can be larger.

## Foods, meals and goals

Garmin refused these methods in the test. The probable cause is that they need a Garmin Connect+ subscription. If Garmin refuses one, tell the user. Do not try the others. The sizes are not known.

| Method | Arguments | Result |
|---|---|---|
| `search_foods` | `query, [start], [limit], [region_code], [language_code]` | Foods from the Garmin list: `results`. |
| `get_food_autocomplete` | `query, [region_code], [language_code]` | Names for the start of a word. |
| `lookup_food_by_barcode` | `barcode, [region_code], [language_code]` | The food with this barcode. |
| `parse_food_description` | `text, [region_code], [language_code]` | Foods from a text, for example `"2 eggs and toast"`. |
| `get_recent_foods` | `[cdate], [meal_id], [start], [limit], [sort]` | Foods that the user logged recently. |
| `get_nutrition_favorites` | `[query], [start], [limit]` | Favorite foods and meals: `consumables`. |
| `get_custom_foods` | `[query], [start], [limit]` | Foods that the user made: `customFoods`. |
| `get_custom_food` | `custom_food_id` | One of them. The ID is `foodId`. |
| `get_custom_meals` | `[query], [start], [limit]` | Meals that the user made: `customMeals`. |
| `get_custom_meal` | `custom_meal_id` | One of them. |
| `get_recipes` | `[query], [start], [limit]` | Recipes of the user: `recipes`. |
| `get_recipe` | `food_id` | One recipe. The ID is `foodId`, not `recipeId`. |
| `calculate_nutrition_goals` | `weight_change_type, current_weight_grams, target_weight_grams, [weight_change_rate_grams], [activity_level], [active_daily_calories], [daily_calorie_goal], [macro_percentages], [as_of_date]` | The goals that Garmin recommends. It saves nothing. The type is `LOSS`, `GAIN`, `MAINTAIN` or `NO_GOAL`. Give an activity level, for example `LIGHTLY_ACTIVE`, or the active calories. |
| `get_micronutrient_guidance` | `age, gender, [is_pregnant]` | Recommended vitamins and minerals. `gender` is `MALE` or `FEMALE`. |
| `get_nutrition_metadata` | `[metadata_type]` | Units, regions and meals. |
| `get_custom_food_serving_units` | none | Units for foods that the user makes. |
| `get_nutrition_countries_and_languages` | none | Values for `region_code` and `language_code`. |

For a search, give `region_code` and `language_code`, for example `US` and `en`. Without them, the exit code can be 2.
