"""
Theme configuration for the toolkit UI.
Dark mode color palette and styling constants.

Author: Sahil Wade
"""

# Color palette - dark theme
COLORS = {
    "bg_dark": "#1a1a2e",
    "bg_card": "#16213e",
    "bg_input": "#0f3460",
    "accent": "#e94560",
    "accent_hover": "#ff6b6b",
    "success": "#00d68f",
    "warning": "#ffaa00",
    "error": "#ff4757",
    "text_primary": "#ffffff",
    "text_secondary": "#a0a0b0",
    "text_muted": "#6c6c7c",
    "border": "#2a2a4a",
    "progress_bg": "#2a2a4a",
}

# Font configuration
FONTS = {
    "heading": ("Segoe UI", 18, "bold"),
    "subheading": ("Segoe UI", 14, "bold"),
    "body": ("Segoe UI", 12),
    "small": ("Segoe UI", 10),
    "mono": ("Consolas", 11),
    "mono_small": ("Consolas", 10),
}

# UI dimensions
DIMENSIONS = {
    "sidebar_width": 220,
    "card_padding": 16,
    "card_radius": 8,
    "button_height": 36,
    "input_height": 38,
}

# Rating colors for password strength
RATING_COLORS = {
    "very strong": "#00d68f",
    "strong": "#2ed573",
    "moderate": "#ffaa00",
    "fair": "#ff7f50",
    "weak": "#ff4757",
}


def get_rating_color(rating: str) -> str:
    """Get color associated with a strength rating."""
    return RATING_COLORS.get(rating.lower(), COLORS["text_muted"])
