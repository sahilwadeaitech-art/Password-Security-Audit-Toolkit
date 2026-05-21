"""
Report Generation Module
Exports audit data as JSON or plain text reports.

Author: Sahil Wade
"""

import json
from datetime import datetime
from pathlib import Path
from core.utils import get_reports_dir, timestamp_str


def generate_report(app_state: dict, report_name: str = "audit_report",
                    format: str = "json") -> str:
    """
    Generate an audit report from the current application state.

    Args:
        app_state: Dictionary containing stats and history
        report_name: Base filename for the report
        format: Output format ('json' or 'txt')

    Returns:
        Path to the generated report file
    """
    reports_dir = get_reports_dir()
    timestamp = timestamp_str()
    stats = app_state.get("stats", {})
    history = app_state.get("history", [])

    report_data = {
        "report_name": report_name,
        "generated_at": datetime.now().isoformat(),
        "toolkit_version": "0.3.1",
        "summary": {
            "passwords_analyzed": stats.get("passwords_analyzed", 0),
            "weak_passwords_found": stats.get("weak_found", 0),
            "hashes_identified": stats.get("hashes_identified", 0),
            "reports_generated": stats.get("reports_generated", 0),
        },
        "risk_assessment": _calculate_risk(stats),
        "activity_log": history,
    }

    if format == "json":
        filepath = reports_dir / f"{report_name}_{timestamp}.json"
        _write_json_report(filepath, report_data)
    elif format == "txt":
        filepath = reports_dir / f"{report_name}_{timestamp}.txt"
        _write_txt_report(filepath, report_data)
    else:
        raise ValueError(f"Unsupported format: {format}")

    return str(filepath)



def _calculate_risk(stats: dict) -> dict:
    """Calculate overall risk assessment based on audit findings."""
    total = stats.get("passwords_analyzed", 0)
    weak = stats.get("weak_found", 0)

    if total == 0:
        return {"level": "unknown", "score": 0, "note": "No passwords analyzed yet"}

    weak_ratio = weak / total
    if weak_ratio > 0.5:
        level = "critical"
        score = 90
    elif weak_ratio > 0.3:
        level = "high"
        score = 70
    elif weak_ratio > 0.1:
        level = "moderate"
        score = 40
    else:
        level = "low"
        score = 15

    return {
        "level": level,
        "score": score,
        "weak_ratio": round(weak_ratio * 100, 1),
        "note": f"{weak}/{total} passwords rated as weak or fair",
    }


def _write_json_report(filepath: Path, data: dict):
    """Write report as formatted JSON."""
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, default=str)


def _write_txt_report(filepath: Path, data: dict):
    """Write report as human-readable plain text."""
    lines = []
    lines.append("=" * 60)
    lines.append("  PASSWORD SECURITY AUDIT REPORT")
    lines.append("=" * 60)
    lines.append("")
    lines.append(f"  Report: {data['report_name']}")
    lines.append(f"  Generated: {data['generated_at']}")
    lines.append(f"  Toolkit Version: {data['toolkit_version']}")
    lines.append("")
    lines.append("-" * 60)
    lines.append("  SUMMARY")
    lines.append("-" * 60)

    summary = data["summary"]
    lines.append(f"  Passwords Analyzed:  {summary['passwords_analyzed']}")
    lines.append(f"  Weak Found:          {summary['weak_passwords_found']}")
    lines.append(f"  Hashes Identified:   {summary['hashes_identified']}")
    lines.append(f"  Reports Generated:   {summary['reports_generated']}")
    lines.append("")

    risk = data["risk_assessment"]
    lines.append("-" * 60)
    lines.append("  RISK ASSESSMENT")
    lines.append("-" * 60)
    lines.append(f"  Risk Level: {risk['level'].upper()}")
    lines.append(f"  Risk Score: {risk['score']}/100")
    lines.append(f"  Note: {risk['note']}")
    lines.append("")

    if data["activity_log"]:
        lines.append("-" * 60)
        lines.append("  ACTIVITY LOG")
        lines.append("-" * 60)
        for entry in data["activity_log"][-20:]:  # last 20 entries
            lines.append(f"  [{entry.get('time', '')}] {entry.get('action', '')} - {entry.get('detail', '')}")
        lines.append("")

    lines.append("=" * 60)
    lines.append("  END OF REPORT")
    lines.append("=" * 60)
    lines.append("")
    lines.append("  Disclaimer: This report is for educational purposes and")
    lines.append("  authorized local security testing only.")
    lines.append("")

    with open(filepath, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
