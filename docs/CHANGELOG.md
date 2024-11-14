# Changelog

All notable changes to this project will be documented here.

## [0.3.1] - 2024-11-15

### Fixed
- Report export path handling on Windows
- Progress bar not resetting between dictionary audit runs

### Changed
- Improved error messages in hash identification

## [0.3.0] - 2024-11-02

### Added
- Audit report generation (JSON and TXT formats)
- Report preview in export panel
- Risk assessment scoring in reports

### Changed
- Reorganized modules/ directory structure
- Better activity logging in app state

## [0.2.0] - 2024-10-18

### Added
- Hash identifier module (MD5, SHA-1, SHA-256, SHA-512, bcrypt, NTLM)
- Dictionary attack simulation with threading
- Progress bar for attack simulation
- Stop button for running audits
- Educational security ratings for hash types

### Changed
- Improved sidebar navigation styling
- Better dark theme consistency

## [0.1.0] - 2024-09-28

### Added
- Initial project setup
- Password strength analyzer with entropy calculation
- Pattern detection (keyboard walks, sequential, repeated chars)
- Common password checking
- Dashboard with stats cards
- CustomTkinter dark theme UI
- Sidebar navigation
- Basic project structure

---

## Planned

- Custom wordlist importing
- PDF report export
- matplotlib analytics integration
- CLI mode
