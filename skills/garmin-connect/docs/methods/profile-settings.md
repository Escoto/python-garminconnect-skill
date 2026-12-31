# Profile, privacy and consent methods

Run each method as `garminconnect-for-agents call METHOD [ARG ...]`.

These methods give personal data. Use them only if the user asks for this data. Show only the field that the user needs. `status` gives the units, the time zone and the date of today without personal data.

## Profile

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_userprofile_settings` | none | Formats and units: `preferredLocale`, `measurementSystem`, `timeFormat`, `firstDayOfWeek`. It also has `displayName`. | small |
| `get_full_name` | none | The full name of the user. | small |
| `get_user_profile` | none | `userData`: `birthDate`, `gender`, `height`, `weight` in grams, `vo2MaxRunning`, `lactateThresholdHeartRate`. | medium |
| `get_personal_information` | `[include_biometric], [include_vo2max]` | `userInfo` with `email`, `birthDate`, `age` and `countryCode`. `biometricProfile` with height and weight. | small |
| `get_user_profile_base` | none | `firstName`, `lastName`, `emailAddress`, `birthDate`. | small |
| `get_usage_indicators` | none | The features that the watches and the data of the user permit. Search for one name, for example `hasRunningPowerZonesCapableDevice`. | large |

## Privacy and consent

You can only read these settings. The user changes them in Garmin Connect.

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_privacy_settings` | none | Who can see activities, profile and health data: `categoryAccessRule` in each group. | medium |
| `has_upload_consent` | none | `true` if the user permits uploads to Garmin. | small |
| `get_upload_consent` | none | The same consent with details: `userOption` is `opt-in` or `opt-out`. | small |
| `get_consent_feature` | `feature_type` | The same fields for one feature: `UPLOAD`, `INSIGHTS`, `ADAPTIVE_TRAINING_PLAN`, `PRODUCT_IMPROVEMENT_DATA_USAGE`, `AUTO_ACTIVITY_DETECTION`, `POPULARITY_ROUTING` or `CONNECT_AUTO_APPROVE_FOLLOWER`. | small |
| `get_consent_text` | `[consent_type_id], [locale]` | The text of a consent. The default is the text for uploads. | medium |
