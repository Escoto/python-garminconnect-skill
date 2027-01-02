# Device methods

Run each method as `garminconnect-for-agents call METHOD [ARG ...]`.

These methods are for watches, scales and sensors. For shoes and bikes, use [Gear](gear.md).

Some results have `serialNumber` and `unitId`. Do not show them unless the user asks.

| Method | Arguments | Result | Size |
|---|---|---|---|
| `get_device_last_used` | none | The device that synced last: `lastUsedDeviceName`, `userDeviceId`, `lastUsedDeviceUploadTime`. Use this first. | small |
| `get_active_devices` | none | The active devices: `productDisplayName`, `deviceId`, `currentFirmwareVersion`, `deviceStatus`. Use this for a list. | large |
| `get_sensors` | none | Heart rate straps, power meters and other sensors: `deviceName`, `sensorType`, `batteryStatus`, `batteryLevel`, `lastConnected`. | small |
| `get_devices` | none | All devices with each capability. Each device uses approximately 32 KB. Use `get_active_devices` instead. | large |
| `get_all_devices` | none | The same, also with inactive devices. | large |
| `get_historical_devices` | none | Devices from the past. Each device uses approximately 32 KB. | large |
| `get_primary_training_device` | none | The device that Garmin uses for training data: `PrimaryTrainingDevice.deviceId`. Print only this field. The full result can be 250 KB. | large |
| `get_user_device` | `device_id` | The last upload and download of one device: `lastUploadTimestamp`, `lastDownloadTimestamp`. | small |
| `get_device_settings` | `device_id` | Settings of one device: `timeFormat`, `measurementUnits`, `alarms`, `activityTracking`. | medium |
| `get_device_app_info` | `device_id` | The type and software data of one device. | large |
| `get_device_displayed_activities` | `device_id` | The activity profiles on one device. It can be empty. | small |
| `get_device_alarms` | none | The active alarms of all devices. | small |
| `get_device_messages` | none | Updates and workouts that wait for a sync: `numOfMessages`, `messages`. | large |
| `get_device_solar_data` | `device_id, startdate, [enddate]` | Solar data in `solarDailyDataDTOs`, for 8 days at most. For a longer period, the message incorrectly tells you to try again later. | small |
| `get_device_solar_gain` | `device_id, start, end` | Solar gain for each day in `solarGainDailyDetailDTOList`, for 32 days at most. | small |

Only devices with a solar panel have solar data. The sizes of the two solar methods are for a device without a solar panel.

If a device ID does not exist, most methods give exit code 0. `get_device_settings` then gives default settings that look real. Thus, use only an ID from `get_active_devices` or `get_device_last_used`.
