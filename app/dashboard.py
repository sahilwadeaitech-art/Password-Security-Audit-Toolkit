"""
Dashboard view — main overview screen with security stats, risk indicators,
recent activity feed, and visual analytics.

Author: Sahil Wade
"""

import customtkinter as ctk
from datetime import datetime
from app.theme import (
    COLORS, FONTS, DIMENSIONS, SPACING,
    get_risk_color, get_status_style,
)


class DashboardView(ctk.CTkFrame):
    """Premium security dashboard with stats, risk overview, and activity feed."""

    def __init__(self, parent, app_state):
        super().__init__(parent, fg_color=COLORS["bg_primary"])
        self.app_state = app_state
        self._build_ui()

    def _build_ui(self):
        # Scrollable container for dashboard content
        self.scroll = ctk.CTkScrollableFrame(
            self, fg_color="transparent",
            scrollbar_button_color=COLORS["border"],
            scrollbar_button_hover_color=COLORS["border_muted"],
        )
        self.scroll.pack(fill="both", expand=True)

        content = self.scroll

        # === Header Section ===
        header_frame = ctk.CTkFrame(content, fg_color="transparent")
        header_frame.pack(fill="x", padx=SPACING["xl"], pady=(SPACING["xl"], SPACING["sm"]))

        ctk.CTkLabel(
            header_frame, text="Security Dashboard",
            font=FONTS["heading"], text_color=COLORS["text_primary"], anchor="w",
        ).pack(side="left")

        # Timestamp badge
        now = datetime.now().strftime("%b %d, %Y • %H:%M")
        time_badge = ctk.CTkFrame(header_frame, fg_color=COLORS["bg_tertiary"], corner_radius=6)
        time_badge.pack(side="right")
        ctk.CTkLabel(
            time_badge, text=f"  {now}  ",
            font=FONTS["tiny"], text_color=COLORS["text_secondary"],
        ).pack(padx=8, pady=4)

        # Subtitle
        ctk.CTkLabel(
            content, text="Overview of local password security audit activity",
            font=FONTS["small"], text_color=COLORS["text_secondary"], anchor="w",
        ).pack(fill="x", padx=SPACING["xl"], pady=(0, SPACING["lg"]))

        # === Stats Cards Row ===
        stats_row = ctk.CTkFrame(content, fg_color="transparent")
        stats_row.pack(fill="x", padx=SPACING["xl"], pady=(0, SPACING["lg"]))
        stats_row.columnconfigure((0, 1, 2, 3), weight=1)

        stats = self.app_state.get("stats", {})

        self._create_stat_card(
            stats_row, col=0,
            value=str(stats.get("passwords_analyzed", 0)),
            label="Passwords Analyzed",
            icon="🔑",
            accent=COLORS["accent"],
        )
        self._create_stat_card(
            stats_row, col=1,
            value=str(stats.get("weak_found", 0)),
            label="Weak Found",
            icon="⚠",
            accent=COLORS["warning"] if stats.get("weak_found", 0) > 0 else COLORS["text_muted"],
        )
        self._create_stat_card(
            stats_row, col=2,
            value=str(stats.get("hashes_identified", 0)),
            label="Hashes Identified",
            icon="#",
            accent=COLORS["chart_purple"],
        )
        self._create_stat_card(
            stats_row, col=3,
            value=str(stats.get("reports_generated", 0)),
            label="Reports Exported",
            icon="📄",
            accent=COLORS["success"],
        )

        # === Security Score + Risk Panel (side by side) ===
        middle_row = ctk.CTkFrame(content, fg_color="transparent")
        middle_row.pack(fill="x", padx=SPACING["xl"], pady=(0, SPACING["lg"]))
        middle_row.columnconfigure(0, weight=2)
        middle_row.columnconfigure(1, weight=1)

        self._create_security_score_card(middle_row)
        self._create_risk_panel(middle_row)

        # === Recent Activity ===
        self._create_activity_section(content)

    def _create_stat_card(self, parent, col, value, label, icon, accent):
        """Create a modern stat card with icon and accent color."""
        card = ctk.CTkFrame(
            parent, fg_color=COLORS["bg_card"],
            corner_radius=DIMENSIONS["card_radius"],
        )
        card.grid(row=0, column=col, padx=SPACING["sm"], pady=SPACING["xs"], sticky="nsew")

        inner = ctk.CTkFrame(card, fg_color="transparent")
        inner.pack(fill="both", padx=SPACING["lg"], pady=SPACING["lg"])

        # Icon + label row
        top_row = ctk.CTkFrame(inner, fg_color="transparent")
        top_row.pack(fill="x", pady=(0, SPACING["sm"]))

        ctk.CTkLabel(
            top_row, text=icon, font=("Segoe UI", 14),
            text_color=accent,
        ).pack(side="left")

        ctk.CTkLabel(
            top_row, text=f"  {label}",
            font=FONTS["small"], text_color=COLORS["text_secondary"],
        ).pack(side="left")

        # Large value
        ctk.CTkLabel(
            inner, text=value,
            font=FONTS["stat_large"], text_color=COLORS["text_primary"], anchor="w",
        ).pack(anchor="w")

        # Accent bottom strip
        strip = ctk.CTkFrame(card, fg_color=accent, height=3, corner_radius=2)
        strip.pack(fill="x", side="bottom", padx=SPACING["lg"], pady=(0, 2))

    def _create_security_score_card(self, parent):
        """Create the security score overview card with visual indicator."""
        card = ctk.CTkFrame(
            parent, fg_color=COLORS["bg_card"],
            corner_radius=DIMENSIONS["card_radius"],
        )
        card.grid(row=0, column=0, padx=(0, SPACING["sm"]), sticky="nsew")

        inner = ctk.CTkFrame(card, fg_color="transparent")
        inner.pack(fill="both", padx=SPACING["xl"], pady=SPACING["xl"])

        # Header
        ctk.CTkLabel(
            inner, text="Security Score",
            font=FONTS["subheading"], text_color=COLORS["text_primary"], anchor="w",
        ).pack(fill="x", pady=(0, SPACING["md"]))

        # Score calculation
        stats = self.app_state.get("stats", {})
        total = stats.get("passwords_analyzed", 0)
        weak = stats.get("weak_found", 0)

        if total == 0:
            score = 0
            level = "unknown"
            description = "No audits performed yet. Analyze some passwords to see your score."
        else:
            weak_ratio = weak / total
            if weak_ratio > 0.5:
                score = 25
                level = "critical"
            elif weak_ratio > 0.3:
                score = 45
                level = "high"
            elif weak_ratio > 0.1:
                score = 70
                level = "moderate"
            else:
                score = 92
                level = "low"
            description = f"{total} passwords audited • {weak} weak credentials detected"

        score_color = get_risk_color(level) if level != "low" else COLORS["success"]

        # Score display row
        score_row = ctk.CTkFrame(inner, fg_color="transparent")
        score_row.pack(fill="x", pady=(0, SPACING["md"]))

        ctk.CTkLabel(
            score_row, text=str(score),
            font=FONTS["score_display"], text_color=score_color,
        ).pack(side="left")

        score_meta = ctk.CTkFrame(score_row, fg_color="transparent")
        score_meta.pack(side="left", padx=(SPACING["md"], 0))

        ctk.CTkLabel(
            score_meta, text="/100",
            font=FONTS["body"], text_color=COLORS["text_muted"],
        ).pack(anchor="w")

        # Risk badge
        badge_style = get_status_style(
            "error" if level in ("critical", "high") else
            "warning" if level == "moderate" else
            "success" if level == "low" else "neutral"
        )
        badge = ctk.CTkFrame(
            score_meta, fg_color=badge_style["bg"], corner_radius=4,
        )
        badge.pack(anchor="w", pady=(2, 0))
        ctk.CTkLabel(
            badge, text=f" {level.upper()} RISK ",
            font=FONTS["badge"], text_color=badge_style["text"],
        ).pack(padx=6, pady=2)

        # Progress bar
        progress_track = ctk.CTkProgressBar(
            inner, progress_color=score_color,
            fg_color=COLORS["progress_bg"], height=DIMENSIONS["progress_height"],
            corner_radius=3,
        )
        progress_track.pack(fill="x", pady=(0, SPACING["md"]))
        progress_track.set(score / 100)

        # Description
        ctk.CTkLabel(
            inner, text=description,
            font=FONTS["small"], text_color=COLORS["text_secondary"],
            anchor="w", wraplength=380,
        ).pack(fill="x")

    def _create_risk_panel(self, parent):
        """Create the risk breakdown mini-panel."""
        card = ctk.CTkFrame(
            parent, fg_color=COLORS["bg_card"],
            corner_radius=DIMENSIONS["card_radius"],
        )
        card.grid(row=0, column=1, padx=(SPACING["sm"], 0), sticky="nsew")

        inner = ctk.CTkFrame(card, fg_color="transparent")
        inner.pack(fill="both", padx=SPACING["lg"], pady=SPACING["xl"])

        ctk.CTkLabel(
            inner, text="Risk Breakdown",
            font=FONTS["subheading"], text_color=COLORS["text_primary"], anchor="w",
        ).pack(fill="x", pady=(0, SPACING["lg"]))

        stats = self.app_state.get("stats", {})
        total = max(stats.get("passwords_analyzed", 0), 1)
        weak = stats.get("weak_found", 0)
        strong = total - weak if total > 0 else 0

        # Risk items
        risk_items = [
            ("Weak / Compromised", weak, COLORS["error"]),
            ("Strong / Secure", strong, COLORS["success"]),
            ("Total Audited", stats.get("passwords_analyzed", 0), COLORS["accent"]),
        ]

        for label, count, color in risk_items:
            item_frame = ctk.CTkFrame(inner, fg_color="transparent")
            item_frame.pack(fill="x", pady=SPACING["xs"])

            # Color dot
            dot = ctk.CTkFrame(item_frame, fg_color=color, width=8, height=8, corner_radius=4)
            dot.pack(side="left", padx=(0, SPACING["sm"]))

            ctk.CTkLabel(
                item_frame, text=label,
                font=FONTS["small"], text_color=COLORS["text_secondary"],
            ).pack(side="left")

            ctk.CTkLabel(
                item_frame, text=str(count),
                font=FONTS["small_bold"], text_color=COLORS["text_primary"],
            ).pack(side="right")

        # Divider
        ctk.CTkFrame(
            inner, fg_color=COLORS["divider"], height=1,
        ).pack(fill="x", pady=SPACING["md"])

        # Quick tip
        ctk.CTkLabel(
            inner,
            text="💡 Tip: Use passphrases with 12+ characters for stronger credentials",
            font=FONTS["tiny"], text_color=COLORS["text_muted"],
            anchor="w", wraplength=200,
        ).pack(fill="x")

    def _create_activity_section(self, parent):
        """Create the recent activity feed with timestamps and status indicators."""
        section = ctk.CTkFrame(parent, fg_color="transparent")
        section.pack(fill="x", padx=SPACING["xl"], pady=(0, SPACING["xl"]))

        # Section header
        header_row = ctk.CTkFrame(section, fg_color="transparent")
        header_row.pack(fill="x", pady=(0, SPACING["md"]))

        ctk.CTkLabel(
            header_row, text="Recent Activity",
            font=FONTS["subheading"], text_color=COLORS["text_primary"],
        ).pack(side="left")

        history = self.app_state.get("history", [])
        count_badge = ctk.CTkFrame(header_row, fg_color=COLORS["bg_tertiary"], corner_radius=4)
        count_badge.pack(side="left", padx=(SPACING["sm"], 0))
        ctk.CTkLabel(
            count_badge, text=f" {len(history)} ",
            font=FONTS["badge"], text_color=COLORS["text_secondary"],
        ).pack(padx=4, pady=2)

        # Activity list card
        activity_card = ctk.CTkFrame(
            section, fg_color=COLORS["bg_card"],
            corner_radius=DIMENSIONS["card_radius"],
        )
        activity_card.pack(fill="x")

        if not history:
            # Empty state
            empty_frame = ctk.CTkFrame(activity_card, fg_color="transparent")
            empty_frame.pack(fill="x", padx=SPACING["xl"], pady=SPACING["xxl"])

            ctk.CTkLabel(
                empty_frame, text="No activity yet",
                font=FONTS["body_medium"], text_color=COLORS["text_secondary"],
            ).pack()

            ctk.CTkLabel(
                empty_frame,
                text="Start by analyzing a password or identifying a hash to see your activity here.",
                font=FONTS["small"], text_color=COLORS["text_muted"],
            ).pack(pady=(SPACING["xs"], 0))
        else:
            # Show last 8 entries, newest first
            for i, entry in enumerate(history[-8:][::-1]):
                self._create_activity_row(activity_card, entry, is_last=(i == min(7, len(history) - 1)))

    def _create_activity_row(self, parent, entry, is_last=False):
        """Render a single activity entry with status dot and timestamp."""
        row = ctk.CTkFrame(parent, fg_color="transparent")
        row.pack(fill="x", padx=SPACING["lg"], pady=(SPACING["md"], 0 if not is_last else SPACING["md"]))

        # Status dot based on action type
        action = entry.get("action", "")
        if "weak" in entry.get("detail", "").lower() or "weak" in action.lower():
            dot_color = COLORS["warning"]
        elif "found" in entry.get("detail", "").lower():
            dot_color = COLORS["success"]
        else:
            dot_color = COLORS["accent"]

        dot = ctk.CTkFrame(row, fg_color=dot_color, width=6, height=6, corner_radius=3)
        dot.pack(side="left", padx=(0, SPACING["md"]), pady=2)

        # Content
        content_frame = ctk.CTkFrame(row, fg_color="transparent")
        content_frame.pack(side="left", fill="x", expand=True)

        ctk.CTkLabel(
            content_frame, text=action,
            font=FONTS["body"], text_color=COLORS["text_primary"], anchor="w",
        ).pack(anchor="w")

        if entry.get("detail"):
            ctk.CTkLabel(
                content_frame, text=entry["detail"],
                font=FONTS["small"], text_color=COLORS["text_secondary"], anchor="w",
            ).pack(anchor="w")

        # Timestamp
        ctk.CTkLabel(
            row, text=entry.get("time", ""),
            font=FONTS["mono_small"], text_color=COLORS["text_muted"],
        ).pack(side="right")

        # Divider (unless last)
        if not is_last:
            ctk.CTkFrame(
                parent, fg_color=COLORS["divider"], height=1,
            ).pack(fill="x", padx=SPACING["lg"])

    def refresh(self):
        """Rebuild the dashboard to reflect updated data."""
        for widget in self.winfo_children():
            widget.destroy()
        self._build_ui()
