import json
import os
import re
import sys
import threading
import unittest
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from companheiro_idosos.core import (  # noqa: E402
    analyze, chart_svg, demo_routine, parse_time, validate_routine)
from companheiro_idosos.server import make_server  # noqa: E402
from companheiro_idosos.web import I18N, PAGE  # noqa: E402

ROOT = os.path.join(os.path.dirname(__file__), "..")


class TestCore(unittest.TestCase):
    def test_demo_day(self):
        r = analyze(demo_routine())
        self.assertEqual(r["items_today"], 12)
        self.assertEqual(r["awake_hours"], 15.0)
        self.assertEqual(r["timeline"][0]["time"], "07:00")
        self.assertEqual(r["next"][0]["time"], "09:30")
        self.assertEqual(r["next"][0]["in_minutes"], 30)
        self.assertEqual(r["suggestions"], [])
        self.assertEqual(r["long_gaps"], [])
        self.assertIn("does not replace", r["disclaimer"])

    def test_deterministic(self):
        self.assertEqual(analyze(demo_routine()), analyze(demo_routine()))
        self.assertEqual(chart_svg(), chart_svg())
        self.assertIn("ARA 1150", chart_svg())

    def test_suggestions_gaps_and_crowding(self):
        routine = {"wake": "07:00", "sleep": "22:00", "items": [
            {"time": "07:00", "title": "Wake", "category": "wake"},
            {"time": "07:05", "title": "Too soon", "category": "other"},
            {"time": "13:00", "title": "Lunch", "category": "meal"},
        ]}
        r = analyze(routine)
        self.assertIn("no_social_time", r["suggestions"])
        self.assertIn("fewer_than_3_meals", r["suggestions"])
        self.assertTrue(r["long_gaps"])
        self.assertEqual(len(r["crowded"]), 1)

    def test_dosage_fields_are_rejected(self):
        for key in ("dose", "dosage", "dosagem", "prescription", "mg"):
            routine = {"items": [{"time": "08:00", "title": "Medicine",
                                  "category": "medication_reminder", key: "1"}]}
            with self.assertRaises(ValueError, msg=key):
                validate_routine(routine)

    def test_validation_errors(self):
        with self.assertRaises(ValueError):
            analyze({"items": []})
        with self.assertRaises(ValueError):
            analyze({"items": [{"time": "25:00", "title": "X"}]})
        with self.assertRaises(ValueError):
            analyze({"items": [{"time": "08:00", "title": "X", "category": "nope"}]})
        with self.assertRaises(ValueError):
            analyze({"wake": "22:00", "sleep": "07:00",
                     "items": [{"time": "08:00", "title": "X"}]})
        with self.assertRaises(ValueError):
            parse_time("8am")
        with self.assertRaises(ValueError):
            analyze(demo_routine(), day="xyz")

    def test_weekday_filter_and_next(self):
        routine = {"items": [
            {"time": "08:00", "title": "Weekday only", "category": "other",
             "days": ["mon", "tue", "wed", "thu", "fri"]},
            {"time": "10:00", "title": "Every day", "category": "social"},
        ]}
        self.assertEqual(analyze(routine, day="sat")["items_today"], 1)
        self.assertEqual(analyze(routine, day="mon", now="11:00")["next"], [])


class TestTrilingual(unittest.TestCase):
    def test_dictionary_key_parity(self):
        en = set(I18N["en"])
        self.assertEqual(set(I18N["pt"]), en)
        self.assertEqual(set(I18N["es"]), en)
        for lang in ("en", "pt", "es"):
            for key, value in I18N[lang].items():
                self.assertTrue(value.strip(), f"{lang}.{key}")

    def test_page_embeds_i18n_selector_and_storage(self):
        m = re.search(r'<script id="i18n-data" type="application/json">(.*?)</script>',
                      PAGE, re.S)
        self.assertIsNotNone(m)
        data = json.loads(m.group(1))
        self.assertEqual(sorted(data), ["en", "es", "pt"])
        self.assertEqual(set(data["pt"]), set(data["en"]))
        self.assertEqual(set(data["es"]), set(data["en"]))
        for needle in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                       'localStorage.getItem("ara1150-lang") || "en"',
                       'localStorage.setItem("ara1150-lang"',
                       '<html lang="en">'):
            self.assertIn(needle, PAGE)
        self.assertIsNone(re.search(r"https?://(?!127\.0\.0\.1)", PAGE))

    def test_readmes_link_each_other(self):
        files = ["README.md", "README.pt-BR.md", "README.es.md"]
        for name in files:
            with open(os.path.join(ROOT, name), encoding="utf-8") as fh:
                text = fh.read()
            head = text[:1200]
            for other in files:
                if other != name:
                    self.assertIn(other, head, f"{name} must link {other} at top")
            self.assertIn("assets/demo.gif", text)
            self.assertIn("127.0.0.1:11500", text)


class TestServerAndExample(unittest.TestCase):
    def test_http_endpoints(self):
        server = make_server(0)
        port = server.server_address[1]
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            base = f"http://127.0.0.1:{port}"
            with urllib.request.urlopen(base + "/api/health") as resp:
                self.assertEqual(json.load(resp),
                                 {"ok": True, "agente": "ara1150", "porta": 11500})
            with urllib.request.urlopen(base + "/api/demo") as resp:
                self.assertEqual(json.load(resp)["items_today"], 12)
            req = urllib.request.Request(
                base + "/api/plan", method="POST",
                data=json.dumps(demo_routine()).encode(),
                headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req) as resp:
                self.assertEqual(json.load(resp)["name"], demo_routine()["name"])
            with urllib.request.urlopen(base + "/") as resp:
                self.assertIn("ARA 1150", resp.read().decode())
        finally:
            server.shutdown()
            server.server_close()

    def test_example_file_matches_demo(self):
        with open(os.path.join(ROOT, "exemplo/rotina.json"), encoding="utf-8") as fh:
            example = json.load(fh)
        self.assertEqual(analyze(example), analyze(demo_routine()))


if __name__ == "__main__":
    unittest.main()
