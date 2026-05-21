# Changelog

All notable changes to this project will be documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/).

---

## [1.0.0] - 2024-12-08

### Added
- Premium dark graphite UI redesign with layered card system
- Security score overview with risk assessment badges
- Animated progress indicators for dictionary audits
- Status badges (IDLE/RUNNING/FOUND/NOT FOUND) in hash audit panel
- Character composition indicators with pass/fail status
- Security checks card in password analysis view
- Activity feed with color-coded status dots
- Export format selector cards with icon badges
- Live report preview panel
- Toast notification system for export feedback
- `SECURITY.md` security policy document
- Repository topics and release structure

### Changed
- Complete UI overhaul — new color palette, typography, spacing system
- Redesigned sidebar with brand icon, active indicators, version badge
- Dashboard now shows security score card + risk breakdown panel
- Password analysis shows score ring, composition, security checks side-by-side
- Hash audit panel uses confidence badges and security advisories
- Report view uses format option cards instead of radio buttons
- README redesigned with badges, feature table, screenshot grid, demo GIF section
- Improved overall spacing, border radius, and visual hierarchy

### Fixed
- `DIMENSIONS` import missing in password_view.py
- Inconsistent card corner radius across panels
- Dashboard stats not refreshing after navigation

---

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
