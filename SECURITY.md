# Security Policy

## Supported Versions

| Version | Supported |
|---------|-----------|
| 1.0.x   | ✅ Current |
| 0.3.x   | ⚠️ Limited |
| < 0.3   | ❌ No      |

## Reporting a Vulnerability

If you discover a security issue in this project, please report it responsibly.

**Do not open a public issue for security vulnerabilities.**

Instead, reach out via GitHub private message or open a security advisory through the repository's Security tab.

### What to include:

- Description of the vulnerability
- Steps to reproduce
- Potential impact
- Suggested fix (if any)

### Response timeline:

- Acknowledgment within 48 hours
- Fix or mitigation within 7 days for critical issues
- Public disclosure after patch is released

## Scope

This project is an **educational desktop utility** that runs entirely offline. It does not:

- Connect to external networks
- Store or transmit user data
- Access system credentials
- Modify system files

The attack simulation module operates exclusively against user-provided hash values using local wordlists. It has no capability to interact with remote systems or live credentials.

## Design Principles

- **Offline-first:** No network calls, no telemetry, no data collection
- **Local processing:** All analysis happens in-memory on the user's machine
- **No persistence by default:** Session data is not written to disk unless the user explicitly exports a report
- **Educational framing:** All features are designed for learning, not exploitation

## Dependencies

We rely on well-maintained Python packages:

- `customtkinter` — UI framework
- `bcrypt` — Hash recognition (read-only, not used for cracking)
- `matplotlib` — Charts (planned)
- `Pillow` — Image handling

Dependencies are pinned in `requirements.txt` and should be reviewed before installation.

## Responsible Use

This tool is intended for:

- Learning about password security concepts
- Testing your own local credentials
- Understanding hash algorithm weaknesses
- Educational demonstrations

It is **not** intended for unauthorized access, credential theft, or any form of offensive security testing without explicit permission.
