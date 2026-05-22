"""
Design System — Password Security Audit Toolkit
Premium dark graphite palette with layered depth, glow accents,
and modern 2024 dashboard aesthetics.

Inspired by: GitHub Dark, Linear, Vercel Dashboard, Warp Terminal

Author: Sahil Wade
"""

# ─────────────────────────────────────────────
# COLOR PALETTE
# Layered depth system: primary < secondary < tertiary < elevated
# ─────────────────────────────────────────────

COLORS = {
    # Background layers (darkest → lightest)
    "bg_primary": "#0a0e14",       # app canvas
    "bg_secondary": "#12161f",     # panels, sidebar
    "bg_tertiary": "#1a1f2b",      # cards
    "bg_elevated": "#222836",      # modals, dropdowns, hover cards
    "bg_hover": "#2a3042",         # interactive hover state
    "bg_input": "#0e1219",         # input field background
    "bg_sidebar": "#0c1018",       # sidebar (slightly distinct)
    "bg_card": "#151a24",          # standard card surface
    "bg_card_elevated": "#1c2230", # elevated card (focus state)
    "bg_toast": "#1e2433",         # notification toast bg

    # Accent spectrum
    "accent": "#4c9aff",           # primary blue
    "accent_hover": "#6fb3ff",     # lighter blue on hover
    "accent_muted": "#1a5cad",     # deep blue for borders/muted
    "accent_glow": "#122033",      # soft glow (blended, was alpha 0x22)
    "accent_gradient_start": "#4c9aff",
    "accent_gradient_end": "#8b5cf6",

    # Status indicators
    "success": "#34d058",
    "success_muted": "#22863a",
    "success_bg": "#0d1d19",       # blended (was alpha 0x15)
    "warning": "#e3b341",
    "warning_muted": "#b08800",
    "warning_bg": "#1b1b17",       # blended (was alpha 0x15)
    "error": "#f97583",
    "error_muted": "#cb2431",
    "error_bg": "#1d161d",         # blended (was alpha 0x15)
    "critical": "#d73a49",
    "info": "#4c9aff",
    "info_bg": "#0f1927",          # blended (was alpha 0x15)

    # Text hierarchy
    "text_primary": "#ecf0f6",     # headings, values
    "text_secondary": "#8b97a8",   # body text, labels
    "text_muted": "#4a5568",       # timestamps, hints
    "text_link": "#4c9aff",        # clickable text
    "text_inverse": "#0a0e14",     # text on bright backgrounds

    # Borders & separators
    "border": "#1e2533",           # subtle card borders
    "border_muted": "#2a3345",     # slightly visible borders
    "border_focus": "#4c9aff",     # focused input border
    "divider": "#1a2030",          # section dividers

    # Progress & charts
    "progress_bg": "#1a2030",
    "progress_fill": "#4c9aff",
    "chart_blue": "#4c9aff",
    "chart_cyan": "#22d3ee",
    "chart_green": "#34d058",
    "chart_amber": "#e3b341",
    "chart_red": "#f97583",
    "chart_purple": "#8b5cf6",
    "chart_pink": "#ec4899",

    # Effects
    "shadow": "#070a0e",           # blended (was alpha 0x40)
    "shadow_strong": "#06080c",    # blended (was alpha 0x60)
    "overlay": "#0a0e14",          # blended (was alpha 0x80)
    "glow_blue": "#162840",        # blended (was alpha 0x30)
    "glow_purple": "#221c3e",      # blended (was alpha 0x30)
    "glow_green": "#113220",       # blended (was alpha 0x30)
    "badge_bg": "#101c2b",         # blended (was alpha 0x1a)
}

# ─────────────────────────────────────────────
# TYPOGRAPHY
# ─────────────────────────────────────────────

FONTS = {
    # Headings
    "heading": ("Segoe UI", 20, "bold"),
    "heading_lg": ("Segoe UI", 24, "bold"),
    "subheading": ("Segoe UI", 14, "bold"),

    # Body
    "body": ("Segoe UI", 12),
    "body_medium": ("Segoe UI", 12, "bold"),
    "small": ("Segoe UI", 10),
    "small_bold": ("Segoe UI", 10, "bold"),
    "tiny": ("Segoe UI", 9),

    # Monospace
    "mono": ("Cascadia Code", 11),
    "mono_small": ("Cascadia Code", 10),
    "mono_tiny": ("Cascadia Code", 9),

    # Display / stats
    "stat_large": ("Segoe UI", 32, "bold"),
    "stat_medium": ("Segoe UI", 24, "bold"),
    "score_display": ("Segoe UI", 48, "bold"),
    "score_unit": ("Segoe UI", 16),

    # Navigation
    "nav_item": ("Segoe UI", 12),
    "nav_item_active": ("Segoe UI", 12, "bold"),
    "nav_section": ("Segoe UI", 9, "bold"),

    # Badges & labels
    "badge": ("Segoe UI", 9, "bold"),
    "label": ("Segoe UI", 10, "bold"),
}

# ─────────────────────────────────────────────
# DIMENSIONS
# ─────────────────────────────────────────────

DIMENSIONS = {
    # Layout
    "sidebar_width": 248,
    "sidebar_collapsed": 64,
    "content_max_width": 1200,
    "header_height": 56,

    # Cards
    "card_padding": 20,
    "card_radius": 14,
    "card_radius_sm": 8,
    "card_radius_xs": 6,
    "card_border_width": 1,

    # Buttons
    "button_height": 38,
    "button_height_sm": 32,
    "button_radius": 8,
    "button_radius_sm": 6,

    # Inputs
    "input_height": 40,
    "input_radius": 8,
    "input_border_width": 1,

    # Navigation
    "nav_item_height": 40,
    "nav_indicator_width": 3,
    "nav_indicator_radius": 2,

    # Progress
    "progress_height": 6,
    "progress_height_lg": 8,
    "progress_radius": 3,

    # Badges
    "badge_radius": 4,
    "badge_height": 20,
    "dot_size": 8,
    "dot_radius": 4,

    # Misc
    "divider_height": 1,
    "icon_size": 18,
    "icon_size_lg": 22,
    "stat_card_min_width": 160,
    "toast_width": 360,
    "tooltip_radius": 6,
}

# ─────────────────────────────────────────────
# SPACING (4px grid)
# ─────────────────────────────────────────────

SPACING = {
    "xxs": 2,
    "xs": 4,
    "sm": 8,
    "md": 12,
    "lg": 16,
    "xl": 24,
    "xxl": 32,
    "section": 40,
    "page": 48,
}

# ─────────────────────────────────────────────
# ANIMATION TIMING (ms) — for after() delays
# ─────────────────────────────────────────────

TIMING = {
    "instant": 0,
    "fast": 100,
    "normal": 200,
    "slow": 400,
    "skeleton_pulse": 1200,
    "toast_duration": 4000,
    "progress_poll": 150,
}

# ─────────────────────────────────────────────
# RATING & RISK COLORS
# ─────────────────────────────────────────────

RATING_COLORS = {
    "very strong": "#34d058",
    "strong": "#56d364",
    "moderate": "#e3b341",
    "fair": "#db6d28",
    "weak": "#f97583",
}

RISK_COLORS = {
    "critical": "#f97583",
    "high": "#db6d28",
    "moderate": "#e3b341",
    "low": "#34d058",
    "unknown": "#4a5568",
}

# ─────────────────────────────────────────────
# STATUS BADGE STYLES
# ─────────────────────────────────────────────

STATUS_STYLES = {
    "success": {"bg": "#0f261c", "text": "#34d058", "border": "#143e25"},
    "warning": {"bg": "#252219", "text": "#e3b341", "border": "#40371f"},
    "error": {"bg": "#271a21", "text": "#f97583", "border": "#45272f"},
    "info": {"bg": "#121f31", "text": "#4c9aff", "border": "#1a314e"},
    "neutral": {"bg": "#1e2533", "text": "#8b97a8", "border": "#2a3345"},
    "running": {"bg": "#121f31", "text": "#6fb3ff", "border": "#1a314e"},
    "critical": {"bg": "#23131a", "text": "#f97583", "border": "#3d1921"},
}

# ─────────────────────────────────────────────
# NAVIGATION ICONS (Unicode — portable)
# TODO: swap to custom icon font in v1.1
# ─────────────────────────────────────────────

NAV_ICONS = {
    "dashboard": "◉",
    "password": "⚷",
    "hash": "❋",
    "reports": "◧",
    "settings": "⚙",
}

# ─────────────────────────────────────────────
# HELPER FUNCTIONS
# ─────────────────────────────────────────────


def get_rating_color(rating: str) -> str:
    """Get color for a password strength rating."""
    return RATING_COLORS.get(rating.lower(), COLORS["text_muted"])


def get_risk_color(level: str) -> str:
    """Get color for a risk level indicator."""
    return RISK_COLORS.get(level.lower(), COLORS["text_muted"])


def get_status_style(status: str) -> dict:
    """Get full badge styling dict for a status type."""
    return STATUS_STYLES.get(status, STATUS_STYLES["neutral"])


def lerp_color(hex1: str, hex2: str, t: float) -> str:
    """Linear interpolation between two hex colors. t=0→hex1, t=1→hex2."""
    h1 = hex1.lstrip("#")
    h2 = hex2.lstrip("#")
    r = int(int(h1[0:2], 16) * (1 - t) + int(h2[0:2], 16) * t)
    g = int(int(h1[2:4], 16) * (1 - t) + int(h2[2:4], 16) * t)
    b = int(int(h1[4:6], 16) * (1 - t) + int(h2[4:6], 16) * t)
    return f"#{r:02x}{g:02x}{b:02x}"
