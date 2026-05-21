# Password Security Audit Toolkit

A desktop application for educational password security analysis, hash identification, and local credential auditing.

Built as a learning project to explore defensive cybersecurity concepts — password entropy, hash algorithms, and why weak credentials are so easily compromised.

![Python](https://img.shields.io/badge/Python-3.9+-blue?logo=python)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Active%20Development-yellow)

---

## Features

- **Password Strength Analyzer** — Entropy estimation, pattern detection, character composition analysis, and actionable recommendations
- **Hash Identifier** — Recognizes MD5, SHA-1, SHA-256, SHA-512, bcrypt, and NTLM hash formats with confidence scoring
- **Dictionary Attack Simulation** — Educational module demonstrating how weak passwords are found through wordlist testing (local/offline only)
- **Audit Report Generator** — Export findings as JSON or plain text with risk scoring and timestamps
- **Dashboard UI** — Clean dark-theme interface with stats overview, recent activity, and navigation

---

## Screenshots

> Screenshots are in the `screenshots/` directory. Will update these as the UI matures.

---

## Installation

```bash
# Clone the repository
git clone https://github.com/sahilwadeaitech-art/Password-Security-Audit-Toolkit.git
cd Password-Security-Audit-Toolkit

# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate   # Windows

# Install dependencies
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

The application opens a desktop GUI with sidebar navigation:

1. **Dashboard** — Overview of audit stats and recent activity
2. **Password Analysis** — Type any password to get strength feedback
3. **Hash Audit** — Paste a hash to identify its type, or run a dictionary simulation
4. **Reports** — Export your audit session data

### Quick Examples

Analyze a password:
```
Navigate to Password Analysis → Enter a password → Click "Analyze"
```

Identify a hash:
```
Navigate to Hash Audit → Paste: 5f4dcc3b5aa765d61d8327deb882cf99 → Click "Identify Hash"
```

---

## Project Structure

```
password-security-audit-toolkit/
├── app/                    # UI components (CustomTkinter)
│   ├── main_window.py     # Root window + sidebar navigation
│   ├── dashboard.py       # Stats overview
│   ├── password_view.py   # Password analysis panel
│   ├── hash_view.py       # Hash ID + dictionary audit
│   ├── report_view.py     # Report export interface
│   └── theme.py           # Colors, fonts, dimensions
├── core/                   # Engine logic
│   ├── strength_analyzer.py   # Password scoring algorithm
│   ├── hash_identifier.py     # Hash type detection
│   ├── dictionary_attack.py   # Wordlist simulation
│   └── utils.py               # Shared helpers
├── modules/                # Feature modules
│   └── report_generator.py    # JSON/TXT export
├── tests/                  # Unit tests
├── wordlists/              # Sample wordlists for testing
├── reports/                # Generated report output
├── docs/                   # Documentation
├── screenshots/            # UI screenshots
├── assets/icons/           # App icons
├── main.py                 # Entry point
├── requirements.txt
└── .gitignore
```

---

## Limitations

- This is an educational tool, not production security software
- Dictionary attack only supports MD5, SHA-1, SHA-256, SHA-512 (no bcrypt cracking)
- The included wordlist is small — meant for demos, not real auditing
- No network functionality — everything runs locally
- UI tested primarily on Windows; Linux/Mac may have minor rendering differences

---

## Roadmap

Planned features I'm working toward:

- [ ] Custom wordlist importing via UI
- [ ] Scheduled local audit profiles
- [ ] Password reuse detection across entries
- [ ] Expanded analytics with matplotlib charts
- [ ] PDF report export
- [ ] Improved export formatting options
- [ ] Linux compatibility testing
- [ ] CLI mode for scripted auditing

---

## Tech Stack

- **Python 3.9+**
- **CustomTkinter** — Modern UI framework
- **hashlib** — Hash generation
- **threading** — Non-blocking attack simulation
- **logging** — Application diagnostics
- **matplotlib** — Charts (planned)

---

## Disclaimer

This project is intended for **educational purposes and authorized local security testing only**. Do not use against systems, accounts, or credentials without explicit permission.

The dictionary attack module operates entirely offline against locally provided hash values. It does not connect to any external service or network.

---

## Contributing

This is a personal learning project, but suggestions and feedback are welcome. Feel free to open an issue or reach out.

---

## Author

**Sahil Wade** — Cybersecurity learner, building practical defensive tools.

- Focused on authentication security, password auditing, and system utilities
- Always learning, always building

---

## License

MIT License. See [LICENSE](LICENSE) for details.
