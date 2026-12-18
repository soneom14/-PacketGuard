from flask import Flask, jsonify, send_from_directory, request

import os
import sys


# ============================================================
# PROJECT PATHS
# ============================================================

# Get the root PacketGuard directory
BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

# Frontend directory
FRONTEND_DIR = os.path.join(
    BASE_DIR,
    "frontend"
)


# ============================================================
# PYTHON IMPORT PATH
# ============================================================

# Add project root to Python module search path
if BASE_DIR not in sys.path:

    sys.path.insert(
        0,
        BASE_DIR
    )


# ============================================================
# PACKET ENGINE IMPORTS
# ============================================================

from packet_engine.packet_generator import (
    generate_packet_stream
)

from packet_engine.packet_analyzer import (
    analyze_packets
)

from packet_engine.threat_detector import (
    detect_threats
)


# ============================================================
# FLASK APPLICATION
# ============================================================

app = Flask(
    __name__,
    static_folder=FRONTEND_DIR,
    static_url_path=""
)


# ============================================================
# HOME PAGE
# ============================================================

@app.route("/")
def home():

    return send_from_directory(
        FRONTEND_DIR,
        "index.html"
    )


# ============================================================
# FRONTEND FILES
# ============================================================

@app.route("/<path:filename>")
def frontend_files(filename):

    return send_from_directory(
        FRONTEND_DIR,
        filename
    )


# ============================================================
# API HEALTH CHECK
# ============================================================

@app.route(
    "/api/health",
    methods=["GET"]
)
def health():

    return jsonify({

        "status": "online",

        "service": "PacketGuard API",

        "engine": "Python Packet Engine",

        "analyzer": "ONLINE",

        "threat_detector": "ONLINE"

    })


# ============================================================
# PACKET SIMULATION API
# ============================================================

@app.route(
    "/api/simulate",
    methods=["POST"]
)
def simulate_packets():

    # --------------------------------------------------------
    # Get JSON sent by frontend
    # --------------------------------------------------------

    data = request.get_json(
        silent=True
    ) or {}


    # --------------------------------------------------------
    # Get requested packet count
    # --------------------------------------------------------

    count = data.get(
        "count",
        20
    )


    # --------------------------------------------------------
    # Make sure count is an integer
    # --------------------------------------------------------

    try:

        count = int(count)

    except (
        TypeError,
        ValueError
    ):

        count = 20


    # --------------------------------------------------------
    # Security / resource limit
    #
    # Minimum = 1 packet
    # Maximum = 100 packets
    # --------------------------------------------------------

    count = max(
        1,
        min(count, 100)
    )


    # --------------------------------------------------------
    # Get requested simulation scenario
    # --------------------------------------------------------

    scenario = data.get(
        "scenario",
        "mixed"
    )


    # --------------------------------------------------------
    # Allowed packet scenarios
    # --------------------------------------------------------

    allowed_scenarios = {

        "normal",

        "loss",

        "duplicate",

        "reordered",

        "tampered",

        "mixed"

    }


    # --------------------------------------------------------
    # Validate scenario
    # --------------------------------------------------------

    if scenario not in allowed_scenarios:

        scenario = "mixed"


    # ========================================================
    # 1. GENERATE SIMULATED PACKETS
    # ========================================================

    packets = generate_packet_stream(
        count,
        scenario
    )


    # ========================================================
    # 2. ANALYSE PACKETS
    # ========================================================

    analysis = analyze_packets(
        packets
    )


    # ========================================================
    # 3. DETECT POTENTIAL THREATS
    # ========================================================

    threats = detect_threats(
        packets,
        analysis
    )


    # ========================================================
    # 4. RETURN COMPLETE ANALYSIS
    # ========================================================

    return jsonify({

        "success": True,

        "count": len(packets),

        "scenario": scenario,

        "packets": packets,

        "analysis": analysis,

        "threats": threats

    })


# ============================================================
# PACKET CAPTURE ANALYSIS API (v2)
# ============================================================

def _as_int(value):
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def normalize_packet(raw, index):
    """Accept demo/PCAP-export field aliases; return engine packet."""
    if not isinstance(raw, dict):
        return None
    sequence = _as_int(
        raw.get("sequence", raw.get("seq", raw.get("sequence_number")))
    )
    protocol = str(raw.get("protocol", raw.get("proto", "TCP"))).upper()
    destination_port = _as_int(
        raw.get(
            "destination_port",
            raw.get("dst_port", raw.get("port")),
        )
    )
    # Demo streams encode scans as e.g. "TCP/3389".
    if "/" in protocol:
        protocol, _, port_text = protocol.partition("/")
        if destination_port is None:
            destination_port = _as_int(port_text)
    integrity = raw.get(
        "integrity",
        raw.get("checksum", raw.get("status", "VALID")),
    )
    integrity = str(integrity).upper()
    if integrity in ("OK", "VALID", "PASS", "PASSED", "TRUE"):
        integrity = "VALID"
    elif integrity in ("SYN", "NORMAL"):
        integrity = "VALID"
    else:
        integrity = "INVALID"
    return {
        "id": _as_int(raw.get("id")) or index + 1,
        "source": raw.get("source", raw.get("src", "capture")),
        "destination": raw.get(
            "destination", raw.get("dst", "capture")
        ),
        "source_port": _as_int(raw.get("source_port")),
        "destination_port": destination_port,
        "protocol": protocol or "TCP",
        "sequence": sequence,
        "timestamp": raw.get("timestamp", raw.get("time")),
        "size": _as_int(raw.get("size", raw.get("length"))) or 0,
        "integrity": integrity,
        "status": "NORMAL" if integrity == "VALID" else "ANOMALY",
    }


@app.route(
    "/api/analyze",
    methods=["POST"]
)
def analyze_capture():
    data = request.get_json(
        silent=True
    ) or {}
    raw_packets = data.get("packets")

    if not isinstance(raw_packets, list) or not raw_packets:
        return jsonify({
            "success": False,
            "error": "Provide a non-empty 'packets' list.",
        }), 400

    if len(raw_packets) > 1000:
        return jsonify({
            "success": False,
            "error": "Capture too large: maximum 1000 packets.",
        }), 400

    packets = []
    for index, raw in enumerate(raw_packets):
        packet = normalize_packet(raw, index)
        if packet is not None:
            packets.append(packet)

    if not packets:
        return jsonify({
            "success": False,
            "error": "No valid packet objects found.",
        }), 400

    analysis = analyze_packets(packets)
    threats = detect_threats(packets, analysis)
    summary = analysis["summary"]
    findings = sum(summary.values()) + (
        1 if any(
            t["type"] == "PORT_SCAN"
            for t in threats["threats"]
        ) else 0
    )
    score = max(0, 100 - findings * 18 - threats["risk_score"] // 5)
    grade = (
        "A" if score >= 90 else
        "B" if score >= 75 else
        "C" if score >= 60 else
        "D" if score >= 45 else "F"
    )

    return jsonify({
        "success": True,
        "count": len(packets),
        "packets": packets,
        "analysis": analysis,
        "threats": threats,
        "report": {
            "score": score,
            "grade": grade,
            "findings": findings,
            "risk_level": threats["risk_level"],
        },
    })



# ============================================================
# LIVE ATTACK LAB API (v3)
# ============================================================

ATTACK_SCENARIOS = {
    "scan": {
        "label": "Port Scan", "severity": "HIGH",
        "description": "One source probing many ports - reconnaissance.",
        "mitigation": "Block source IP at firewall",
        "stream_scenario": None,
    },
    "tamper": {
        "label": "Packet Tampering", "severity": "HIGH",
        "description": "Checksum failures - payload modified in transit.",
        "mitigation": "Drop modified packets and enforce TLS",
        "stream_scenario": "tampered",
    },
    "flood": {
        "label": "Flood / DoS Burst", "severity": "HIGH",
        "description": "Traffic volume spike saturating the link.",
        "mitigation": "Rate-limit and upstream filtering",
        "stream_scenario": "normal",
    },
    "dup": {
        "label": "Duplicate / Replay", "severity": "MEDIUM",
        "description": "Repeated sequences - replay or retransmission storm.",
        "mitigation": "Enable replay protection / deduplication",
        "stream_scenario": "duplicate",
    },
    "reorder": {
        "label": "Reordering Storm", "severity": "MEDIUM",
        "description": "Sequences arriving out of order.",
        "mitigation": "Buffer and re-sequence at receiver",
        "stream_scenario": "reordered",
    },
}


@app.route("/api/attack", methods=["POST"])
def simulate_attack():
    """Generate an attack stream for the Live Attack Lab + detection."""
    data = request.get_json(silent=True) or {}
    attack = str(data.get("attack", "scan")).lower()
    if attack not in ATTACK_SCENARIOS:
        return jsonify({
            "success": False,
            "error": "Unknown attack. Choose one of: "
                     + ", ".join(sorted(ATTACK_SCENARIOS)),
        }), 400
    try:
        count = int(data.get("count", 24))
    except (TypeError, ValueError):
        count = 24
    count = max(6, min(count, 100))
    spec = ATTACK_SCENARIOS[attack]

    if attack == "scan":
        ports = [22, 80, 443, 3389, 8080, 21, 25, 53, 23, 445, 3306, 5900]
        packets = [{
            "id": i + 1, "source": "10.0.0.9", "destination": "192.168.1.10",
            "source_port": 40000 + i, "destination_port": port,
            "protocol": "TCP", "sequence": 500 + i, "size": 64,
            "integrity": "VALID", "status": "ANOMALY",
        } for i, port in enumerate(ports[:max(6, min(count, len(ports)))])]
    elif attack == "flood":
        packets = generate_packet_stream(count, "normal")
        for packet in packets:
            packet["source"] = "203.0.113.66"
            packet["status"] = "ANOMALY"
    else:
        packets = generate_packet_stream(count, spec["stream_scenario"])

    analysis = analyze_packets(packets)
    threats = detect_threats(packets, analysis)
    return jsonify({
        "success": True,
        "attack": attack,
        "label": spec["label"],
        "severity": spec["severity"],
        "description": spec["description"],
        "mitigation": spec["mitigation"],
        "count": len(packets),
        "packets": packets,
        "analysis": analysis,
        "threats": threats,
    })


# ============================================================
# SERVER ERROR HANDLER
# ============================================================

@app.errorhandler(404)
def page_not_found(error):

    return jsonify({

        "success": False,

        "error": "Resource not found"

    }), 404


# ============================================================
# SERVER ERROR HANDLER - INTERNAL ERROR
# ============================================================

@app.errorhandler(500)
def internal_server_error(error):

    return jsonify({

        "success": False,

        "error": "Internal server error"

    }), 500


# ============================================================
# START APPLICATION
# ============================================================

if __name__ == "__main__":

    print()

    print("=" * 60)

    print(
        "        PACKETGUARD SECURITY LAB"
    )

    print("=" * 60)

    print()

    print(
        "Server: http://127.0.0.1:5000"
    )

    print(
        "Health: http://127.0.0.1:5000/api/health"
    )

    print(
        "API:    POST /api/simulate"
    )

    print()

    print(
        "Python Packet Engine: ONLINE"
    )

    print(
        "Packet Analyzer:      ONLINE"
    )

    print(
        "Threat Detector:      ONLINE"
    )

    print()

    print("=" * 60)

    print()


    app.run(
        host=os.environ.get(
            "PACKETGUARD_HOST",
            "127.0.0.1"
        ),
        port=int(
            os.environ.get(
                "PACKETGUARD_PORT",
                "5000"
            )
        ),
        debug=os.environ.get(
            "PACKETGUARD_DEBUG",
            ""
        ).lower() in ("1", "true", "yes")
    )