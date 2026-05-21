"""
Theme configuration for the toolkit UI.
Premium dark graphite palette with muted blue/cyan accents.
Modern 2024 design system inspired by cybersecurity dashboards.

Author: Sahil Wade
"""

# Color palette — dark graphite with blue/cyan accents
COLORS = {
    # Backgrounds (layered depth)
    "bg_primary": "#0d1117",       # deepest layer
    "bg_secondary": "#161b22",     # card backgrounds
    "bg_tertiary": "#1c2128",      # elevated cards / hover states
    "bg_hover": "#21262d",         # interactive hover
    "bg_input": "#0d1117",         # input fields
    "bg_sidebar": "#0d1117",       # sidebar background
    "bg_card": "#161b22",          # standard card
    "bg_card_elevated": "#1c2128", # elevated card (modals, dropdowns)

    # Accent colors
    "accent": "#58a6ff",           # primary blue accent
    "accent_hover": "#79c0ff",     # lighter blue on hover
    "accent_muted": "#1f6feb",     # deeper blue for borders/subtle
    "cyan": "#39d353",             # success / positive
    "cyan_muted": "#2ea043",       # muted green

    # Status colors
    "success": "#3fb950",          # green
    "warning": "#d29922",          # amber
    "error": "#f85149",            # red
    "critical": "#da3633",         # deep red for critical
    "info": "#58a6ff",             # blue info

    # Text
    "text_primary": "#f0f6fc",     # high contrast white
    "text_secondary": "#8b949e",   # muted grey
    "text_muted": "#484f58",       # very subtle
    "text_link": "#58a6ff",        # clickable text

    # Borders and dividers
    "border": "#21262d",           # subtle border
    "border_muted": "#30363d",     # slightly visible
    "divider": "#21262d",          # section dividers

    # Progress and charts
    "progress_bg": "#21262d",      # progress track
    "progress_fill": "#58a6ff",    # progress indicator
    "chart_blue": "#58a6ff",
    "chart_green": "#3fb950",
    "chart_orange": "#d29922",
    "chart_red": "#f85149",
    "chart_purple": "#a371f7",

    # Special
    "shadow": "#010409",           # shadow color
    "overlay": "#161b2280",        # semi-transparent overlay
    "badge_bg": "#1f6feb33",       # badge background (alpha)
}

# Typography — modern, readable
FONTS = {
    "heading": ("Segoe UI", 20, "bold"),
    "subheading": ("Segoe UI", 14, "bold"),
    "body": ("Segoe UI", 12),
    "body_medium": ("Segoe UI", 12, "bold"),
    "small": ("Segoe UI", 10),
    "small_bold": ("Segoe UI", 10, "bold"),
    "tiny": ("Segoe UI", 9),
    "mono": ("Cascadia Code", 11),
    "mono_small": ("Cascadia Code", 10),
    "stat_large": ("Segoe UI", 32, "bold"),
    "stat_medium": ("Segoe UI", 24, "bold"),
    "score_display": ("Segoe UI", 44, "bold"),
    "nav_item": ("Segoe UI", 12),
    "nav_item_active": ("Segoe UI", 12, "bold"),
    "badge": ("Segoe UI", 9, "bold"),
}

# UI dimensions
DIMENSIONS = {
    "sidebar_width": 240,
    "sidebar_collapsed": 64,
    "card_padding": 20,
    "card_radius": 12,
    "card_radius_sm": 8,
    "button_height": 38,
    "button_radius": 8,
    "input_height": 40,
    "input_radius": 8,
    "nav_item_height": 42,
    "badge_radius": 4,
    "progress_height": 6,
    "divider_height": 1,
    "icon_size": 18,
    "stat_card_min_width": 160,
}

# Spacing system (multiples of 4)
SPACING = {
    "xs": 4,
    "sm": 8,
    "md": 12,
    "lg": 16,
    "xl": 24,
    "xxl": 32,
    "section": 40,
}

# Rating colors for password strength
RATING_COLORS = {
    "very strong": "#3fb950",
    "strong": "#56d364",
    "moderate": "#d29922",
    "fair": "#db6d28",
    "weak": "#f85149",
}

# Risk level colors
RISK_COLORS = {
    "critical": "#f85149",
    "high": "#db6d28",
    "moderate": "#d29922",
    "low": "#3fb950",
    "unknown": "#484f58",
}

# Status badge styles
STATUS_STYLES = {
    "success": {"bg": "#2ea04333", "text": "#3fb950", "border": "#2ea04366"},
    "warning": {"bg": "#d2992233", "text": "#d29922", "border": "#d2992266"},
    "error": {"bg": "#f8514933", "text": "#f85149", "border": "#f8514966"},
    "info": {"bg": "#58a6ff33", "text": "#58a6ff", "border": "#58a6ff66"},
    "neutral": {"bg": "#21262d", "text": "#8b949e", "border": "#30363d"},
}

# Navigation icons (unicode for now, could swap to icon font later)
NAV_ICONS = {
    "dashboard": "\u25a0",    # filled square
    "password": "\u26bf",     # key-like
    "hash": "#",              # hash symbol
    "reports": "\u25a1",      # document-like
    "settings": "\u2699",     # gear
}


def get_rating_color(rating: str) -> str:
    """Get color associated with a strength rating."""
    return RATING_COLORS.get(rating.lower(), COLORS["text_muted"])


def get_risk_color(level: str) -> str:
    """Get color associated with a risk level."""
    return RISK_COLORS.get(level.lower(), COLORS["text_muted"])


def get_status_style(status: str) -> dict:
    """Get badge styling for a status type."""
    return STATUS_STYLES.get(status, STATUS_STYLES["neutral"])
