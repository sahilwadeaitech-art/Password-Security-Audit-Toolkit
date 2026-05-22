<div align="center">

<img src="assets/banner/banner.png" alt="Password Security Audit Toolkit" width="100%">

# Password Security Audit Toolkit

**A modern desktop security utility for password strength analysis, hash identification, and educational credential auditing.**

Built with Python & CustomTkinter • Dark Theme Dashboard • Local-Only Processing

[![Python 3.9+](https://img.shields.io/badge/Python-3.9+-3776ab?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![CustomTkinter](https://img.shields.io/badge/UI-CustomTkinter-1f6feb?style=flat-square)](https://github.com/TomSchimansky/CustomTkinter)
[![License: MIT](https://img.shields.io/badge/License-MIT-2ea043?style=flat-square)](LICENSE)
[![Release](https://img.shields.io/badge/Release-v1.0.0-58a6ff?style=flat-square)](https://github.com/sahilwadeaitech-art/Password-Security-Audit-Toolkit/releases)
[![Status](https://img.shields.io/badge/Status-Active-3fb950?style=flat-square)]()

</div>

---

## Overview

A desktop-focused security toolkit designed for learning about password security, hash algorithms, and authentication vulnerabilities. Everything runs locally — no network requests, no data collection, no cloud dependencies.

I built this to explore defensive cybersecurity concepts while practicing modern Python UI development. It's meant for students, developers, and security learners who want hands-on experience with how passwords are evaluated, stored, and compromised.

---

## Features

| Feature | Description |
|---------|-------------|
| **Password Strength Analyzer** | Entropy calculation, pattern detection, keyboard walk identification, common password matching |
| **Hash Identifier** | Recognizes MD5, SHA-1, SHA-256, SHA-512, bcrypt, NTLM with confidence scoring and security ratings |
| **Dictionary Audit Simulation** | Threaded wordlist testing against local hashes — demonstrates weak password risks |
| **Report Generation** | Export audit sessions as JSON or plain text with risk scoring and timestamps |
| **Security Dashboard** | Real-time stats, risk breakdown, activity feed, and session overview |
| **Dark Theme UI** | Modern graphite palette with layered cards, status indicators, and smooth interactions |

---

## Screenshots

<div align="center">

| Dashboard | Password Analysis |
|:---------:|:-----------------:|
| <img src="screenshots/dashboard-overview.png" width="420"> | <img src="screenshots/password-analysis.png" width="420"> |

| Hash Audit | Report Export |
|:----------:|:------------:|
| <img src="screenshots/hash-audit.png" width="420"> | <img src="screenshots/report-export.png" width="420"> |

</div>

> Screenshots reflect the current v1.0.0 release. UI is actively being refined.

---

## Demo

<div align="center">

<img src="screenshots/dashboard-demo.gif" width="720" alt="Dashboard Demo">

*Full audit workflow: analyze → identify → audit → export*

</div>

---

## Getting Started

### Prerequisites

- Python 3.9 or higher
- pip package manager

### Installation

```bash
# Clone the repository
git clone https://github.com/sahilwadeaitech-art/Password-Security-Audit-Toolkit.git
cd Password-Security-Audit-Toolkit

# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate        # Linux/Mac
# venv\Scripts\activate         # Windows

# Install dependencies
pip install -r requirements.txt
```

### Running

```bash
python main.py
```

The application launches a desktop window with sidebar navigation between four main panels.

---

## Usage

**Analyze a password:**
```
Dashboard → Password Analysis → Type password → Click "Analyze"
```
Returns entropy score, character composition, pattern warnings, and recommendations.

**Identify a hash:**
```
Dashboard → Hash Audit → Paste hash → Click "Identify Hash"
```
Detects algorithm type with confidence level and security advisory.

**Run dictionary audit:**
```
Hash Audit → Paste target hash → Click "Run Dictionary Audit"
```
Tests against local wordlist with live progress tracking. Educational only.

**Export report:**
```
Reports → Select format (JSON/TXT) → Click "Generate Report"
```
Saves timestamped audit summary to `reports/` directory.

---

## Project Structure

```
Password-Security-Audit-Toolkit/
│
├── app/                        # UI layer (CustomTkinter)
│   ├── main_window.py          # Root window + sidebar navigation
│   ├── dashboard.py            # Security overview + stats
│   ├── password_view.py        # Password strength panel
│   ├── hash_view.py            # Hash ID + dictionary audit
│   ├── report_view.py          # Report export interface
│   └── theme.py                # Design system (colors, fonts, spacing)
│
├── core/                       # Engine logic
│   ├── strength_analyzer.py    # Entropy + pattern scoring
│   ├── hash_identifier.py      # Algorithm detection
│   ├── dictionary_attack.py    # Threaded wordlist simulation
│   └── utils.py                # Shared utilities
│
├── modules/                    # Feature modules
│   └── report_generator.py     # JSON/TXT export logic
│
├── tests/                      # Unit tests (pytest)
├── wordlists/                  # Sample wordlists for testing
├── reports/                    # Generated report output
├── screenshots/                # UI screenshots
├── assets/                     # Icons + banner graphics
├── docs/                       # Contributing + disclaimer
│
├── main.py                     # Application entry point
├── requirements.txt            # Python dependencies
├── CHANGELOG.md                # Version history
├── SECURITY.md                 # Security policy
└── LICENSE                     # MIT License
```

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Language | Python 3.9+ |
| UI Framework | CustomTkinter |
| Hashing | hashlib, bcrypt |
| Concurrency | threading |
| Logging | logging (stdlib) |
| Testing | pytest |
| Charts | matplotlib (planned) |

---

## Roadmap

- [ ] Custom wordlist importing via UI
- [ ] matplotlib analytics charts on dashboard
- [ ] PDF report export option
- [ ] Password reuse detection across entries
- [ ] CLI mode for scripted auditing
- [ ] Scheduled local audit profiles
- [ ] Linux/Mac rendering improvements
- [ ] Settings persistence (JSON config)
- [ ] Batch hash auditing

---

## Limitations

- Educational tool — not production security software
- Dictionary audit only supports MD5, SHA-1, SHA-256, SHA-512 (no bcrypt cracking)
- Included wordlist is small (~80 entries) — for demos, not real auditing
- No network functionality — everything runs offline
- UI tested primarily on Windows 10/11; Linux/Mac may have font rendering differences
- No persistent storage between sessions (planned for v1.1)

---

## Disclaimer

> This project is intended for **educational purposes and authorized local security testing only**. Do not use against systems, accounts, or credentials without explicit permission.

The dictionary audit module operates entirely offline against locally provided hash values. It does not connect to any external service or network. See [SECURITY.md](SECURITY.md) for the full security policy.

---

## Contributing

This is a personal learning project, but feedback and suggestions are welcome. See [docs/CONTRIBUTING.md](docs/CONTRIBUTING.md) for guidelines.

Please review our [Code of Conduct](CODE_OF_CONDUCT.md) before participating.

---

## Author

**Sahil Wade** — building practical defensive security tools while learning modern software engineering.

Interested in authentication security, Python desktop apps, and clean UI design.

- GitHub: [@sahilwadeaitech-art](https://github.com/sahilwadeaitech-art)

---

## License

MIT License — see [LICENSE](LICENSE) for details.
