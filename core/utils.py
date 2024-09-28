"""
Utility functions shared across the toolkit.

Author: Sahil Wade
"""

import os
import logging
from pathlib import Path
from datetime import datetime


def get_project_root() -> Path:
    """Get the project root directory."""
    return Path(__file__).parent.parent


def get_wordlists_dir() -> Path:
    """Get the wordlists directory path."""
    return get_project_root() / "wordlists"


def get_reports_dir() -> Path:
    """Get the reports output directory."""
    reports_dir = get_project_root() / "reports"
    reports_dir.mkdir(exist_ok=True)
    return reports_dir


def setup_logging(level=logging.INFO) -> logging.Logger:
    """Configure logging for the application."""
    log_format = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    logging.basicConfig(
        level=level,
        format=log_format,
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    return logging.getLogger("password_audit")


def timestamp_str() -> str:
    """Generate a timestamp string for filenames."""
    return datetime.now().strftime("%Y%m%d_%H%M%S")


def format_duration(seconds: float) -> str:
    """Format seconds into a readable duration string."""
    if seconds < 1:
        return f"{seconds*1000:.0f}ms"
    elif seconds < 60:
        return f"{seconds:.2f}s"
    else:
        mins = int(seconds // 60)
        secs = seconds % 60
        return f"{mins}m {secs:.1f}s"


def file_line_count(filepath: str) -> int:
    """Count lines in a file efficiently."""
    count = 0
    try:
        with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
            for _ in f:
                count += 1
    except (IOError, OSError):
        pass
    return count


def truncate_string(text: str, max_length: int = 50) -> str:
    """Truncate a string with ellipsis if too long."""
    if len(text) <= max_length:
        return text
    return text[:max_length - 3] + "..."
