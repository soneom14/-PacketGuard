<p align="center"><img src="assets/banner.svg" alt="PacketGuard — India's Affordable Cyber-Range for Colleges" width="100%"></p>

<p align="center">

# 🛡️ PacketGuard

### India's Affordable Cyber-Range for Colleges
### भारत के कॉलेजों के लिए किफायती साइबर-रेंज

**Learn the Traffic • Detect the Anomaly • Defend the Network**

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Play%20Now-22c55e?style=for-the-badge)](https://soneom14.github.io/-PacketGuard/)
[![Tests](https://img.shields.io/badge/Tests-33%2F33%20passing-brightgreen?style=for-the-badge)](#-testing)
[![SciX](https://img.shields.io/badge/SciX%20India%20Hackathon-Prototype%20Round-blueviolet?style=for-the-badge)](#-changelog)
[![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)
[![Hindi English](https://img.shields.io/badge/Hindi%20%2F%20English-हिंदी%20%7C%20EN-orange?style=for-the-badge)](#-packetguard-v3--hackathon-winner-edition)

### ▶️ [**Play the Live Demo — no install, 30 seconds**](https://soneom14.github.io/-PacketGuard/)

</p>

> **Live Demo vs Full Version:** The [live demo](https://soneom14.github.io/-PacketGuard/) is **PacketGuard v3 (Hackathon Winner Edition)** — a standalone static JavaScript port of the packet engine with local profiles, real class mode, Live Attack Lab, impact dashboard, Hindi/English toggle, QR join, offline PWA, the full game, Teacher Console, PCAP Lab, AI Mentor, certificates, CTF Event mode and pricing, playable instantly with no install. The full version in this repo runs the Flask backend + Python packet engine locally (see [Installation](#-installation)), where streams are generated and analysed server-side via `/api/simulate`, `/api/analyze` and `/api/attack`.

---

# ⚡ Quick Start (30 seconds)

1. **Open the live demo:** https://soneom14.github.io/-PacketGuard/ — works on phone, shared college PCs, and offline after first load (PWA).
2. **New here?** Follow the **❓ How to use** guided tutorial (7 steps, Hindi/English) or press **▶ Play gameplay tutorial** for a 1-minute video walkthrough — profile → mission → Live Attack Lab → teacher class → PCAP Lab → certificate.
3. **Create a profile** (student or teacher), play Mission 01, then launch an attack in the **Live Attack Lab** and mitigate it.
4. **Teachers:** create a class, share the join code / QR, watch real student progress in the Teacher Console, export marks CSV.

**Run the full version locally:**

```bash
git clone https://github.com/soneom14/-PacketGuard.git
cd -- -PacketGuard
python3 -m venv venv && source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r backend/requirements.txt
python backend/app.py   # → http://127.0.0.1:5000
```

---

# 🏆 Why PacketGuard?

Global cyber ranges bill in USD, assume personal laptops and fast internet, and give teachers no class analytics. PacketGuard is built for Indian college labs: shared PCs, flaky Wi-Fi, Hindi-speaking students, rupee budgets.

|  | TryHackMe | Hack The Box | **PacketGuard** |
| --- | --- | --- | --- |
| Price / student / month | ~₹1,100 | ~₹1,400 | **₹149** |
| Billing | USD | USD | **INR** |
| Hindi interface | ❌ | ❌ | **✅ हिंदी / English** |
| Offline / low-infra labs | ❌ | ❌ | **✅ PWA, shared-PC profiles** |
| Teacher console + marks export | Limited | Limited | **✅ join codes, CSV** |
| PCAP analysis lab | Partial | Partial | **✅ upload + graded report** |
| Campus CTF event | Managed, $$$ | Managed, $$$ | **₹4,999 / day** |

*Competitor prices approximate, Dec 2026, India-focused comparisons. One department of 300 students on PacketGuard College ≈ **₹4.47 lakh / academic year** (300 × ₹149 × 10 months).*

---

# 👀 Inside PacketGuard

> Labelled UI illustrations of the live v3 product (not screenshots) — [open the real thing](https://soneom14.github.io/-PacketGuard/).

<p align="center">
<img src="assets/attack-lab.svg" alt="Live Attack Lab UI illustration" width="32%">
<img src="assets/teacher-console.svg" alt="Teacher Console UI illustration" width="32%">
<img src="assets/impact-dashboard.svg" alt="Impact Dashboard UI illustration" width="32%">
</p>

**Live Attack Lab** — inject port scans, floods and tampering into an animated packet stream, watch detection alerts fire, mitigate against the clock. **Teacher Console** — real classes via join codes, real progress, marks CSV. **Impact Dashboard** — first-vs-latest accuracy and skill mastery: measurable learning evidence.

---

# 📌 Table of Contents

- [Project Overview](#-project-overview)
- [Problem Statement](#-problem-statement)
- [Proposed Solution](#-proposed-solution)
- [Key Features](#-key-features)
- [PacketGuard v3 — Hackathon Winner Edition](#-packetguard-v3--hackathon-winner-edition)
- [PacketGuard v2 — Cyber-Range for Colleges](#-packetguard-v2--cyber-range-for-colleges)
- [Why PacketGuard?](#-why-packetguard)
- [Pricing](#-pricing)
- [Changelog](#-changelog)
- [Honest Limitations](#-honest-limitations)
- [Free Pilot for Colleges](#-free-pilot-for-colleges)
- [System Architecture](#️-system-architecture)
- [Packet Engine](#-packet-engine)
- [Anomaly & Threat Detection](#-anomaly--threat-detection)
- [Mission System](#-mission-system)
- [API Endpoints](#-api-endpoints)
- [Installation](#-installation)
- [Running the Project](#️-running-the-project)
- [How to Play](#-how-to-play)
- [Project Structure](#-project-structure)
- [Technology Stack](#️-technology-stack)
- [Testing](#-testing)
- [Configuration](#-configuration)
- [Roadmap & Future Scope](#️-roadmap--future-scope)
- [Security & Ethical Use](#-security--ethical-use)
- [Author](#-author)
- [License](#-license)

---

# 🚀 Project Overview

**PacketGuard** is a gamified cybersecurity and network packet analysis platform designed to help beginners understand computer networking and cybersecurity concepts through practical simulation.

Traditional cybersecurity education often depends heavily on theoretical concepts. Beginners may understand the definitions of packets, protocols, sequence numbers, anomalies, and threats but struggle when they need to analyse network traffic and identify abnormal behaviour.

PacketGuard addresses this problem by providing a controlled virtual network environment where users can:

1. Learn networking concepts.
2. Generate simulated network packets.
3. Observe packet behaviour.
4. Analyse packet metadata.
5. Detect abnormal traffic.
6. Identify packet loss.
7. Identify duplicate packets.
8. Identify packet reordering.
9. Detect possible packet tampering.
10. Analyse suspicious behaviour.
11. Classify potential threats.
12. Respond to cybersecurity challenges.
13. Earn XP and scores.
14. Progress through cybersecurity missions.

The project combines **Computer Networks, Cybersecurity, Algorithms, Software Engineering, rule-based threat detection, Software Simulation and Gamification** into a single educational platform.

---

# ❗ Problem Statement

Beginners often find cybersecurity and network packet analysis difficult to understand through theory alone.

Professional network analysis tools provide powerful capabilities, but their interfaces and large amount of technical information can be difficult for students who are new to networking and cybersecurity.

Therefore, there is a need for a:

> **Beginner-friendly, interactive and gamified cybersecurity simulation platform that teaches packet analysis and threat detection through practical learning.**

---

# 💡 Proposed Solution

PacketGuard provides a controlled cybersecurity laboratory where network traffic can be simulated and analysed without interacting with real external networks.

The platform follows the learning cycle:

```text
LEARN
   ↓
SIMULATE
   ↓
OBSERVE
   ↓
ANALYSE
   ↓
DETECT
   ↓
CLASSIFY
   ↓
RESPOND
   ↓
GET FEEDBACK
   ↓
EARN XP
   ↓
LEVEL UP
```

A Python packet engine generates realistic simulated traffic (source/destination IPs, ports, TCP/UDP, sequence numbers, packet sizes, integrity flags) and can inject four classic network anomalies — **packet loss, duplicate packets, packet reordering, and packet tampering** — either individually or combined in a "mixed" scenario. A packet analyzer inspects sequence numbers and integrity flags to detect those anomalies, and a rule-based threat detector translates the analysis into security findings with severity and risk scores (for example, an integrity failure becomes a possible tampering attack, and duplicate sequence numbers become possible replay activity).

On top of the engine sits a gamified frontend: a login screen, a security dashboard with live analytics (XP, level, rank, mission completion, mission accuracy), and a simulator with **six investigation missions** that unlock one after another. Each mission generates fresh traffic from the backend, asks the player to identify what happened, awards XP for correct answers, and tracks answer accuracy across all missions. Progress is stored in the browser's `localStorage`, so it survives page reloads.

Everything runs locally with a single Flask server — no database, no external services, and no real network traffic is ever captured or sent.

---

# ✨ Key Features

- **Simulated packet generation** — realistic packet metadata with sequential sequence numbers starting at 1000.
- **Four anomaly injectors** — packet loss, duplicates, reordering, and tampering, plus a combined `mixed` scenario.
- **Packet analyzer** — detects missing sequences (loss), repeated sequences (duplicates), out-of-order sequences (reordering), and integrity failures.
- **Rule-based threat detector** — maps anomalies to threats (`POSSIBLE_TAMPERING`, `POSSIBLE_REPLAY_ACTIVITY`, `SUSPICIOUS_PACKET_ORDER`, `EXCESSIVE_PACKET_LOSS`, `SUSPICIOUS_PORT_ACTIVITY`) with severity, risk score, and overall risk level.
- **Six gamified missions** — progressive investigations that unlock in sequence, from a first traffic identification to a final mixed-anomaly challenge worth 100 XP.
- **XP, levels & ranks** — Recruit → Analyst → Defender → Threat Hunter → Security Specialist.
- **Mission accuracy tracking** — every answer (right or wrong, across all six missions) is recorded and shown on the dashboard.
- **Security dashboard** — profile, level progress, completion rate, mission accuracy, investigations, and anomalies detected, all read from saved progress.
- **REST API** — `GET /api/health` and `POST /api/simulate` with input validation and count clamping (1–100 packets).
- **Automated tests** — 33 stdlib `unittest` tests covering the generator, analyzer, threat detector, and API.
- **Zero-build frontend** — plain HTML/CSS/JavaScript served directly by Flask.

---

# 🏆 PacketGuard v3 — Hackathon Winner Edition

Built for the **SciX India Hackathon** prototype round: PacketGuard v3 turns the demo into evidence. Everything is live at [soneom14.github.io/-PacketGuard](https://soneom14.github.io/-PacketGuard/).

- **👤 Local profiles** — student/teacher profiles with optional PIN (hashed, for shared college PCs), profile switcher, and persistent XP / accuracy / missions per profile. Honest by design: profiles are **saved on this device only** — no fake cloud claims, no personal data leaves the browser.
- **🎓 Real class mode** — a teacher creates a class and gets a join code; students join with the code and the Teacher Console shows **real joined students and their real progress**, with real marks CSV export. The seeded 30-student class remains available as a clearly-labelled demo toggle.
- **⚡ Live Attack Lab** — an animated real-time packet stream. Inject **port scan, tampering, flood/DoS, duplicate/replay or reordering** attacks, watch the detector fire severity alerts, and mitigate fast — response time is the score. Mirrored server-side as `POST /api/attack`.
- **📈 Impact dashboard** — first-vs-latest accuracy, per-skill mastery bars, full attempt timeline, and an exportable impact report (CSV / print-to-PDF): measurable learning evidence for teachers and panels.
- **🇮🇳 Hindi / English toggle** — main UI in English or हिंदी, persisted per device. Built for Bharat's colleges, not just metros.
- **📱 QR join + offline PWA** — scan-to-open QR in the Teacher Console, installable app manifest and a service worker that caches the app shell, so PacketGuard keeps working on flaky college Wi-Fi after first load.
- **❓ How to use tutorial + ▶ gameplay video** — a first-visit guided tour (7 steps, skippable, Hindi/English, reopen anytime via the ❓ button), a "How to use PacketGuard in 2 minutes" step section, and an embedded **1-minute gameplay tutorial video** showing real play: profile → mission → Attack Lab mitigation → teacher join code → PCAP report → certificate.
- **✨ Polish** — landing hero, animations, mobile-responsive layout.
- **✅ 33 automated tests** — including new `/api/attack` coverage (scan detection, all five attacks, validation).


---

# 🚀 PacketGuard v2 — Cyber-Range for Colleges

PacketGuard v2 reframes the project from a student game into **India's affordable cyber-range for colleges**: gamified SOC training students actually finish, plus the analytics teachers actually need. Everything below is playable right now in the [live demo](https://soneom14.github.io/-PacketGuard/) — no install, works on college Wi-Fi and shared PCs.

- **👩‍🏫 Teacher Console** — class leaderboard, per-student drill-down (XP, level, missions, accuracy, AI mentor note), mission-set assignments that appear on the student dashboard, and one-click **marks CSV export** for lab records. The demo ships with a clearly-labelled seeded demo class of 30 students.
- **🔬 PCAP Investigation Lab** — upload a real `.pcap` capture (parsed client-side: global header, packet records, Ethernet/IPv4/TCP/UDP headers, ports, sequence numbers, SYN flags) or a `.txt`/`.csv` packet export, or use built-in sample captures. The analyser flags **packet loss, duplicates, reordering, tampering and port scans** and produces a graded report (health score, grade A–F, risk level). Nothing leaves the browser. The same analysis is available server-side via `POST /api/analyze`.
- **🤖 AI Mentor** — a rule-based tutor (no external API) that explains the reasoning after every answer, gives targeted hints on wrong answers, **adapts difficulty to your accuracy** (Guided / Standard / Hard stream lengths), and generates **unlimited practice missions** beyond the 6 story missions — including clean-traffic rounds that teach when *not* to alert.
- **🎓 Certificates** — completing all 6 missions generates a downloadable PNG certificate (canvas-rendered) with name, XP, level, accuracy, date and a verification code, plus a LinkedIn share link.
- **🏴 CTF Event Mode** — host a timed campus CTF in one click: join code, 5 timed challenges with speed bonuses, live leaderboard, and scoreboard CSV export for prizes/lab marks. (Demo participants are simulated and labelled as such.)
- **Port-scan detection** added to the threat detector (`PORT_SCAN`, HIGH severity) in both the JS demo and the Python engine.

---

# 💰 Pricing

Global platforms bill in USD at roughly ₹1,100–1,400 per student per month, and managed college CTF events start around $2,750–$5,000 a day. PacketGuard is priced for Indian lab budgets, in rupees:

| Plan | Price | Includes |
| --- | --- | --- |
| 🎓 Student | **Free** | 6 story missions, unlimited AI practice, PCAP Lab samples, certificate |
| 🏫 College | **₹149 / student / month** | Teacher Console, assignments, marks export, PCAP Lab for lab periods, verifiable certificates, INR billing |
| 🏴 CTF Event | **₹4,999 / event day** | Host mode, join codes, timed challenges, live leaderboard, scoreboard export (up to 500 participants) |

One department of 300 students on the College plan ≈ **₹4.47 lakh/year** (300 × ₹149 × 10 months) — at a price a lab budget can actually approve.

---

# 🏗️ System Architecture

<p align="center"><img src="assets/architecture.svg" alt="PacketGuard architecture diagram" width="90%"></p>

```text
┌─────────────────────────────────────────────────────────────┐
│                        Browser (UI)                          │
│                                                              │
│  index.html ──► dashboard.html ──► simulator.html            │
│  (login)        (analytics)        (missions + packet table) │
│       │              │                     │                 │
│  js/login.js    js/dashboard.js       js/simulator.js        │
│                                                              │
│              progress in localStorage                        │
│   (XP, missions completed, attempts, correct answers)        │
└──────────────────────────────┬──────────────────────────────┘
                               │  POST /api/simulate
                               │  GET  /api/health
┌──────────────────────────────▼──────────────────────────────┐
│                    Flask backend (backend/app.py)            │
│         serves frontend/ + JSON API, validates input         │
└──────────────────────────────┬──────────────────────────────┘
                               │
┌──────────────────────────────▼──────────────────────────────┐
│                     Packet Engine (Python)                   │
│                                                              │
│  packet_generator ──► packet_analyzer ──► threat_detector    │
│  (simulate traffic     (find anomalies)    (classify risk)   │
│   + inject anomalies)                                        │
└─────────────────────────────────────────────────────────────┘
```

**Data flow:** the simulator requests a scenario from `/api/simulate` → the generator builds the packet stream and injects the requested anomalies → the analyzer inspects sequence numbers and integrity flags → the threat detector scores the findings → the API returns packets + analysis + threats as JSON → the frontend renders the packet table, analysis panel, threat panel, and mission question.

---

# 📦 Packet Engine

The engine lives in `packet_engine/` and has three modules:

| Module | Responsibility |
| --- | --- |
| `packet_generator.py` | Builds normal packet streams and injects loss / duplicate / reordering / tampering anomalies per scenario |
| `packet_analyzer.py` | Detects anomalies from sequence numbers and integrity flags; returns a summary + anomaly list |
| `threat_detector.py` | Rule-based threat classification with severity and risk scoring |

### Packet structure

Each simulated packet is a JSON object:

```json
{
  "id": 1,
  "source": "192.168.1.10",
  "destination": "192.168.1.20",
  "source_port": 51234,
  "destination_port": 443,
  "protocol": "TCP",
  "sequence": 1000,
  "timestamp": 1766000000.0,
  "size": 842,
  "integrity": "VALID",
  "status": "NORMAL"
}
```

### Scenarios

| Scenario | What happens | Packet count (for `count: 20`) |
| --- | --- | --- |
| `normal` | Clean sequential traffic | 20 |
| `loss` | One packet removed from the middle | 19 |
| `duplicate` | One packet duplicated (same sequence number) | 21 |
| `reordered` | Two packets swap sequence numbers | 20 |
| `tampered` | One packet's integrity set to `INVALID` | 20 |
| `mixed` | All four anomalies combined | 20 |

Unknown scenario names safely fall back to `mixed` at the API layer.

---

# 🚨 Anomaly & Threat Detection

**Analyzer** (`analyze_packets`) checks, in order:

1. **Duplicates** — a sequence number seen more than once.
2. **Packet loss** — sequence numbers missing from the expected range.
3. **Reordering** — a sequence number lower than the previous one.
4. **Integrity errors** — packets whose integrity flag is not `VALID`.

It returns `total_packets`, an overall `status` (`NORMAL` / `ANOMALY_DETECTED` / `NO_DATA`), an `anomalies` list, and a `summary` with `packet_loss`, `duplicates`, `reordered`, and `integrity_errors` counts.

**Threat detector** (`detect_threats`) applies rules on top of the analysis:

| Threat | Trigger | Severity | Risk score |
| --- | --- | --- | --- |
| `POSSIBLE_TAMPERING` | Integrity errors > 0 | HIGH | 80 |
| `POSSIBLE_REPLAY_ACTIVITY` | Duplicates > 0 | MEDIUM | 60 |
| `SUSPICIOUS_PACKET_ORDER` | Reordering detected | MEDIUM | 50 |
| `SUSPICIOUS_PORT_ACTIVITY` | Traffic to ports 22 / 23 / 445 / 3389 | MEDIUM | 50 |
| `EXCESSIVE_PACKET_LOSS` | Packet loss ≥ 3 | MEDIUM | 40 |

The overall `risk_score` is the highest individual threat score, mapped to `risk_level` LOW / MEDIUM / HIGH. Note that the generator's normal traffic can include SSH (port 22), so `SUSPICIOUS_PORT_ACTIVITY` may appear even in otherwise clean traffic — a deliberate teaching point that not every alert is an attack.

---

# 🎯 Mission System

Six investigations unlock in order inside the simulator. Completing one unlocks the next immediately, awards XP, and records the answer for accuracy tracking. Progress (XP, completed missions, attempts, correct answers) is saved in `localStorage`, and a mission can only award XP once — replaying after a reload does not farm XP.

| Mission | Investigation | Scenario | XP |
| --- | --- | --- | --- |
| 01 | Identify the behaviour in generated traffic | `mixed` (free generation) | 50 |
| 02 | Packet Loss Investigation | `loss` | 50 |
| 03 | Duplicate Packet Investigation | `duplicate` | 50 |
| 04 | Packet Reordering Investigation | `reordered` | 50 |
| 05 | Packet Tampering Investigation | `tampered` | 50 |
| 06 | Final Security Challenge — name the primary issue | `mixed` | 100 |

**Levels:** Level 1 Recruit (0 XP) → Level 2 Analyst (50) → Level 3 Defender (100) → Level 4 Threat Hunter (200) → Level 5 Security Specialist (350). Completing all six missions shows the PacketGuard completion panel, and the dashboard reflects XP, completion rate, and mission accuracy (correct answers ÷ total attempts).

---

# 🔌 API Endpoints

### `GET /api/health`

```bash
curl http://127.0.0.1:5000/api/health
```

```json
{
  "status": "online",
  "service": "PacketGuard API",
  "engine": "Python Packet Engine",
  "analyzer": "ONLINE",
  "threat_detector": "ONLINE"
}
```

### `POST /api/simulate`

Request body (both fields optional):

```bash
curl -X POST http://127.0.0.1:5000/api/simulate \
  -H "Content-Type: application/json" \
  -d '{"count": 20, "scenario": "mixed"}'
```

- `count` — number of packets, clamped to **1–100** (default 20; non-numeric values fall back to 20).
- `scenario` — `normal`, `loss`, `duplicate`, `reordered`, `tampered`, or `mixed` (default `mixed`; unknown values fall back to `mixed`).

Response (abbreviated):

```json
{
  "success": true,
  "count": 20,
  "scenario": "mixed",
  "packets": [
    { "id": 1, "source": "192.168.1.10", "destination": "192.168.1.20",
      "protocol": "TCP", "sequence": 1000, "integrity": "VALID",
      "status": "NORMAL", "...": "..." }
  ],
  "analysis": {
    "total_packets": 20,
    "status": "ANOMALY_DETECTED",
    "anomalies": [ { "type": "DUPLICATE_PACKET", "severity": "MEDIUM", "...": "..." } ],
    "summary": { "packet_loss": 1, "duplicates": 1, "reordered": 1, "integrity_errors": 1 }
  },
  "threats": {
    "status": "POTENTIAL_THREAT_DETECTED",
    "risk_level": "HIGH",
    "risk_score": 80,
    "threat_count": 4,
    "threats": [ { "type": "POSSIBLE_TAMPERING", "severity": "HIGH", "risk_score": 80, "...": "..." } ]
  }
}
```

### `POST /api/analyze` (v2)

Analyse an uploaded/exported packet capture server-side. Accepts demo/PCAP-export field aliases (`seq`/`sequence`, `proto`/`protocol` including `"TCP/3389"`, `size`/`length`, `checksum`/`integrity`), up to 1000 packets:

```bash
curl -X POST http://127.0.0.1:5000/api/analyze \
  -H "Content-Type: application/json" \
  -d '{"packets":[
        {"seq":101,"proto":"TCP","size":512,"checksum":"OK"},
        {"seq":102,"proto":"TCP","size":512,"checksum":"OK"},
        {"seq":102,"proto":"TCP","size":512,"checksum":"OK"},
        {"seq":104,"proto":"TCP","size":512,"checksum":"FAIL"}]}'
```

Returns normalized `packets`, `analysis` (summary + anomalies), `threats` (including `PORT_SCAN` detection), and a graded `report` (`score`, `grade`, `findings`, `risk_level`). Empty or oversized captures return `400`.

Unknown routes return a JSON `404`: `{ "success": false, "error": "Resource not found" }`.

---

# ⚙️ Installation

**Prerequisites:** Python 3.10+ and Git.

```bash
# 1. Clone the repository
git clone https://github.com/soneom14/-PacketGuard.git
cd -- -PacketGuard

# 2. Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies (Flask only)
pip install -r backend/requirements.txt
```

---

# ▶️ Running the Project

```bash
python backend/app.py
```

Then open **http://127.0.0.1:5000** in your browser.

- Login page: `http://127.0.0.1:5000/` (any username/password — local demo login, see Security & Ethical Use)
- Dashboard: `http://127.0.0.1:5000/dashboard.html`
- Simulator: `http://127.0.0.1:5000/simulator.html`
- Health check: `http://127.0.0.1:5000/api/health`

Stop the server with `Ctrl+C`.

---

# 🎮 How to Play

1. **Log in** with any username — it becomes your defender profile name on the dashboard.
2. **Check the dashboard** for your level, XP, completion rate, mission accuracy, and analytics.
3. **Enter the simulator** and click **Generate Traffic** to create a live packet stream. Inspect the packet table, the analysis panel, and the threat detection panel.
4. **Mission 01:** identify the primary behaviour in the traffic (normal, packet loss, tampering, or replay activity).
5. **Missions 02–05:** each generates a focused scenario — start the investigation, study the sequence numbers and integrity flags, and pick the correct anomaly.
6. **Mission 06:** the final mixed challenge — multiple anomalies are present; identify the primary security issue (the integrity violation).
7. Earn XP, level up, and watch your accuracy and completion stats update on the dashboard. Progress is saved automatically in your browser.

---

# 🗂️ Project Structure

```text
-PacketGuard/
├── backend/
│   ├── app.py                  # Flask server: static frontend + JSON API
│   └── requirements.txt        # Flask dependency
├── packet_engine/
│   ├── __init__.py
│   ├── packet_generator.py     # Traffic simulation + anomaly injection
│   ├── packet_analyzer.py      # Anomaly detection
│   └── threat_detector.py      # Rule-based threat classification
├── frontend/
│   ├── index.html              # Login page
│   ├── dashboard.html          # Security dashboard & analytics
│   ├── simulator.html          # Packet simulator + 6 missions
│   ├── CSS/
│   │   └── style.css
│   └── js/
│       ├── login.js
│       ├── dashboard.js
│       └── simulator.js
├── assets/                     # Banner, UI illustrations, architecture diagram
├── index.html                  # Live v3 static demo (GitHub Pages) + manifest.json, sw.js, icon.svg
├── tests/
│   ├── test_packet_engine.py   # Generator / analyzer / detector tests
│   └── test_api.py             # Flask API tests
├── LICENSE
└── README.md
```

---

# 🛠️ Technology Stack

| Layer | Technology |
| --- | --- |
| Backend | Python 3, Flask |
| Packet engine | Pure Python (standard library only) |
| Frontend | HTML5, CSS3, vanilla JavaScript |
| Progress storage | Browser `localStorage` |
| API | REST / JSON |
| Tests | Python `unittest` (standard library) |

---

# 🧪 Testing

The test suite uses only the Python standard library (`unittest`). API tests additionally need Flask installed and are skipped automatically without it.

```bash
# From the project root, with the virtual environment active:
python -m unittest discover -s tests -v
```

33 tests cover: packet generation for every scenario, analyzer detection of all four anomalies, threat classification and risk scoring, `/api/health`, `/api/simulate` for every scenario, `/api/analyze` capture analysis (aliases, port-scan detection, validation), `/api/attack` Live Attack Lab simulation (all five attacks + validation), count clamping, invalid input fallbacks, static page/asset serving, and JSON 404 handling.

---

# 🔧 Configuration

Optional environment variables for the server:

| Variable | Default | Purpose |
| --- | --- | --- |
| `PACKETGUARD_HOST` | `127.0.0.1` | Interface to bind |
| `PACKETGUARD_PORT` | `5000` | Port to listen on |
| `PACKETGUARD_DEBUG` | off | Set to `1` / `true` / `yes` to enable Flask debug mode (development only) |

---

# 📜 Changelog

| Version | When | What shipped |
| --- | --- | --- |
| **v1** | Sep–Dec 2026 | Flask + Python packet engine, 6 gamified missions, XP/levels/accuracy, dashboard, `/api/simulate`, tests, MIT license |
| **v2** | 18 Dec 2026 | Cyber-range for colleges: Teacher Console, PCAP Lab + `/api/analyze`, AI Mentor/adaptive practice, certificates, CTF Event mode, pricing (₹149/student/month), live GitHub Pages demo |
| **v3** | 19 Dec 2026 | Hackathon Winner Edition for SciX prototype round: local profiles + PIN, real class mode with join codes, Live Attack Lab + `/api/attack`, impact dashboard, Hindi/English toggle, QR join, offline PWA — **33/33 tests** |

---

# ⚠️ Honest Limitations

- **Profiles and classes are device-local** (browser `localStorage`, same-browser join codes) — cross-device sync with real accounts is the college-plan backend on the roadmap, not shipped yet.
- **Hindi covers the main UI** (nav, hero, headings, buttons); mission body text is still English.
- The seeded 30-student class and CTF demo participants are **simulated and labelled as such**; real class mode shows real joined students on that device.
- All traffic is simulated — PacketGuard never captures or touches a real network.

---

# 🎓 Free Pilot for Colleges

**Teachers / HODs:** run PacketGuard free in one lab session — no setup, no cost, works on shared PCs and offline after first load. Your department gets a participation, accuracy and feedback report; students get hands-on packet-analysis practice and a certificate.

📩 Contact: [GitHub @soneom14](https://github.com/soneom14) · [LinkedIn — Om Sone](https://www.linkedin.com/in/om-sone-ba591a352/)

---

# 🗺️ Roadmap & Future Scope

- ✅ Shipped in v3: local profiles + PIN, real class mode with join codes, Live Attack Lab (+ `/api/attack`), impact dashboard, Hindi/English toggle, QR join, offline PWA.
- ✅ Shipped in v2: Teacher Console, PCAP import + graded reports, AI Mentor with adaptive difficulty, certificates, timed CTF events with leaderboard, port-scan detection.
- **Jan 2027:** cloud accounts + cross-device sync backend.
- **Jan–Feb 2027:** free college pilot(s), publish measured learning outcomes.
- **Feb–Mar 2027:** campus CTF events / workshops (₹4,999/day).
- **Next academic year:** paid College plan (₹149/student/month) with INR billing.
- Real user accounts with hashed passwords and server-side progress storage (database) for multi-class deployments.
- More anomaly types: SYN flood patterns, DNS tunnelling, ARP spoofing, beaconing.
- Live multiplayer CTF rooms (WebSockets) and inter-college leagues.
- Charts for traffic volume, protocol mix, and anomaly trends over time.
- Exportable investigation reports (PDF/JSON) and LMS integration (marks sync).

---

# 🔐 Security & Ethical Use

PacketGuard is an **educational simulator**. All traffic is generated locally by the packet engine — it never captures, sends, or interferes with real network traffic, and it must not be used to attack or probe systems you do not own or have explicit permission to test.

The login is a local demo gate (any username/password, stored only in your browser's `localStorage`); it is not real authentication and protects nothing. Do not reuse a real password. Flask debug mode is off by default and should only be enabled locally during development.

---

# 👤 Author

<div align="center">

<a href="https://github.com/soneom14"><img src="https://github.com/soneom14.png" width="80" alt="Om Sone on GitHub" style="border-radius: 50%;"></a>

### [Om Sone](https://github.com/soneom14)

Cybersecurity student · MIT ADT University, Pune · building India's affordable cyber-range for colleges

Aspire Leaders Program 2026 graduate · SciX India Hackathon finalist

[![GitHub followers](https://img.shields.io/github/followers/soneom14?style=social)](https://github.com/soneom14)
[![PacketGuard stars](https://img.shields.io/github/stars/soneom14/-PacketGuard?style=social)](https://github.com/soneom14/-PacketGuard)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Om%20Sone-0A66C2?style=flat&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/om-sone-ba591a352/)

[GitHub Profile](https://github.com/soneom14) · [💼 LinkedIn — Om Sone](https://www.linkedin.com/in/om-sone-ba591a352/) · [▶️ PacketGuard Live Demo](https://soneom14.github.io/-PacketGuard/) · [PacketGuard Repo](https://github.com/soneom14/-PacketGuard) · [🛰️ ThreatScope (sister project)](https://soneom14.github.io/threatscope/)

</div>

---

# 📄 License

Released under the [MIT License](LICENSE).
