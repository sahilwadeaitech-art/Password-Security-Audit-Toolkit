"""
Password Security Audit Toolkit
================================
A desktop application for educational password security analysis,
hash identification, and local credential auditing.

Author: Sahil Wade
License: MIT

Usage:
    python main.py

Requirements:
    pip install -r requirements.txt
"""

import sys
import logging
from core.utils import setup_logging


def main():
    """Launch the Password Security Audit Toolkit."""
    logger = setup_logging()
    logger.info("Starting Password Security Audit Toolkit v0.3.1")

    try:
        from app.main_window import MainWindow
        app = MainWindow()
        app.run()
    except ImportError as e:
        print(f"\n[ERROR] Missing dependency: {e}")
        print("Run: pip install -r requirements.txt\n")
        sys.exit(1)
    except Exception as e:
        logger.error(f"Application error: {e}", exc_info=True)
        print(f"\n[ERROR] {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
