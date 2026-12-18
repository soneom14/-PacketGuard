"""Tests for the PacketGuard Flask API (stdlib unittest).

Requires Flask (see backend/requirements.txt); the whole module is
skipped when Flask is not installed.
"""

import os
import sys
import unittest

sys.path.insert(
    0,
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
)

try:
    import flask  # noqa: F401
    HAS_FLASK = True
except ImportError:
    HAS_FLASK = False


@unittest.skipUnless(HAS_FLASK, "Flask is not installed")
class TestPacketGuardAPI(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        sys.path.insert(
            0,
            os.path.join(
                os.path.dirname(
                    os.path.dirname(os.path.abspath(__file__))
                ),
                "backend",
            ),
        )
        from app import app
        cls.client = app.test_client()

    def test_health(self):
        response = self.client.get("/api/health")
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data["status"], "online")
        self.assertEqual(data["service"], "PacketGuard API")

    def test_home_page_served(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"PACKET", response.data)

    def test_frontend_pages_and_assets_served(self):
        for path in (
            "/dashboard.html",
            "/simulator.html",
            "/CSS/style.css",
            "/js/login.js",
            "/js/dashboard.js",
            "/js/simulator.js",
        ):
            response = self.client.get(path)
            self.assertEqual(response.status_code, 200, path)

    def test_simulate_each_scenario(self):
        expected = {
            "normal": (20, {"packet_loss": 0, "duplicates": 0,
                            "reordered": 0, "integrity_errors": 0}),
            "loss": (19, {"packet_loss": 1, "duplicates": 0,
                          "reordered": 0, "integrity_errors": 0}),
            "duplicate": (21, {"packet_loss": 0, "duplicates": 1,
                               "reordered": 0, "integrity_errors": 0}),
            "reordered": (20, {"packet_loss": 0, "duplicates": 0,
                               "reordered": 1, "integrity_errors": 0}),
            "tampered": (20, {"packet_loss": 0, "duplicates": 0,
                              "reordered": 0, "integrity_errors": 1}),
            "mixed": (20, {"packet_loss": 1, "duplicates": 1,
                           "reordered": 1, "integrity_errors": 1}),
        }
        for scenario, (count, summary) in expected.items():
            response = self.client.post(
                "/api/simulate",
                json={"count": 20, "scenario": scenario},
            )
            self.assertEqual(response.status_code, 200, scenario)
            data = response.get_json()
            self.assertTrue(data["success"], scenario)
            self.assertEqual(data["scenario"], scenario)
            self.assertEqual(data["count"], count, scenario)
            self.assertEqual(len(data["packets"]), count, scenario)
            self.assertEqual(
                data["analysis"]["summary"], summary, scenario
            )
            self.assertIn("threats", data)
            self.assertIn("risk_level", data["threats"])

    def test_count_is_clamped(self):
        response = self.client.post(
            "/api/simulate",
            json={"count": 10000, "scenario": "normal"},
        )
        self.assertEqual(response.get_json()["count"], 100)

        response = self.client.post(
            "/api/simulate",
            json={"count": 0, "scenario": "normal"},
        )
        self.assertEqual(response.get_json()["count"], 1)

    def test_invalid_count_falls_back(self):
        response = self.client.post(
            "/api/simulate",
            json={"count": "lots", "scenario": "normal"},
        )
        self.assertEqual(response.get_json()["count"], 20)

    def test_invalid_scenario_falls_back_to_mixed(self):
        response = self.client.post(
            "/api/simulate",
            json={"count": 20, "scenario": "bogus"},
        )
        data = response.get_json()
        self.assertEqual(data["scenario"], "mixed")
        self.assertEqual(data["analysis"]["summary"]["packet_loss"], 1)

    def test_empty_body_uses_defaults(self):
        response = self.client.post("/api/simulate", json={})
        data = response.get_json()
        self.assertTrue(data["success"])
        self.assertEqual(data["scenario"], "mixed")
        self.assertEqual(data["count"], 20)

    def test_analyze_capture_with_aliases(self):
        packets = [
            {"seq": 101, "proto": "TCP", "size": 512,
             "checksum": "OK"},
            {"seq": 102, "proto": "TCP", "size": 512,
             "checksum": "OK"},
            {"seq": 102, "proto": "TCP", "size": 512,
             "checksum": "OK"},
            {"seq": 104, "proto": "TCP", "size": 512,
             "checksum": "FAIL"},
        ]
        response = self.client.post(
            "/api/analyze", json={"packets": packets}
        )
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertTrue(data["success"])
        self.assertEqual(data["count"], 4)
        summary = data["analysis"]["summary"]
        self.assertEqual(summary["packet_loss"], 1)
        self.assertEqual(summary["duplicates"], 1)
        self.assertEqual(summary["integrity_errors"], 1)
        self.assertIn("grade", data["report"])
        threat_types = {
            t["type"] for t in data["threats"]["threats"]
        }
        self.assertIn("POSSIBLE_TAMPERING", threat_types)

    def test_analyze_detects_port_scan(self):
        packets = [
            {"sequence": 200 + i, "protocol": "TCP/%d" % port,
             "size": 64, "checksum": "SYN",
             "source": "10.0.0.9"}
            for i, port in enumerate(
                [22, 80, 443, 3389, 8080, 21]
            )
        ]
        response = self.client.post(
            "/api/analyze", json={"packets": packets}
        )
        data = response.get_json()
        threat_types = {
            t["type"] for t in data["threats"]["threats"]
        }
        self.assertIn("PORT_SCAN", threat_types)
        self.assertEqual(data["threats"]["risk_level"], "MEDIUM")

    def test_analyze_rejects_empty_and_oversized(self):
        response = self.client.post(
            "/api/analyze", json={"packets": []}
        )
        self.assertEqual(response.status_code, 400)
        self.assertFalse(response.get_json()["success"])

        response = self.client.post(
            "/api/analyze",
            json={"packets": [{"seq": i} for i in range(1001)]},
        )
        self.assertEqual(response.status_code, 400)


    def test_attack_lab_scan_detected(self):
        response = self.client.post(
            "/api/attack", json={"attack": "scan", "count": 12}
        )
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertTrue(data["success"])
        self.assertEqual(data["attack"], "scan")
        self.assertEqual(data["severity"], "HIGH")
        self.assertIn("mitigation", data)
        threat_types = {t["type"] for t in data["threats"]["threats"]}
        self.assertIn("PORT_SCAN", threat_types)

    def test_attack_lab_all_attacks_and_validation(self):
        for attack in ["tamper", "flood", "dup", "reorder"]:
            response = self.client.post(
                "/api/attack", json={"attack": attack, "count": 24}
            )
            self.assertEqual(response.status_code, 200, attack)
            data = response.get_json()
            self.assertTrue(data["success"], attack)
            self.assertGreaterEqual(data["count"], 6, attack)
        response = self.client.post(
            "/api/attack", json={"attack": "ransomware"}
        )
        self.assertEqual(response.status_code, 400)
        self.assertFalse(response.get_json()["success"])

    def test_unknown_route_is_json_404(self):
        response = self.client.get("/no-such-page.html")
        self.assertEqual(response.status_code, 404)
        self.assertFalse(response.get_json()["success"])


if __name__ == "__main__":
    unittest.main()
