"""Exercise the installed Garmin implementation with synthetic transport responses."""
import inspect
import unittest
from unittest.mock import patch

from test_garmin_query import ACTIVITY, gq, run

try:
    import garminconnect
except ModuleNotFoundError as exc:
    if exc.name != "garminconnect":
        raise
    garminconnect = None


@unittest.skipUnless(garminconnect, "install the skill requirements for API contract tests")
class GarminContractTest(unittest.TestCase):
    def setUp(self):
        self.client = garminconnect.Garmin()
        self.client.display_name = "fake-account"
        self.transport = patch.object(self.client, "connectapi").start()
        self.addCleanup(patch.stopall)

    def test_allowed_signatures_bind(self):
        self.assertEqual(set(gq.GET_ARGS), gq.READ_METHODS)
        for name, spec in gq.GET_ARGS.items():
            with self.subTest(method=name):
                method = getattr(self.client, name)
                sig = inspect.signature(method)
                args = spec.split()
                sig.bind(*[arg for arg in args if not arg.endswith("?")])
                if name == "get_functional_threshold_power_range":
                    sig.bind(*args[:2], sport="CYCLING")
                else:
                    sig.bind(*args)

    def test_week_uses_four_requests(self):
        day = "2026-04-07"
        self.transport.side_effect = [
            [{"calendarDate": day, "inputContext": "AFTER_WAKEUP_RESET", "score": 69}],
            {"data": [{"calendarDate": day, "restingHeartRate": 48}]},
            {"hrvSummaries": [{"calendarDate": day, "lastNightAvg": 60}]},
            {"individualStats": [{"calendarDate": day, "overallSleepScore": 82,
                                  "sleepTimeSeconds": 27000}]},
        ]
        code, rows, _ = run(["recovery", day, "2026-04-13"], self.client)
        self.assertEqual((code, len(rows), self.transport.call_count), (0, 7, 4))
        self.assertEqual([rows[0][key] for key in ("resting_hr", "hrv_ms", "morning_readiness",
                                                   "sleep_score", "sleep_hours")], [48, 60, 69, 82, 7.5])
        self.assertIsNone(rows[1]["sleep_hours"])

    def test_history_does_not_use_latest(self):
        self.transport.return_value = []
        day = "2026-04-07"
        self.assertEqual(run(["performance", day], self.client)[0], 0)
        urls = [call.args[0] for call in self.transport.call_args_list]
        self.assertEqual(len(urls), 6)
        self.assertTrue(all("/latest" not in url for url in urls), urls)
        for call in self.transport.call_args_list:
            if "racepredictions" in call.args[0]:
                self.assertEqual(call.kwargs["params"], {"fromCalendarDate": day, "toCalendarDate": day})
            else:
                self.assertIn(day, call.args[0])

    def test_compact_performance_rejects_wrong_date(self):
        day = "2026-04-07"
        self.transport.side_effect = [
            [{"calendarDate": day, "generic": {"vo2MaxPrecise": 52.3}}],
            [{"calendarDate": "2026-04-09", "time5K": 998}, {"calendarDate": day, "time5K": 1090}],
        ]
        _, result, _ = run(["performance", day, "--compact"], self.client)
        self.assertEqual(result["running_vo2_max"], 52.3)
        self.assertIsNone(result["cycling_vo2_max"])
        self.assertEqual(result["race_seconds"]["5k"], 1090)

    def test_compact_laps_omit_unneeded_data(self):
        self.transport.side_effect = [
            {"lapDTOs": [{"duration": 120, "distance": 400, "startLatitude": 99}]},
            [{"zoneNumber": 1, "secsInZone": 40}], [],
        ]
        _, result, _ = run(["activity", "111", "--compact"], self.client)
        self.assertEqual(result["laps"][0]["distance_m"], 400)
        self.assertNotIn("startLatitude", result["laps"][0])
        self.assertEqual(result["hr_zones"][0], {"zone": 1, "seconds": 40})

    def test_ftp_sport(self):
        self.transport.return_value = []
        cmd = "get get_functional_threshold_power_range 2026-04-01 2026-04-07 CYCLING"
        self.assertEqual(run(cmd.split(), self.client)[0], 0)
        self.assertEqual(self.transport.call_args.kwargs["params"]["sport"], "CYCLING")

    def test_paged_activity_query(self):
        self.transport.side_effect = [[ACTIVITY], []]
        code, rows, _ = run(["activities", "2026-04-07"], self.client)
        self.assertEqual((code, len(rows), self.transport.call_count), (0, 1, 2))
        self.assertEqual(rows[0]["duration_min"], 30)
