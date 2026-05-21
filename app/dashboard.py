"""
Security Dashboard — main overview with score ring, stat cards,
risk breakdown, mini chart placeholder, and activity feed.

Uses skeleton loading states and animated progress for polish.

Author: Sahil Wade
"""

import customtkinter as ctk
from datetime import datetime
from app.theme import (
    COLORS, FONTS, DIMENSIONS, SPACING, TIMING,
    get_risk_color, get_status_style, lerp_color,
)


class DashboardView(ctk.CTkFrame):
    """Premium security dashboard with layered cards and live indicators."""

    def __init__(self, parent, app_state):
        super().__init__(parent, fg_color=COLORS["bg_primary"])
        self.app_state = app_state
        self._score_animated = False
        self._build_skeleton()
        # Simulate brief loading then render real content
        self.after(TIMING["normal"], self._build_ui)

    def _build_skeleton(self):
        """Show skeleton loading state briefly for polish."""
        self.skeleton = ctk.CTkFrame(self, fg_color="transparent")
        self.skeleton.pack(fill="both", expand=True, padx=SPACING["xl"], pady=SPACING["xl"])

        # Skeleton header bar
        skel_header = ctk.CTkFrame(
            self.skeleton, fg_color=COLORS["bg_tertiary"],
            height=28, corner_radius=6,
        )
        skel_header.pack(fill="x", pady=(0, SPACING["lg"]))

        # Skeleton stat row
        skel_row = ctk.CTkFrame(self.skeleton, fg_color="transparent")
        skel_row.pack(fill="x", pady=(0, SPACING["lg"]))
        skel_row.columnconfigure((0, 1, 2, 3), weight=1)
        for i in range(4):
            skel_card = ctk.CTkFrame(
                skel_row, fg_color=COLORS["bg_tertiary"],
                height=90, corner_radius=DIMENSIONS["card_radius"],
            )
            skel_card.grid(row=0, column=i, padx=SPACING["sm"], sticky="nsew")

        # Skeleton content block
        skel_block = ctk.CTkFrame(
            self.skeleton, fg_color=COLORS["bg_tertiary"],
            height=200, corner_radius=DIMENSIONS["card_radius"],
        )
        skel_block.pack(fill="x", pady=(0, SPACING["lg"]))

    def _build_ui(self):
        """Render the full dashboard after skeleton completes."""
        if hasattr(self, 'skeleton'):
            self.skeleton.destroy()

        # Scrollable content
        self.scroll = ctk.CTkScrollableFrame(
            self, fg_color="transparent",
            scrollbar_button_color=COLORS["border"],
            scrollbar_button_hover_color=COLORS["border_muted"],
        )
        self.scroll.pack(fill="both", expand=True)
        c = self.scroll

        # ── Header ──
        header = ctk.CTkFrame(c, fg_color="transparent")
        header.pack(fill="x", padx=SPACING["xl"], pady=(SPACING["xl"], SPACING["xs"]))

        ctk.CTkLabel(
            header, text="Security Dashboard",
            font=FONTS["heading"], text_color=COLORS["text_primary"],
        ).pack(side="left")

        # Live timestamp badge
        now = datetime.now().strftime("%b %d, %Y • %H:%M")
        ts_badge = ctk.CTkFrame(header, fg_color=COLORS["bg_tertiary"], corner_radius=6)
        ts_badge.pack(side="right")
        ctk.CTkLabel(
            ts_badge, text=f"  {now}  ",
            font=FONTS["tiny"], text_color=COLORS["text_secondary"],
        ).pack(padx=6, pady=4)

        ctk.CTkLabel(
            c, text="Real-time overview of local password security audits",
            font=FONTS["small"], text_color=COLORS["text_muted"], anchor="w",
        ).pack(fill="x", padx=SPACING["xl"], pady=(0, SPACING["lg"]))

        # ── Stat Cards Row ──
        stats_frame = ctk.CTkFrame(c, fg_color="transparent")
        stats_frame.pack(fill="x", padx=SPACING["xl"], pady=(0, SPACING["lg"]))
        stats_frame.columnconfigure((0, 1, 2, 3), weight=1)

        stats = self.app_state.get("stats", {})

        cards_data = [
            (str(stats.get("passwords_analyzed", 0)), "Analyzed", "🔑", COLORS["accent"]),
            (str(stats.get("weak_found", 0)), "Weak Found", "⚠", COLORS["error"] if stats.get("weak_found", 0) > 0 else COLORS["text_muted"]),
            (str(stats.get("hashes_identified", 0)), "Hashes ID'd", "❋", COLORS["chart_purple"]),
            (str(stats.get("reports_generated", 0)), "Reports", "◧", COLORS["chart_green"]),
        ]

        for i, (value, label, icon, accent) in enumerate(cards_data):
            self._stat_card(stats_frame, i, value, label, icon, accent)

        # ── Middle Row: Score + Risk ──
        mid = ctk.CTkFrame(c, fg_color="transparent")
        mid.pack(fill="x", padx=SPACING["xl"], pady=(0, SPACING["lg"]))
        mid.columnconfigure(0, weight=3)
        mid.columnconfigure(1, weight=2)

        self._score_card(mid)
        self._risk_card(mid)

        # ── Mini Chart Placeholder ──
        self._chart_placeholder(c)

        # ── Activity Feed ──
        self._activity_feed(c)

    # ─────────────────────────────
    # STAT CARD
    # ─────────────────────────────

    def _stat_card(self, parent, col, value, label, icon, accent):
        card = ctk.CTkFrame(
            parent, fg_color=COLORS["bg_card"],
            corner_radius=DIMENSIONS["card_radius"],
            border_width=DIMENSIONS["card_border_width"],
            border_color=COLORS["border"],
        )
        card.grid(row=0, column=col, padx=SPACING["xs"], sticky="nsew")

        inner = ctk.CTkFrame(card, fg_color="transparent")
        inner.pack(fill="both", padx=SPACING["lg"], pady=SPACING["lg"])

        # Icon row
        icon_row = ctk.CTkFrame(inner, fg_color="transparent")
        icon_row.pack(fill="x", pady=(0, SPACING["sm"]))

        icon_bg = ctk.CTkFrame(
            icon_row, fg_color=accent + "18",
            width=28, height=28, corner_radius=6,
        )
        icon_bg.pack(side="left")
        icon_bg.pack_propagate(False)
        ctk.CTkLabel(
            icon_bg, text=icon, font=("Segoe UI", 13), text_color=accent,
        ).place(relx=0.5, rely=0.5, anchor="center")

        ctk.CTkLabel(
            icon_row, text=label,
            font=FONTS["small"], text_color=COLORS["text_secondary"],
        ).pack(side="left", padx=(SPACING["sm"], 0))

        # Value
        ctk.CTkLabel(
            inner, text=value,
            font=FONTS["stat_large"], text_color=COLORS["text_primary"], anchor="w",
        ).pack(anchor="w", pady=(SPACING["xs"], 0))

    # ─────────────────────────────
    # SECURITY SCORE CARD
    # ─────────────────────────────

    def _score_card(self, parent):
        card = ctk.CTkFrame(
            parent, fg_color=COLORS["bg_card"],
            corner_radius=DIMENSIONS["card_radius"],
            border_width=DIMENSIONS["card_border_width"],
            border_color=COLORS["border"],
        )
        card.grid(row=0, column=0, padx=(0, SPACING["sm"]), sticky="nsew")

        inner = ctk.CTkFrame(card, fg_color="transparent")
        inner.pack(fill="both", padx=SPACING["xl"], pady=SPACING["xl"])

        # Header
        hdr = ctk.CTkFrame(inner, fg_color="transparent")
        hdr.pack(fill="x", pady=(0, SPACING["lg"]))

        ctk.CTkLabel(
            hdr, text="Security Score",
            font=FONTS["subheading"], text_color=COLORS["text_primary"],
        ).pack(side="left")

        ctk.CTkLabel(
            hdr, text="Session",
            font=FONTS["tiny"], text_color=COLORS["text_muted"],
        ).pack(side="right")

        # Calculate score
        stats = self.app_state.get("stats", {})
        total = stats.get("passwords_analyzed", 0)
        weak = stats.get("weak_found", 0)

        if total == 0:
            score = 0
            level = "unknown"
            desc = "Analyze passwords to generate a security score."
        else:
            ratio = weak / total
            if ratio > 0.5:
                score, level = 22, "critical"
            elif ratio > 0.3:
                score, level = 44, "high"
            elif ratio > 0.15:
                score, level = 68, "moderate"
            else:
                score, level = 91, "low"
            desc = f"{total} credentials audited — {weak} rated weak or compromised"

        score_color = get_risk_color(level) if level != "low" else COLORS["success"]

        # Score display row
        score_row = ctk.CTkFrame(inner, fg_color="transparent")
        score_row.pack(fill="x", pady=(0, SPACING["md"]))

        # Large number
        ctk.CTkLabel(
            score_row, text=str(score),
            font=FONTS["score_display"], text_color=score_color,
        ).pack(side="left")

        # Meta column
        meta = ctk.CTkFrame(score_row, fg_color="transparent")
        meta.pack(side="left", padx=(SPACING["md"], 0))

        ctk.CTkLabel(
            meta, text="/ 100",
            font=FONTS["score_unit"], text_color=COLORS["text_muted"],
        ).pack(anchor="w")

        # Risk badge
        badge_key = (
            "critical" if level in ("critical",) else
            "error" if level == "high" else
            "warning" if level == "moderate" else
            "success" if level == "low" else "neutral"
        )
        style = get_status_style(badge_key)
        badge = ctk.CTkFrame(meta, fg_color=style["bg"], corner_radius=DIMENSIONS["badge_radius"])
        badge.pack(anchor="w", pady=(SPACING["xs"], 0))
        ctk.CTkLabel(
            badge, text=f" {level.upper()} RISK ",
            font=FONTS["badge"], text_color=style["text"],
        ).pack(padx=6, pady=2)

        # Progress bar
        self._score_progress = ctk.CTkProgressBar(
            inner, progress_color=score_color,
            fg_color=COLORS["progress_bg"],
            height=DIMENSIONS["progress_height_lg"],
            corner_radius=DIMENSIONS["progress_radius"],
        )
        self._score_progress.pack(fill="x", pady=(0, SPACING["md"]))
        self._score_progress.set(0)

        # Animate the progress bar
        self._animate_progress(score / 100, score_color)

        # Description
        ctk.CTkLabel(
            inner, text=desc,
            font=FONTS["small"], text_color=COLORS["text_secondary"],
            anchor="w", wraplength=340,
        ).pack(fill="x")

    def _animate_progress(self, target: float, color: str):
        """Smoothly animate the score progress bar."""
        self._anim_target = target
        self._anim_current = 0.0
        self._anim_step()

    def _anim_step(self):
        if self._anim_current < self._anim_target:
            self._anim_current = min(self._anim_current + 0.03, self._anim_target)
            try:
                self._score_progress.set(self._anim_current)
                self.after(16, self._anim_step)  # ~60fps
            except Exception:
                pass

    # ─────────────────────────────
    # RISK BREAKDOWN
    # ─────────────────────────────

    def _risk_card(self, parent):
        card = ctk.CTkFrame(
            parent, fg_color=COLORS["bg_card"],
            corner_radius=DIMENSIONS["card_radius"],
            border_width=DIMENSIONS["card_border_width"],
            border_color=COLORS["border"],
        )
        card.grid(row=0, column=1, padx=(SPACING["sm"], 0), sticky="nsew")

        inner = ctk.CTkFrame(card, fg_color="transparent")
        inner.pack(fill="both", padx=SPACING["lg"], pady=SPACING["xl"])

        ctk.CTkLabel(
            inner, text="Risk Breakdown",
            font=FONTS["subheading"], text_color=COLORS["text_primary"], anchor="w",
        ).pack(fill="x", pady=(0, SPACING["lg"]))

        stats = self.app_state.get("stats", {})
        total = stats.get("passwords_analyzed", 0)
        weak = stats.get("weak_found", 0)
        strong = max(total - weak, 0)

        items = [
            ("Weak / Compromised", weak, COLORS["error"]),
            ("Strong / Secure", strong, COLORS["success"]),
            ("Total Audited", total, COLORS["accent"]),
            ("Hashes Identified", stats.get("hashes_identified", 0), COLORS["chart_purple"]),
        ]

        for label, count, color in items:
            row = ctk.CTkFrame(inner, fg_color="transparent")
            row.pack(fill="x", pady=SPACING["xs"])

            dot = ctk.CTkFrame(
                row, fg_color=color,
                width=DIMENSIONS["dot_size"], height=DIMENSIONS["dot_size"],
                corner_radius=DIMENSIONS["dot_radius"],
            )
            dot.pack(side="left", padx=(0, SPACING["sm"]))

            ctk.CTkLabel(
                row, text=label,
                font=FONTS["small"], text_color=COLORS["text_secondary"],
            ).pack(side="left")

            ctk.CTkLabel(
                row, text=str(count),
                font=FONTS["small_bold"], text_color=COLORS["text_primary"],
            ).pack(side="right")

        # Divider + tip
        ctk.CTkFrame(inner, fg_color=COLORS["divider"], height=1).pack(fill="x", pady=SPACING["md"])

        ctk.CTkLabel(
            inner,
            text="💡 Use passphrases with 14+ characters for optimal security",
            font=FONTS["tiny"], text_color=COLORS["text_muted"],
            anchor="w", wraplength=200,
        ).pack(fill="x")

    # ─────────────────────────────
    # MINI CHART PLACEHOLDER
    # ─────────────────────────────

    def _chart_placeholder(self, parent):
        """Strength distribution mini-chart (visual placeholder)."""
        card = ctk.CTkFrame(
            parent, fg_color=COLORS["bg_card"],
            corner_radius=DIMENSIONS["card_radius"],
            border_width=DIMENSIONS["card_border_width"],
            border_color=COLORS["border"],
        )
        card.pack(fill="x", padx=SPACING["xl"], pady=(0, SPACING["lg"]))

        inner = ctk.CTkFrame(card, fg_color="transparent")
        inner.pack(fill="x", padx=SPACING["xl"], pady=SPACING["lg"])

        hdr = ctk.CTkFrame(inner, fg_color="transparent")
        hdr.pack(fill="x", pady=(0, SPACING["md"]))

        ctk.CTkLabel(
            hdr, text="Strength Distribution",
            font=FONTS["subheading"], text_color=COLORS["text_primary"],
        ).pack(side="left")

        ctk.CTkLabel(
            hdr, text="Last session",
            font=FONTS["tiny"], text_color=COLORS["text_muted"],
        ).pack(side="right")

        # Simple bar chart using frames
        chart_frame = ctk.CTkFrame(inner, fg_color="transparent", height=60)
        chart_frame.pack(fill="x")
        chart_frame.pack_propagate(False)

        stats = self.app_state.get("stats", {})
        total = max(stats.get("passwords_analyzed", 0), 1)
        weak = stats.get("weak_found", 0)
        strong = total - weak

        # Stacked horizontal bar
        bar_bg = ctk.CTkFrame(
            chart_frame, fg_color=COLORS["progress_bg"],
            height=24, corner_radius=6,
        )
        bar_bg.pack(fill="x", pady=SPACING["lg"])

        if total > 0 and stats.get("passwords_analyzed", 0) > 0:
            weak_pct = weak / total
            strong_pct = strong / total

            bar_container = ctk.CTkFrame(bar_bg, fg_color="transparent")
            bar_container.place(relx=0, rely=0, relwidth=1, relheight=1)

            if weak_pct > 0:
                weak_bar = ctk.CTkFrame(
                    bar_container, fg_color=COLORS["error"],
                    corner_radius=6,
                )
                weak_bar.place(relx=0, rely=0.1, relwidth=weak_pct, relheight=0.8)

            if strong_pct > 0:
                strong_bar = ctk.CTkFrame(
                    bar_container, fg_color=COLORS["success"],
                    corner_radius=6,
                )
                strong_bar.place(relx=weak_pct, rely=0.1, relwidth=strong_pct, relheight=0.8)

        # Legend
        legend = ctk.CTkFrame(inner, fg_color="transparent")
        legend.pack(fill="x", pady=(SPACING["sm"], 0))

        for lbl, color in [("Weak", COLORS["error"]), ("Strong", COLORS["success"]), ("Unscored", COLORS["progress_bg"])]:
            item = ctk.CTkFrame(legend, fg_color="transparent")
            item.pack(side="left", padx=(0, SPACING["lg"]))
            ctk.CTkFrame(item, fg_color=color, width=8, height=8, corner_radius=2).pack(side="left", padx=(0, SPACING["xs"]))
            ctk.CTkLabel(item, text=lbl, font=FONTS["tiny"], text_color=COLORS["text_muted"]).pack(side="left")

    # ─────────────────────────────
    # ACTIVITY FEED
    # ─────────────────────────────

    def _activity_feed(self, parent):
        section = ctk.CTkFrame(parent, fg_color="transparent")
        section.pack(fill="x", padx=SPACING["xl"], pady=(0, SPACING["xl"]))

        # Header
        hdr = ctk.CTkFrame(section, fg_color="transparent")
        hdr.pack(fill="x", pady=(0, SPACING["md"]))

        ctk.CTkLabel(
            hdr, text="Activity Feed",
            font=FONTS["subheading"], text_color=COLORS["text_primary"],
        ).pack(side="left")

        history = self.app_state.get("history", [])
        badge = ctk.CTkFrame(hdr, fg_color=COLORS["bg_tertiary"], corner_radius=DIMENSIONS["badge_radius"])
        badge.pack(side="left", padx=(SPACING["sm"], 0))
        ctk.CTkLabel(
            badge, text=f" {len(history)} events ",
            font=FONTS["badge"], text_color=COLORS["text_secondary"],
        ).pack(padx=4, pady=2)

        # Card
        card = ctk.CTkFrame(
            section, fg_color=COLORS["bg_card"],
            corner_radius=DIMENSIONS["card_radius"],
            border_width=DIMENSIONS["card_border_width"],
            border_color=COLORS["border"],
        )
        card.pack(fill="x")

        if not history:
            empty = ctk.CTkFrame(card, fg_color="transparent")
            empty.pack(padx=SPACING["xl"], pady=SPACING["xxl"])

            ctk.CTkLabel(
                empty, text="No activity yet",
                font=FONTS["body_medium"], text_color=COLORS["text_secondary"],
            ).pack()
            ctk.CTkLabel(
                empty,
                text="Analyze a password or identify a hash to populate this feed.",
                font=FONTS["small"], text_color=COLORS["text_muted"],
            ).pack(pady=(SPACING["xs"], 0))
        else:
            for i, entry in enumerate(history[-8:][::-1]):
                self._activity_row(card, entry, is_last=(i == min(7, len(history) - 1)))

    def _activity_row(self, parent, entry, is_last=False):
        row = ctk.CTkFrame(parent, fg_color="transparent")
        row.pack(fill="x", padx=SPACING["lg"], pady=(SPACING["md"], 0 if not is_last else SPACING["md"]))

        # Dot color based on action
        detail = entry.get("detail", "").lower()
        if "weak" in detail:
            dot_color = COLORS["error"]
        elif "found" in detail or "strong" in detail:
            dot_color = COLORS["success"]
        elif "report" in entry.get("action", "").lower():
            dot_color = COLORS["chart_green"]
        else:
            dot_color = COLORS["accent"]

        dot = ctk.CTkFrame(
            row, fg_color=dot_color,
            width=6, height=6, corner_radius=3,
        )
        dot.pack(side="left", padx=(0, SPACING["md"]), pady=4)

        # Text content
        content = ctk.CTkFrame(row, fg_color="transparent")
        content.pack(side="left", fill="x", expand=True)

        ctk.CTkLabel(
            content, text=entry.get("action", ""),
            font=FONTS["body"], text_color=COLORS["text_primary"], anchor="w",
        ).pack(anchor="w")

        if entry.get("detail"):
            ctk.CTkLabel(
                content, text=entry["detail"],
                font=FONTS["small"], text_color=COLORS["text_secondary"], anchor="w",
            ).pack(anchor="w")

        # Timestamp
        ctk.CTkLabel(
            row, text=entry.get("time", ""),
            font=FONTS["mono_tiny"], text_color=COLORS["text_muted"],
        ).pack(side="right")

        if not is_last:
            ctk.CTkFrame(parent, fg_color=COLORS["divider"], height=1).pack(fill="x", padx=SPACING["lg"])

    def refresh(self):
        """Full rebuild."""
        for w in self.winfo_children():
            w.destroy()
        self._build_skeleton()
        self.after(TIMING["fast"], self._build_ui)
