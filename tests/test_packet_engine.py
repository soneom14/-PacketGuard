"""Tests for the PacketGuard packet engine (stdlib unittest)."""

import os
import sys
import unittest

sys.path.insert(
    0,
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
)

from packet_engine.packet_generator import generate_packet_stream
from packet_engine.packet_analyzer import analyze_packets
from packet_engine.threat_detector import detect_threats


class TestPacketGenerator(unittest.TestCase):
    def test_normal_stream_shape(self):
        packets = generate_packet_stream(20, "normal")
        self.assertEqual(len(packets), 20)
        sequences = [p["sequence"] for p in packets]
        self.assertEqual(sequences, sorted(sequences))
        self.assertEqual(len(set(sequences)), 20)
        for packet in packets:
            for field in (
                "id", "source", "destination", "source_port",
                "destination_port", "protocol", "sequence",
                "timestamp", "size", "integrity", "status",
            ):
                self.assertIn(field, packet)
            self.assertEqual(packet["integrity"], "VALID")

    def test_loss_removes_one_packet(self):
        packets = generate_packet_stream(20, "loss")
        self.assertEqual(len(packets), 19)

    def test_duplicate_adds_one_packet(self):
        packets = generate_packet_stream(20, "duplicate")
        self.assertEqual(len(packets), 21)
        sequences = [p["sequence"] for p in packets]
        self.assertEqual(len(sequences) - len(set(sequences)), 1)

    def test_reordered_swaps_sequences(self):
        packets = generate_packet_stream(20, "reordered")
        sequences = [p["sequence"] for p in packets]
        self.assertNotEqual(sequences, sorted(sequences))
        self.assertEqual(len(set(sequences)), 20)

    def test_tampered_marks_integrity_invalid(self):
        packets = generate_packet_stream(20, "tampered")
        invalid = [p for p in packets if p["integrity"] == "INVALID"]
        self.assertEqual(len(invalid), 1)
        self.assertEqual(invalid[0]["status"], "TAMPERED")

    def test_mixed_keeps_count(self):
        # -1 loss, +1 duplicate, reorder + tamper in place
        packets = generate_packet_stream(20, "mixed")
        self.assertEqual(len(packets), 20)

    def test_unknown_scenario_is_normal(self):
        packets = generate_packet_stream(10, "bogus")
        self.assertEqual(len(packets), 10)
        self.assertTrue(all(p["integrity"] == "VALID" for p in packets))


class TestPacketAnalyzer(unittest.TestCase):
    def summary(self, scenario, count=20):
        return analyze_packets(
            generate_packet_stream(count, scenario)
        )

    def test_normal_has_no_anomalies(self):
        result = self.summary("normal")
        self.assertEqual(result["status"], "NORMAL")
        self.assertEqual(result["anomalies"], [])
        self.assertEqual(
            result["summary"],
            {"packet_loss": 0, "duplicates": 0,
             "reordered": 0, "integrity_errors": 0},
        )

    def test_detects_loss(self):
        result = self.summary("loss")
        self.assertEqual(result["summary"]["packet_loss"], 1)
        self.assertEqual(result["status"], "ANOMALY_DETECTED")

    def test_detects_duplicate(self):
        result = self.summary("duplicate")
        self.assertEqual(result["summary"]["duplicates"], 1)

    def test_detects_reordering(self):
        result = self.summary("reordered")
        self.assertEqual(result["summary"]["reordered"], 1)

    def test_detects_tampering(self):
        result = self.summary("tampered")
        self.assertEqual(result["summary"]["integrity_errors"], 1)

    def test_mixed_detects_all_four(self):
        result = self.summary("mixed")
        self.assertEqual(
            result["summary"],
            {"packet_loss": 1, "duplicates": 1,
             "reordered": 1, "integrity_errors": 1},
        )

    def test_empty_input(self):
        result = analyze_packets([])
        self.assertEqual(result["status"], "NO_DATA")
        self.assertEqual(result["total_packets"], 0)


class TestThreatDetector(unittest.TestCase):
    def threats(self, scenario, count=20):
        packets = generate_packet_stream(count, scenario)
        return detect_threats(packets, analyze_packets(packets))

    def test_tampering_is_high_risk(self):
        result = self.threats("tampered")
        types = [t["type"] for t in result["threats"]]
        self.assertIn("POSSIBLE_TAMPERING", types)
        self.assertEqual(result["risk_level"], "HIGH")
        self.assertGreaterEqual(result["risk_score"], 80)

    def test_duplicate_flags_replay(self):
        result = self.threats("duplicate")
        types = [t["type"] for t in result["threats"]]
        self.assertIn("POSSIBLE_REPLAY_ACTIVITY", types)

    def test_reordering_flags_suspicious_order(self):
        result = self.threats("reordered")
        types = [t["type"] for t in result["threats"]]
        self.assertIn("SUSPICIOUS_PACKET_ORDER", types)

    def test_clean_packets_no_threats(self):
        packets = [{
            "sequence": 1000 + i,
            "integrity": "VALID",
            "destination_port": 443,
        } for i in range(5)]
        result = detect_threats(packets, analyze_packets(packets))
        self.assertEqual(result["status"], "NO_THREATS_DETECTED")
        self.assertEqual(result["risk_level"], "LOW")
        self.assertEqual(result["risk_score"], 0)
        self.assertEqual(result["threat_count"], 0)

    def test_excessive_loss_threshold(self):
        packets = [
            {"sequence": seq, "integrity": "VALID",
             "destination_port": 443}
            for seq in (1000, 1004)  # 3 missing sequences
        ]
        result = detect_threats(packets, analyze_packets(packets))
        types = [t["type"] for t in result["threats"]]
        self.assertIn("EXCESSIVE_PACKET_LOSS", types)


if __name__ == "__main__":
    unittest.main()
