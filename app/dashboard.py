"""
Dashboard view - main overview screen with security stats and recent activity.

Author: Sahil Wade
"""

import customtkinter as ctk
from datetime import datetime
from app.theme import COLORS, FONTS, DIMENSIONS


class DashboardView(ctk.CTkFrame):
    """Main dashboard showing security overview and quick stats."""

    def __init__(self, parent, app_state):
        super().__init__(parent, fg_color=COLORS["bg_dark"])
        self.app_state = app_state
        self._build_ui()

    def _build_ui(self):
        # Header
        header = ctk.CTkLabel(
            self,
            text="Security Dashboard",
            font=FONTS["heading"],
            text_color=COLORS["text_primary"],
            anchor="w",
        )
        header.pack(fill="x", padx=24, pady=(24, 4))

        subtitle = ctk.CTkLabel(
            self,
            text="Overview of your local password security audits",
            font=FONTS["small"],
            text_color=COLORS["text_secondary"],
            anchor="w",
        )
        subtitle.pack(fill="x", padx=24, pady=(0, 20))

        # Stats cards row
        cards_frame = ctk.CTkFrame(self, fg_color="transparent")
        cards_frame.pack(fill="x", padx=24, pady=(0, 20))
        cards_frame.columnconfigure((0, 1, 2, 3), weight=1)

        stats = self.app_state.get("stats", {})
        self._create_stat_card(cards_frame, "Passwords Analyzed",
                              str(stats.get("passwords_analyzed", 0)), 0)
        self._create_stat_card(cards_frame, "Weak Found",
                              str(stats.get("weak_found", 0)), 1,
                              value_color=COLORS["error"])
        self._create_stat_card(cards_frame, "Hashes Identified",
                              str(stats.get("hashes_identified", 0)), 2)
        self._create_stat_card(cards_frame, "Reports Generated",
                              str(stats.get("reports_generated", 0)), 3)

        # Recent activity section
        activity_label = ctk.CTkLabel(
            self,
            text="Recent Activity",
            font=FONTS["subheading"],
            text_color=COLORS["text_primary"],
            anchor="w",
        )
        activity_label.pack(fill="x", padx=24, pady=(10, 8))

        # Activity list
        activity_frame = ctk.CTkFrame(self, fg_color=COLORS["bg_card"], corner_radius=8)
        activity_frame.pack(fill="both", expand=True, padx=24, pady=(0, 24))

        history = self.app_state.get("history", [])
        if not history:
            empty_label = ctk.CTkLabel(
                activity_frame,
                text="No activity yet. Start by analyzing a password or identifying a hash.",
                font=FONTS["body"],
                text_color=COLORS["text_muted"],
            )
            empty_label.pack(expand=True)
        else:
            # Show last 10 entries
            for entry in history[-10:][::-1]:
                self._create_activity_row(activity_frame, entry)

    def _create_stat_card(self, parent, title, value, col, value_color=None):
        """Create a stats card widget."""
        card = ctk.CTkFrame(parent, fg_color=COLORS["bg_card"], corner_radius=8)
        card.grid(row=0, column=col, padx=6, pady=4, sticky="nsew")

        val_label = ctk.CTkLabel(
            card,
            text=value,
            font=("Segoe UI", 28, "bold"),
            text_color=value_color or COLORS["accent"],
        )
        val_label.pack(padx=16, pady=(16, 4))

        title_label = ctk.CTkLabel(
            card,
            text=title,
            font=FONTS["small"],
            text_color=COLORS["text_secondary"],
        )
        title_label.pack(padx=16, pady=(0, 16))

    def _create_activity_row(self, parent, entry):
        """Render a single activity entry."""
        row = ctk.CTkFrame(parent, fg_color="transparent", height=36)
        row.pack(fill="x", padx=12, pady=4)

        timestamp = entry.get("time", "")
        action = entry.get("action", "Unknown action")
        detail = entry.get("detail", "")

        time_label = ctk.CTkLabel(
            row,
            text=timestamp,
            font=FONTS["mono_small"],
            text_color=COLORS["text_muted"],
            width=140,
            anchor="w",
        )
        time_label.pack(side="left", padx=(4, 12))

        action_label = ctk.CTkLabel(
            row,
            text=f"{action}",
            font=FONTS["body"],
            text_color=COLORS["text_primary"],
            anchor="w",
        )
        action_label.pack(side="left", padx=(0, 8))

        if detail:
            detail_label = ctk.CTkLabel(
                row,
                text=detail,
                font=FONTS["small"],
                text_color=COLORS["text_secondary"],
                anchor="w",
            )
            detail_label.pack(side="left")

    def refresh(self):
        """Rebuild the dashboard to reflect new data."""
        for widget in self.winfo_children():
            widget.destroy()
        self._build_ui()
