# Changelog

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
