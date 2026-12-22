"""Read-only Garmin Connect queries for coding agents, built on python-garminconnect.

Every command prints JSON to stdout. Exit codes: 0 ok, 2 usage, 3 library missing,
4 login needed or rejected, 5 Garmin rate limit, 6 network or Garmin error.
"""
import argparse
import contextlib
import errno
import getpass
import json
import math
import os
import re
import sys
import tempfile
import time
from datetime import date, timedelta
from pathlib import Path
from statistics import mean

VERSION = "0.5.5"
MAX_RANGE_DAYS = 31
TOKEN_FILE = "garmin_tokens.json"
LOCK_FILE = ".garmin_tokens.lock"
LOCK_WAIT_SECONDS = 60
VO2_LOOKBACK_DAYS = 90

EXIT_USAGE, EXIT_LIBRARY, EXIT_AUTH, EXIT_RATE, EXIT_GARMIN = 2, 3, 4, 5, 6

# Library methods that only read data (checked against garminconnect 0.3.22).
# Never add a method that adds, sets, updates, uploads, deletes, imports, schedules or downloads.
READ_METHODS = frozenset({
    # Activities
    "count_activities", "get_activities", "get_activities_by_date", "get_activities_fordate",
    "get_last_activity", "get_activity", "get_activity_details", "get_activity_splits",
    "get_activity_typed_splits", "get_activity_split_summaries", "get_activity_laps",
    "get_activity_hr_in_timezones", "get_activity_power_in_timezones", "get_activity_weather",
    "get_activity_exercise_sets", "get_training_load_activities", "get_fastest_splits",
    "get_progress_summary_between_dates",
    # Daily summaries and heart rate
    "get_stats", "get_user_summary", "get_daily_summaries", "get_heart_rates",
    "get_daily_heart_rate_stats", "get_rhr_day", "get_rhr_daily", "get_week_average_resting_hr",
    "get_steps_data", "get_daily_steps", "get_calories_daily", "get_intensity_minutes_data",
    "get_respiration_data", "get_spo2_data",
    # Sleep and HRV
    "get_sleep_data", "get_sleep_daily", "get_sleep_scores_daily", "get_sleep_stats_overall",
    "get_hrv_data", "get_hrv_data_range",
    # Body battery and stress
    "get_body_battery", "get_body_battery_events", "get_daily_body_battery_stats",
    "get_stress_data", "get_all_day_stress", "get_daily_stress_stats", "get_weekly_stress",
    # Training readiness, status and load
    "get_training_readiness", "get_training_readiness_range", "get_morning_training_readiness",
    "get_training_status", "get_daily_training_status", "get_weekly_training_status",
    "get_training_four_week_load_balance", "get_endurance_score", "get_hill_score",
    "get_running_tolerance", "get_stamina_curve",
    # Performance and zones
    "get_max_metrics", "get_max_metrics_latest", "get_max_metrics_range", "get_race_predictions",
    "get_lactate_threshold", "get_cycling_ftp", "get_functional_threshold_power_range",
    "get_heart_rate_zones", "get_power_zones", "get_fitness_age_details",
    # Body composition
    "get_body_composition", "get_weigh_ins", "get_latest_weight",
    # Profile settings that the commands need
    "get_unit_system", "get_user_timezone",
})

ARG_PATTERN = re.compile(r"^[A-Za-z0-9_.-]{1,40}$")
DATE_PATTERN = re.compile(r"^\d{4}-\d{2}-\d{2}$")


class Failure(Exception):
    """A handled error with an exit code and a message for stderr."""

    def __init__(self, code, message):
        super().__init__(message)
        self.code = code


# ---------------------------------------------------------------------------
# Library access
# ---------------------------------------------------------------------------

def load_library():
    try:
        import garminconnect
    except ImportError:
        raise Failure(EXIT_LIBRARY, "The garminconnect package is not installed. See docs/SETUP.md.")
    return garminconnect


def tokenstore_path():
    """Use one location for every command in the current user's home."""
    return Path.home() / ".garminconnect"


def token_folder_writable(tokenstore):
    """The library may refresh the login during any request and rewrites the token file."""
    token = tokenstore / TOKEN_FILE
    return os.access(tokenstore, os.W_OK) and (not token.exists() or os.access(token, os.W_OK))


def _try_lock(fd):
    if os.name == "nt":
        import msvcrt
        os.lseek(fd, 0, os.SEEK_SET)
        msvcrt.locking(fd, msvcrt.LK_NBLCK, 1)
    else:
        import fcntl
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)


def _unlock(fd):
    if os.name == "nt":
        import msvcrt
        os.lseek(fd, 0, os.SEEK_SET)
        msvcrt.locking(fd, msvcrt.LK_UNLCK, 1)
    else:
        import fcntl
        fcntl.flock(fd, fcntl.LOCK_UN)


BUSY_ERRNOS = {errno.EAGAIN, errno.EWOULDBLOCK, errno.EACCES, errno.EDEADLK}


@contextlib.contextmanager
def token_lock(tokenstore, wait=LOCK_WAIT_SECONDS):
    """Let one process at a time use a token folder, so concurrent refreshes cannot
    overwrite each other. The operating system releases the lock if a process dies.
    Yields False when the folder cannot hold a lock file, which only removes this protection."""
    try:
        fd = os.open(tokenstore / LOCK_FILE, os.O_RDWR | os.O_CREAT, 0o600)
    except OSError:
        yield False
        return
    locked = False
    try:
        deadline = time.monotonic() + wait
        while not locked:
            try:
                _try_lock(fd)
                locked = True
            except OSError as error:
                if error.errno not in BUSY_ERRNOS:
                    break  # the file system has no locking support
                if time.monotonic() >= deadline:
                    raise Failure(EXIT_GARMIN, "Another query is still using this Garmin login. Try again shortly.")
                time.sleep(0.2)
        try:
            yield locked
        finally:
            if locked:
                _unlock(fd)
    finally:
        os.close(fd)


def make_client(tokenstore, scope):
    """Use only the saved login. Diagnose a missing dependency first.
    The token folder stays locked until the command finishes (scope closes)."""
    library = load_library()
    if not (tokenstore / TOKEN_FILE).is_file():
        raise Failure(EXIT_AUTH, "No saved Garmin login. Run the login command in your terminal.")
    if not token_folder_writable(tokenstore):
        print("garmin: warning: this process cannot write the token folder. A login that Garmin "
              "refreshes during the query cannot be saved, so a later query may need a new sign-in.",
              file=sys.stderr)
    scope.enter_context(token_lock(tokenstore))
    client = library.Garmin()
    client.login(str(tokenstore))
    return client


def connect(args):
    return make_client(tokenstore_path(), args.scope)


def classify(error):
    """Map a library exception to an exit code by class name, or None if unknown."""
    names = {cls.__name__ for cls in type(error).__mro__}
    if "GarminConnectAuthenticationError" in names:
        return EXIT_AUTH
    if "GarminConnectTooManyRequestsError" in names:
        return EXIT_RATE
    if "GarminConnectConnectionError" in names:
        return EXIT_GARMIN
    return None


# ---------------------------------------------------------------------------
# Input checks
# ---------------------------------------------------------------------------

def iso_day(value):
    if not DATE_PATTERN.fullmatch(value or ""):
        raise Failure(EXIT_USAGE, "Use dates in the form YYYY-MM-DD.")
    try:
        return date.fromisoformat(value)
    except ValueError:
        raise Failure(EXIT_USAGE, "A date does not exist in the calendar. Use YYYY-MM-DD.")


def day_range(start, end=None):
    first = iso_day(start)
    last = iso_day(end) if end else first
    if last < first:
        raise Failure(EXIT_USAGE, "END is before START")
    if (last - first).days + 1 > MAX_RANGE_DAYS:
        raise Failure(EXIT_USAGE, f"A range can span at most {MAX_RANGE_DAYS} days")
    return [first + timedelta(days=i) for i in range((last - first).days + 1)]


def activity_id(value):
    if not re.fullmatch(r"[0-9]{1,19}", value or "") or int(value) == 0:
        raise Failure(EXIT_USAGE, "Expected a positive numeric activity ID.")
    return value


# Each entry describes the subset of positional arguments exposed by the CLI.
# Keep the allowlist independent: a signature alone cannot grant access.
GET_ARGS = {
    "get_activities": "offset? limit?",
    "get_functional_threshold_power_range": "day day ftp_sport?",
    "get_activities_by_date": "day day? sport? sort?",
    "get_body_battery": "day day?",
    "get_body_composition": "day day?",
    "get_endurance_score": "day day?",
    "get_hill_score": "day day?",
    "get_fastest_splits": "day day sport? limit?",
    "get_progress_summary_between_dates": "day day metric? bool?",
    "get_weekly_stress": "day weeks?",
    "get_running_tolerance": "day day aggregation?",
    "get_stamina_curve": "day? sport?",
    "get_max_metrics_range": "day day aggregation?",
    "get_race_predictions": "day? day? interval?",
}
for _name in (
    "get_training_load_activities", "get_daily_summaries", "get_daily_heart_rate_stats",
    "get_rhr_daily", "get_daily_steps", "get_calories_daily", "get_sleep_daily",
    "get_sleep_scores_daily", "get_sleep_stats_overall", "get_hrv_data_range",
    "get_daily_body_battery_stats", "get_daily_stress_stats", "get_training_readiness_range",
    "get_weekly_training_status", "get_weigh_ins",
):
    GET_ARGS[_name] = "day day"
for _name in ("get_week_average_resting_hr", "get_max_metrics_latest",
              "get_fitness_age_details", "get_latest_weight"):
    GET_ARGS[_name] = "day?"
for _name in ("count_activities", "get_last_activity", "get_unit_system", "get_user_timezone",
              "get_lactate_threshold", "get_heart_rate_zones", "get_power_zones", "get_cycling_ftp"):
    GET_ARGS[_name] = ""
for _name in READ_METHODS:
    GET_ARGS.setdefault(_name, "id" if _name.startswith("get_activity") else "day")


def method_args(method, values):
    spec = GET_ARGS[method].split()
    required = sum(not arg.endswith("?") for arg in spec)
    if not required <= len(values) <= len(spec) or (
        method == "get_race_predictions" and len(values) not in (0, 3)
    ):
        raise Failure(EXIT_USAGE, f"Check arguments for {method} in docs/METHODS.md.")
    choices = {
        "sort": ("asc", "desc"), "interval": ("daily", "monthly"),
        "aggregation": ("daily", "weekly", "monthly"),
        "metric": ("distance", "duration", "movingDuration", "elevationGain"),
        "bool": ("true", "false"),
        "ftp_sport": ("RUNNING", "CYCLING"),
    }
    if method == "get_running_tolerance":
        choices["aggregation"] = ("daily", "weekly")
    if method == "get_stamina_curve":
        choices["sport"] = ("running", "cycling")
    bounds = {"offset": (0, 1000000), "limit": (1, 1000), "weeks": (1, 4)}
    args = []
    for arg, value in zip(spec, values):
        kind = arg.rstrip("?")
        if not ARG_PATTERN.fullmatch(value) or (kind in choices and value not in choices[kind]):
            raise Failure(EXIT_USAGE, f"Invalid {kind} for {method}.")
        if kind == "day":
            iso_day(value)
        elif kind == "id":
            activity_id(value)
        elif kind in bounds:
            low, high = bounds[kind]
            if not value.isdigit() or not low <= int(value) <= high:
                raise Failure(EXIT_USAGE, f"Invalid {kind} for {method}.")
            value = int(value)
        elif kind == "bool":
            value = value == "true"
        args.append(value)
    if method == "get_activities_by_date" and len(args) == 1:
        args.append(args[0])  # Never request an unbounded interval.
    if len(args) >= 2 and spec[1].startswith("day"):
        day_range(args[0], args[1])
    if method == "get_weekly_stress" and len(args) == 1:
        args.append(4)
    return args


# ---------------------------------------------------------------------------
# Normalisation
# ---------------------------------------------------------------------------

def dig(data, *keys):
    for key in keys:
        if isinstance(data, dict):
            data = data.get(key)
        elif isinstance(data, list) and isinstance(key, int) and -len(data) <= key < len(data):
            data = data[key]
        else:
            return None
    return data


def num(value, scale=1.0, digits=1, allow_negative=False):
    """Round a Garmin number; None, non-numbers, NaN and (by default) negative sentinels become None."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return None
    if not math.isfinite(value) or (value < 0 and not allow_negative):
        return None
    result = round(value * scale, digits)
    return int(result) if digits == 0 else result


def normalise_activity(raw):
    start = raw.get("startTimeLocal") or ""
    return {
        "date": start[:10] or None,
        "start_time_local": start or None,
        "activity_id": raw.get("activityId"),
        "name": raw.get("activityName"),
        "type": dig(raw, "activityType", "typeKey"),
        "duration_min": num(raw.get("duration"), 1 / 60),
        "moving_min": num(raw.get("movingDuration"), 1 / 60),
        "distance_km": num(raw.get("distance"), 1 / 1000, 2),
        "elevation_gain_m": num(raw.get("elevationGain"), digits=0),
        "avg_hr": num(raw.get("averageHR"), digits=0),
        "max_hr": num(raw.get("maxHR"), digits=0),
        "avg_power": num(raw.get("avgPower"), digits=0),
        "norm_power": num(raw.get("normPower"), digits=0),
        "avg_cadence_spm": num(raw.get("averageRunningCadenceInStepsPerMinute"), digits=0),
        "avg_cycling_cadence_rpm": num(raw.get("averageBikingCadenceInRevPerMinute"), digits=0),
        "calories": num(raw.get("calories"), digits=0),
        "aerobic_te": num(raw.get("aerobicTrainingEffect")),
        "anaerobic_te": num(raw.get("anaerobicTrainingEffect")),
        "training_load": num(raw.get("activityTrainingLoad")),
        "total_sets": num(raw.get("totalSets"), digits=0),
        "total_reps": num(raw.get("totalReps"), digits=0),
    }


def latest_readiness(entries):
    """Pick the newest readiness snapshot per calendar date."""
    best = {}
    for entry in entries or []:
        if not isinstance(entry, dict) or not entry.get("calendarDate"):
            continue
        day = entry["calendarDate"]
        if day not in best or (entry.get("timestamp") or "") > (best[day].get("timestamp") or ""):
            best[day] = entry
    return best


# Single-day reads (get_stats, get_sleep_data) and range reads (get_daily_summaries,
# get_sleep_daily) name the same measurement differently. Each field lists both.
STATS_FIELDS = {
    "resting_hr": (("restingHeartRate",), ("heartRate", "restingValue")),
    "body_battery_high": (("bodyBatteryHighestValue",), ("bodyBattery", "maxValue")),
    "body_battery_low": (("bodyBatteryLowestValue",), ("bodyBattery", "minValue")),
    "stress_avg": (("averageStressLevel",), ("stress", "avgLevel")),
}
SLEEP_FIELDS = {
    "sleep_seconds": (("sleepTimeSeconds",), ("sleepTimeInSeconds",), ("totalSleepTimeInSeconds",)),
    "sleep_score": (("overallSleepScore",), ("sleepScores", "overall", "value"), ("sleepScore",)),
}
HRV_FIELDS = {"hrv_ms": (("lastNightAvg",),), "hrv_weekly_avg_ms": (("weeklyAvg",),)}


def pick(record, paths):
    for path in paths:
        value = dig(record, *path)
        if value is not None:
            return value
    return None


def sleep_record(entry):
    """get_sleep_daily wraps each day's measurements in "values"."""
    values = dig(entry, "values")
    return values if isinstance(values, dict) else entry


def check_fields(errors, source, records, fields):
    """Report a response whose days carry none of the known fields instead of returning empty values."""
    present = [record for record in records if isinstance(record, dict) and record]
    if present and not any(path[0] in record  # a known field that is null means no measurement
                           for record in present for paths in fields.values() for path in paths):
        errors.append(f"{source}: unrecognized response")


def recovery_row(day, stats, hrv, sleep, readiness, morning, errors):
    return {
        "date": day,
        "resting_hr": num(pick(stats, STATS_FIELDS["resting_hr"]), digits=0),
        "hrv_ms": num(pick(hrv, HRV_FIELDS["hrv_ms"]), digits=0),
        "hrv_weekly_avg_ms": num(pick(hrv, HRV_FIELDS["hrv_weekly_avg_ms"]), digits=0),
        "hrv_status": dig(hrv, "status"),
        "sleep_hours": num(pick(sleep, SLEEP_FIELDS["sleep_seconds"]), 1 / 3600, 2),
        "sleep_score": num(pick(sleep, SLEEP_FIELDS["sleep_score"]), digits=0),
        "readiness": num(dig(readiness, "score"), digits=0),
        "readiness_level": dig(readiness, "level"),
        "readiness_time_local": dig(readiness, "timestampLocal"),
        "morning_readiness": num(dig(morning, "score"), digits=0),
        "body_battery_high": num(pick(stats, STATS_FIELDS["body_battery_high"]), digits=0),
        "body_battery_low": num(pick(stats, STATS_FIELDS["body_battery_low"]), digits=0),
        "stress_avg": num(pick(stats, STATS_FIELDS["stress_avg"]), digits=0),
        "errors": errors,
    }


def attempt(errors, source, call, *args, **kwargs):
    """Run one read; record any error for this source but let login and rate-limit errors stop the command."""
    try:
        return call(*args, **kwargs)
    except Exception as error:  # the library raises several unrelated types
        if classify(error) in (EXIT_AUTH, EXIT_RATE):
            raise
        errors.append(f"{source}: {type(error).__name__}")
        return None


# ---------------------------------------------------------------------------
# Commands
# ---------------------------------------------------------------------------

def cmd_login(args):
    if not (sys.stdin.isatty() and sys.stdout.isatty()):
        raise Failure(EXIT_USAGE, "Run the login subcommand yourself in an interactive terminal.")
    library = load_library()
    store = tokenstore_path()
    token = store / TOKEN_FILE
    replacing = token.exists()
    if replacing and not args.replace:
        raise Failure(EXIT_AUTH, "A login already exists. Check status, or run login --replace to sign in again.")
    try:
        store.mkdir(mode=0o700, parents=True, exist_ok=True)
    except OSError as exc:
        raise Failure(EXIT_AUTH, "Cannot create the Garmin login folder. Check permissions.") from exc
    if not token_folder_writable(store):
        raise Failure(EXIT_AUTH, "This process cannot write the token folder. Check the permissions on the Garmin login folder.")
    email = input("Garmin email: ").strip()
    password = getpass.getpass("Garmin password: ")
    # Sign in into an empty staging folder: the library then always uses the credentials,
    # never an old token, and the current login stays in place until the new one is saved.
    with tempfile.TemporaryDirectory(prefix=".login-", dir=store) as staging:
        client = library.Garmin(email, password, prompt_mfa=lambda: getpass.getpass("MFA code: ").strip())
        client.login(staging)
        staged = Path(staging) / TOKEN_FILE
        if not staged.is_file() or not staged.stat().st_size:
            raise Failure(EXIT_AUTH, "Garmin login was not saved. Check token folder permissions.")
        with token_lock(store):
            os.replace(staged, token)
    return {"logged_in": True, "replaced": replacing}


def cmd_status(args):
    store = tokenstore_path()
    client = make_client(store, args.scope)
    return {
        "logged_in": True,
        "token_writable": token_folder_writable(store),
        "unit_system": client.get_unit_system(),
        "time_zone": client.get_user_timezone(),
        "today": client.today().isoformat(),
    }


def cmd_activities(args):
    days = day_range(args.start, args.end)
    client = connect(args)
    raw = client.get_activities_by_date(days[0].isoformat(), days[-1].isoformat(), None, "asc") or []
    if not isinstance(raw, list):
        raise Failure(EXIT_GARMIN, "Unexpected activities response.")
    if args.raw:
        return raw
    valid = []
    for index, item in enumerate(raw, 1):
        try:
            if not isinstance(item, dict) or not isinstance(item.get("startTimeLocal"), str):
                raise ValueError("start_time_local")
            row = normalise_activity(item)
            if iso_day(row["date"]) not in days:
                raise ValueError("date")
            if not isinstance(row["type"], str) or not row["type"].strip():
                raise ValueError("type")
            if row["duration_min"] is None:
                raise ValueError("duration_min")
        except (ValueError, Failure) as exc:
            field = "date" if isinstance(exc, Failure) else str(exc)
            print(f"garmin: excluded row {index} ({field}). Totals incomplete.", file=sys.stderr)
            continue
        valid.append(row)
    if raw and not valid:
        raise Failure(EXIT_GARMIN, "No valid activity rows. Check the source records.")
    return valid


def compact_session(ident, data):
    """Keep lap metrics and zones. Omit location, names and the raw activity."""
    laps = dig(data, "splits", "lapDTOs")
    rows = []
    for lap in laps if isinstance(laps, list) else []:
        if not isinstance(lap, dict):
            continue
        rows.append({
            "lap": lap.get("lapIndex"),
            "duration_s": num(lap.get("duration")),
            "distance_m": num(lap.get("distance")),
            "avg_hr": num(lap.get("averageHR"), digits=0),
            "avg_power": num(lap.get("averagePower"), digits=0),
            "avg_speed_m_s": num(lap.get("averageSpeed"), digits=2),
        })
    result = {"activity_id": ident, "laps": rows if isinstance(laps, list) else None,
              "errors": data["errors"]}
    for key in ("hr_zones", "power_zones"):
        zones = data[key]
        result[key] = [
            {"zone": zone.get("zoneNumber"), "seconds": num(zone.get("secsInZone"))}
            for zone in zones if isinstance(zone, dict)
        ] if isinstance(zones, list) else None
    return result


def cmd_activity(args):
    ident = activity_id(args.activity_id)
    client = connect(args)
    errors = []
    result = {
        "splits": attempt(errors, "splits",
                          client.get_activity_laps if args.compact else client.get_activity_splits, ident),
        "hr_zones": attempt(errors, "hr_zones", client.get_activity_hr_in_timezones, ident),
        "power_zones": attempt(errors, "power_zones", client.get_activity_power_in_timezones, ident),
    }
    if not args.compact:
        result["summary"] = attempt(errors, "summary", client.get_activity, ident)
    check_sources(errors, len(result))
    result["errors"] = errors
    return compact_session(ident, result) if args.compact else result


def dated_entries(errors, source, payload, key=None):
    """Reject an unexpected envelope instead of treating it as a week without data."""
    if payload is None:
        return []
    entries = payload.get(key) if key and isinstance(payload, dict) else payload
    if not isinstance(entries, list) or any(
        not isinstance(row, dict) or not isinstance(row.get("calendarDate"), str)
        or not DATE_PATTERN.fullmatch(row["calendarDate"]) for row in entries
    ):
        errors.append(f"{source}: unexpected response")
        return []
    return entries


def check_sources(errors, count):
    if len(errors) >= count:
        raise Failure(EXIT_GARMIN, "All sources failed. " + ", ".join(errors))


def cmd_recovery(args):
    days = day_range(args.start, args.end)
    client = connect(args)
    start, end = args.start, days[-1].isoformat()
    errors = []
    snapshots = dated_entries(errors, "readiness", attempt(
        errors, "readiness", client.get_training_readiness_range, start, end))
    latest = latest_readiness(snapshots)
    morning = latest_readiness(
        entry for entry in snapshots if entry.get("inputContext") == "AFTER_WAKEUP_RESET"
    )
    if len(days) == 1:
        stats = {start: attempt(errors, "stats", client.get_stats, start)}
        hrv = {start: dig(attempt(errors, "hrv", client.get_hrv_data, start), "hrvSummary")}
        sleep = {start: dig(attempt(errors, "sleep", client.get_sleep_data, start), "dailySleepDTO")}
    else:
        def collect(source, method, key=None):
            data = attempt(errors, source, method, start, end)
            return {r["calendarDate"]: r for r in dated_entries(errors, source, data, key)}

        stats = collect("stats", client.get_daily_summaries, "data")
        hrv = collect("hrv", client.get_hrv_data_range, "hrvSummaries")
        sleep = {day: sleep_record(entry) for day, entry in collect("sleep", client.get_sleep_daily).items()}
    check_fields(errors, "stats", stats.values(), STATS_FIELDS)
    check_fields(errors, "hrv", hrv.values(), HRV_FIELDS)
    check_fields(errors, "sleep", sleep.values(), SLEEP_FIELDS)
    check_sources(errors, 4)
    rows = []
    for day in days:
        iso = day.isoformat()
        rows.append(recovery_row(iso, stats.get(iso), hrv.get(iso), sleep.get(iso),
                                 latest.get(iso), morning.get(iso), list(errors)))
    return rows


def cmd_baseline(args):
    rows = cmd_recovery(args)
    result = {"start": rows[0]["date"], "end": rows[-1]["date"],
              "days": len(rows), "errors": rows[0]["errors"], "metrics": {}}
    for key in ("hrv_ms", "resting_hr", "sleep_hours", "sleep_score", "morning_readiness"):
        values = [row[key] for row in rows if row[key] is not None]
        result["metrics"][key] = {
            "days": len(values), "mean": round(mean(values), 2) if values else None,
        }
    return result


def dated_metric(data, day, nested=None):
    """Garmin may date a whole row or each sport inside it."""
    for row in data if isinstance(data, list) else [data]:
        if not isinstance(row, dict) or row.get("calendarDate", day) != day:
            continue
        value = row.get(nested) if nested else row
        if not isinstance(value, dict) or value.get("calendarDate", day) != day:
            continue
        if isinstance(data, list) and "calendarDate" not in row and "calendarDate" not in value:
            continue
        return value
    return None


def latest_vo2_max(data, source, day):
    """Newest VO2 max for one record type measured on or before day, with its date and sport."""
    best = (None, None, None)
    for row in data if isinstance(data, list) else [data]:
        record = dig(row, source)
        measured = dig(record, "calendarDate")
        if not isinstance(measured, str) or not DATE_PATTERN.fullmatch(measured) or measured > day:
            continue
        value = dig(record, "vo2MaxPreciseValue")
        value = num(value if value is not None else dig(record, "vo2MaxValue"))
        if value is not None and (best[1] is None or measured > best[1]):
            sport = dig(record, "sport")
            best = (value, measured, sport.lower() if isinstance(sport, str) and sport else None)
    return best


def compact_performance(data):
    day = data["date"]
    output = {key: data[key] for key in ("date", "mode", "errors")}
    # "generic" is Garmin's overall VO2 max. Its "sport" names the activities it comes from,
    # which is cycling on accounts without runs, so it is not reported as a running value.
    value, measured, sport = latest_vo2_max(data["max_metrics"], "generic", day)
    output.update(vo2_max=value, vo2_max_date=measured, vo2_max_sport=sport)
    value, measured, _ = latest_vo2_max(data["max_metrics"], "cycling", day)
    output.update(cycling_vo2_max=value, cycling_vo2_max_date=measured)
    predictions = data["race_predictions"]
    if data["mode"] == "latest" and isinstance(predictions, dict):
        race = predictions
    else:
        race = dated_metric(predictions, day)
    output["prediction_date"] = dig(race, "calendarDate")
    output["race_seconds"] = {
        distance: num(dig(race, field), digits=0) for distance, field in (
            ("5k", "time5K"), ("10k", "time10K"), ("half", "timeHalfMarathon"),
            ("marathon", "timeMarathon"))
    }
    return output


def cmd_performance(args):
    requested = iso_day(args.date) if args.date else None
    client = connect(args)
    day = (requested or client.today()).isoformat()
    errors = []
    predictions = (day, day, "daily") if requested else ()
    threshold = dict(latest=False, start_date=day, end_date=day) if requested else {}
    result = {
        "date": day,
        "mode": "dated" if requested else "latest",
        # The latest endpoint ignores its date, so a dated query searches back instead.
        "max_metrics": attempt(errors, "max_metrics", client.get_max_metrics_range,
                               (iso_day(day) - timedelta(days=VO2_LOOKBACK_DAYS - 1)).isoformat(), day)
        if requested else attempt(errors, "max_metrics", client.get_max_metrics_latest, day),
        "race_predictions": attempt(errors, "race_predictions", client.get_race_predictions, *predictions),
    }
    if args.compact:
        check_sources(errors, 2)
        return compact_performance(dict(result, errors=errors))
    result["training_status"] = attempt(errors, "training_status", client.get_training_status, day)
    result["lactate_threshold"] = attempt(
        errors, "lactate_threshold", client.get_lactate_threshold, **threshold)
    check_sources(errors, 4)
    result["errors"] = errors
    return result


def cmd_get(args):
    if args.method not in READ_METHODS:
        raise Failure(EXIT_USAGE, "Not an allowlisted read method. Use the methods subcommand to list them.")
    call_args = method_args(args.method, args.args)
    client = connect(args)
    try:
        if args.method == "get_functional_threshold_power_range" and len(call_args) == 3:
            return client.get_functional_threshold_power_range(*call_args[:2], sport=call_args[2])
        return getattr(client, args.method)(*call_args)
    except ValueError as exc:
        raise Failure(EXIT_USAGE, f"Invalid arguments for {args.method}.") from exc


def cmd_methods(args):
    return sorted(READ_METHODS)


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

class Parser(argparse.ArgumentParser):
    def error(self, message):
        """Say what is wrong without repeating what was typed: a value can be a secret."""
        if message.startswith("the following arguments are required"):
            detail = message  # lists argument names only
        elif "invalid choice" in message:
            detail = "unknown subcommand"
        elif message.startswith("unrecognized arguments"):
            detail = "unknown option or too many arguments"
        else:
            detail = "invalid arguments"
        raise Failure(EXIT_USAGE, f"{self.prog}: {detail}. See --help.")


def build_parser():
    parser = Parser(prog="garmin_query.py", description="Read-only Garmin Connect queries (JSON output).")
    parser.add_argument("--version", action="version", version=f"garmin-connect skill {VERSION}")
    sub = parser.add_subparsers(dest="command", required=True, parser_class=Parser)
    p = sub.add_parser("login", help="Log in interactively and save the token (run it yourself)")
    p.add_argument("--replace", action="store_true",
                   help="Sign in again and replace the saved login once the new one is saved")
    p.set_defaults(run=cmd_login)
    sub.add_parser("status", help="Check the saved login").set_defaults(run=cmd_status)
    p = sub.add_parser("activities", help="Activities between START and END")
    p.add_argument("start")
    p.add_argument("end", nargs="?")
    p.add_argument("--raw", action="store_true", help="Print Garmin's JSON instead of normalised rows")
    p.set_defaults(run=cmd_activities)
    p = sub.add_parser("activity", help="Summary, splits and zones of one activity")
    p.add_argument("activity_id")
    p.add_argument("--compact", action="store_true", help="Only metric laps and time in zones")
    p.set_defaults(run=cmd_activity)
    p = sub.add_parser("recovery", help="Daily recovery metrics between START and END")
    p.add_argument("start")
    p.add_argument("end", nargs="?")
    p.set_defaults(run=cmd_recovery)
    p = sub.add_parser("baseline", help="Recovery means and measured days over an inclusive range")
    p.add_argument("start")
    p.add_argument("end")
    p.set_defaults(run=cmd_baseline)
    p = sub.add_parser("performance", help="VO2 max, race predictions, training status, lactate threshold")
    p.add_argument("date", nargs="?")
    p.add_argument("--compact", action="store_true", help="Only VO2 max and race times in seconds")
    p.set_defaults(run=cmd_performance)
    p = sub.add_parser("get", help="Call one allowlisted read method")
    p.add_argument("method")
    p.add_argument("args", nargs="*")
    p.set_defaults(run=cmd_get)
    sub.add_parser("methods", help="List the allowlisted read methods").set_defaults(run=cmd_methods)
    return parser


def main(argv=None):
    try:
        args = build_parser().parse_args(argv)
        with contextlib.ExitStack() as args.scope:  # holds the token lock until the command ends
            result = args.run(args)
    except Failure as failure:
        print(f"garmin: {failure}", file=sys.stderr)
        return failure.code
    except KeyboardInterrupt:
        return 130
    except Exception as error:
        code = classify(error)
        if code is None:
            raise
        print(f"garmin: {type(error).__name__}", file=sys.stderr)
        return code
    # Escaping Unicode preserves text even through pipes with legacy encodings.
    json.dump(result, sys.stdout, ensure_ascii=True, default=str)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
