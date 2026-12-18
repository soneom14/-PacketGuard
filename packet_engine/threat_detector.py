"""
PacketGuard - Threat Detector

Uses rule-based analysis to identify potentially
suspicious network behaviour from packet analysis results.
"""

from typing import Any, Dict, List


def detect_threats(
    packets: List[Dict[str, Any]],
    analysis: Dict[str, Any]
) -> Dict[str, Any]:

    threats = []

    # -------------------------------------------------
    # 1. Integrity Attack Detection
    # -------------------------------------------------

    integrity_errors = analysis.get(
        "summary", {}
    ).get("integrity_errors", 0)

    if integrity_errors > 0:
        threats.append({
            "type": "POSSIBLE_TAMPERING",
            "severity": "HIGH",
            "risk_score": 80,
            "description":
                "Packet integrity verification failed."
        })

    # -------------------------------------------------
    # 2. Duplicate Packet Detection
    # -------------------------------------------------

    duplicates = analysis.get(
        "summary", {}
    ).get("duplicates", 0)

    if duplicates > 0:
        threats.append({
            "type": "POSSIBLE_REPLAY_ACTIVITY",
            "severity": "MEDIUM",
            "risk_score": 60,
            "description":
                "Repeated packet sequence numbers may indicate replay activity."
        })

    # -------------------------------------------------
    # 3. Packet Reordering
    # -------------------------------------------------

    reordered = analysis.get(
        "summary", {}
    ).get("reordered", 0)

    if reordered > 0:
        threats.append({
            "type": "SUSPICIOUS_PACKET_ORDER",
            "severity": "MEDIUM",
            "risk_score": 50,
            "description":
                "Packets were observed outside their expected sequence."
        })

    # -------------------------------------------------
    # 4. Excessive Packet Loss
    # -------------------------------------------------

    packet_loss = analysis.get(
        "summary", {}
    ).get("packet_loss", 0)

    if packet_loss >= 3:
        threats.append({
            "type": "EXCESSIVE_PACKET_LOSS",
            "severity": "MEDIUM",
            "risk_score": 40,
            "description":
                "Multiple missing packet sequences were detected."
        })

    # -------------------------------------------------
    # 5. Suspicious Destination Ports
    # -------------------------------------------------

    suspicious_ports = {
        22,
        23,
        445,
        3389
    }

    suspicious_port_packets = []

    for packet in packets:
        destination_port = packet.get(
            "destination_port"
        )

        if destination_port in suspicious_ports:
            suspicious_port_packets.append(
                destination_port
            )

    if suspicious_port_packets:
        threats.append({
            "type": "SUSPICIOUS_PORT_ACTIVITY",
            "severity": "MEDIUM",
            "risk_score": 50,
            "description":
                "Traffic was observed on ports commonly associated with remote access or network services.",
            "ports": sorted(
                set(suspicious_port_packets)
            )
        })

    # -------------------------------------------------
    # 6. Port Scan Detection (v2)
    # -------------------------------------------------

    ports_by_source = {}
    probes_by_source = {}
    for packet in packets:
        port = packet.get("destination_port")
        if isinstance(port, int):
            source = packet.get("source", "capture")
            ports_by_source.setdefault(source, set()).add(port)
            # Scan probes are tiny (SYN-sized); normal data
            # packets touching many ports are not a scan.
            if (packet.get("size") or 0) <= 128:
                probes_by_source[source] = (
                    probes_by_source.get(source, 0) + 1
                )

    scan_ports = []
    for source, ports in ports_by_source.items():
        if len(ports) >= 5 and probes_by_source.get(source, 0) >= 5:
            scan_ports.extend(sorted(ports))

    if scan_ports:
        threats.append({
            "type": "PORT_SCAN",
            "severity": "HIGH",
            "risk_score": 75,
            "description":
                "One source probed many destination ports, "
                "consistent with reconnaissance scanning.",
            "ports": sorted(set(scan_ports))
        })

    # -------------------------------------------------
    # Overall Risk
    # -------------------------------------------------

    if not threats:
        risk_level = "LOW"
        risk_score = 0
        status = "NO_THREATS_DETECTED"

    else:
        risk_score = max(
            threat["risk_score"]
            for threat in threats
        )

        if risk_score >= 80:
            risk_level = "HIGH"
        elif risk_score >= 50:
            risk_level = "MEDIUM"
        else:
            risk_level = "LOW"

        status = "POTENTIAL_THREAT_DETECTED"

    return {
        "status": status,
        "risk_level": risk_level,
        "risk_score": risk_score,
        "threat_count": len(threats),
        "threats": threats
    }