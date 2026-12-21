# Changelog

## 0.5.3

- **Breaking:** `performance --compact` no longer reports `running_vo2_max`. Garmin's overall VO2 max (`generic`) comes from whichever sport Garmin uses, which is cycling on accounts without runs. It is now `vo2_max` with `vo2_max_date` and `vo2_max_sport`. The cycling value stays `cycling_vo2_max` with `cycling_vo2_max_date`.

## 0.5.2

- Fix: `recovery` and `baseline` over more than one day returned no resting heart rate, sleep, body battery or stress. Garmin's range responses use different field names (for example `heartRate.restingValue`, `stress.avgLevel`, `bodyBattery.maxValue` and `values.totalSleepTimeInSeconds`), which the CLI now reads.
- Fix: `performance` returned no VO2 max unless Garmin measured one on that exact day. It now reports the newest value on or before the date: `get_max_metrics_latest` for today, and the last 90 days of `get_max_metrics_range` for a dated query, because the latest endpoint ignores its date. It reports the measurement date in `running_vo2_max_date` and `cycling_vo2_max_date`. It reads `vo2MaxPreciseValue`.
- If the days in a recovery response carry none of the known fields, `errors` reports an unrecognized response instead of returning empty values.

## 0.5.1

- The setup skill uses a neutral, professional tone. It uses exact names (Python, pip, the `garminconnect` library, Garmin Connect) in place of "the Garmin software" or "the Garmin tool", and less reassurance and "please".
- If the user starts to type Garmin credentials in the conversation, the agent tells them to use only their terminal.

## 0.5.0

- **Breaking:** the login is always `~/.garminconnect/garmin_tokens.json`, the location that python-garminconnect suggests. The CLI ignores `GARMINTOKENS` and no longer accepts `--tokenstore`. If you used another folder, sign in again with `login`.
- Error messages never repeat what was typed, because a value can be a secret. They still name the missing argument or the kind of problem.
- Add the `garmin-connect-setup` skill: a recipe in simple English that finds a working Python, or helps the user make a virtual environment, install the library and sign in. It supports Windows, macOS and Ubuntu, including WSL.
- Add `tools/check_environment.py` to that skill. It only reads. It checks the Python, pip and library versions, the virtual environment and the login folder, and gives the next step with commands for the user's terminal (PowerShell, Command Prompt or a POSIX shell).
- `garmin-connect` sends the agent to the setup skill when no interpreter is configured, the CLI cannot start or it exits with code 3.
- The sign-in hides the MFA code as it is typed.

## 0.4.0

- Add `login --replace` to sign in again into the same token folder. The new login is staged and replaces the old one only after it is saved, so a failed sign-in keeps the current login.
- Let queries on the same login take turns through an operating-system file lock, so concurrent token refreshes cannot overwrite each other.
- Warn on stderr and report `token_writable` in `status` when the process cannot write the token folder.
- Document the runtime requirements: Python 3.12 or newer, outbound HTTPS to Garmin and a writable token folder.
- List the version in the marketplace entry as well, and install Claude Code straight from GitHub.
- Remove the test suite and CI. Garmin access is tested in python-garminconnect.

## 0.3.0

- Use `tools/garmin_query.py` as the sole entry point. Callers now provide the interpreter and execution context.
- Remove both platform launchers. Existing integrations should invoke the Python file with the same subcommands.
- Preserve Unicode text across output encodings and keep account selection configurable.

## 0.2.0

- Guard dated performance queries, validate read arguments and separate partial results from failed queries.
- Batch recovery by date, distinguish morning readiness and add recovery baselines.
- Check activity rows before handing them to coaching tools, with explicit warnings on exclusions.
- Add offline Garmin integration checks and shared setup guidance.

## 0.1.0

- First version: `garmin-connect` skill for Claude Code and Codex.
- Read-only CLI `tools/garmin` with `status`, `activities`, `activity`, `recovery`, `performance`, `get` (allowlisted read methods) and `methods`.
- Interactive `login` that refuses to run without a terminal. Token-only access afterwards.
- Normalised activity and recovery rows in metric units, with per-source error reporting.
