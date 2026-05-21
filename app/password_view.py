"""
Password Strength Analysis view.
Modern layout with score display, character composition cards,
issues/recommendations panels, and polished interactions.

Author: Sahil Wade
"""

import customtkinter as ctk
from datetime import datetime
from app.theme import (
    COLORS, FONTS, DIMENSIONS, SPACING,
    get_rating_color, get_status_style,
)
from core.strength_analyzer import analyze_password


class PasswordAnalysisView(ctk.CTkFrame):
    """Premium password strength analysis interface."""

    def __init__(self, parent, app_state):
        super().__init__(parent, fg_color=COLORS["bg_primary"])
        self.app_state = app_state
        self._build_ui()

    def _build_ui(self):
        # Scrollable content
        self.scroll = ctk.CTkScrollableFrame(
            self, fg_color="transparent",
            scrollbar_button_color=COLORS["border"],
            scrollbar_button_hover_color=COLORS["border_muted"],
        )
        self.scroll.pack(fill="both", expand=True)
        content = self.scroll

        # === Header ===
        header_frame = ctk.CTkFrame(content, fg_color="transparent")
        header_frame.pack(fill="x", padx=SPACING["xl"], pady=(SPACING["xl"], SPACING["xs"]))

        ctk.CTkLabel(
            header_frame, text="Password Strength Analyzer",
            font=FONTS["heading"], text_color=COLORS["text_primary"], anchor="w",
        ).pack(side="left")

        # Info badge
        info_badge = ctk.CTkFrame(header_frame, fg_color=COLORS["bg_tertiary"], corner_radius=6)
        info_badge.pack(side="right")
        ctk.CTkLabel(
            info_badge, text="  Entropy-based scoring  ",
            font=FONTS["tiny"], text_color=COLORS["text_secondary"],
        ).pack(padx=6, pady=4)

        ctk.CTkLabel(
            content,
            text="Evaluate password security based on entropy, pattern detection, and known weaknesses",
            font=FONTS["small"], text_color=COLORS["text_secondary"], anchor="w",
        ).pack(fill="x", padx=SPACING["xl"], pady=(0, SPACING["lg"]))

        # === Input Card ===
        input_card = ctk.CTkFrame(
            content, fg_color=COLORS["bg_card"],
            corner_radius=DIMENSIONS["card_radius"],
        )
        input_card.pack(fill="x", padx=SPACING["xl"], pady=(0, SPACING["lg"]))

        input_inner = ctk.CTkFrame(input_card, fg_color="transparent")
        input_inner.pack(fill="x", padx=SPACING["xl"], pady=SPACING["xl"])

        # Label
        ctk.CTkLabel(
            input_inner, text="Enter password to analyze",
            font=FONTS["body_medium"], text_color=COLORS["text_primary"], anchor="w",
        ).pack(fill="x", pady=(0, SPACING["sm"]))

        # Input row
        entry_row = ctk.CTkFrame(input_inner, fg_color="transparent")
        entry_row.pack(fill="x", pady=(0, SPACING["md"]))

        self.password_entry = ctk.CTkEntry(
            entry_row,
            placeholder_text="Type or paste a password...",
            font=FONTS["mono"],
            height=DIMENSIONS["input_height"],
            fg_color=COLORS["bg_input"],
            border_color=COLORS["border_muted"],
            border_width=1,
            text_color=COLORS["text_primary"],
            corner_radius=DIMENSIONS["input_radius"],
            show="•",
        )
        self.password_entry.pack(side="left", fill="x", expand=True, padx=(0, SPACING["sm"]))
        self.password_entry.bind("<Return>", lambda e: self._analyze())

        # Visibility toggle
        self.show_var = ctk.BooleanVar(value=False)
        show_btn = ctk.CTkCheckBox(
            entry_row, text="Show",
            variable=self.show_var, command=self._toggle_visibility,
            font=FONTS["small"], text_color=COLORS["text_secondary"],
            checkbox_width=16, checkbox_height=16, corner_radius=4,
            border_color=COLORS["border_muted"],
            hover_color=COLORS["bg_hover"],
            fg_color=COLORS["accent"],
        )
        show_btn.pack(side="left", padx=(0, SPACING["md"]))

        # Analyze button
        analyze_btn = ctk.CTkButton(
            entry_row, text="Analyze",
            command=self._analyze,
            font=FONTS["body_medium"],
            fg_color=COLORS["accent"],
            hover_color=COLORS["accent_hover"],
            height=DIMENSIONS["button_height"],
            corner_radius=DIMENSIONS["button_radius"],
            width=110,
        )
        analyze_btn.pack(side="right")

        # Hint text
        ctk.CTkLabel(
            input_inner,
            text="Your password is analyzed locally and never stored or transmitted.",
            font=FONTS["tiny"], text_color=COLORS["text_muted"], anchor="w",
        ).pack(fill="x")

        # === Results Area ===
        self.results_frame = ctk.CTkFrame(content, fg_color="transparent")
        self.results_frame.pack(fill="both", expand=True, padx=SPACING["xl"], pady=(0, SPACING["xl"]))

        # Placeholder
        self._show_placeholder()

    def _show_placeholder(self):
        """Show empty state placeholder."""
        for w in self.results_frame.winfo_children():
            w.destroy()

        placeholder = ctk.CTkFrame(
            self.results_frame, fg_color=COLORS["bg_card"],
            corner_radius=DIMENSIONS["card_radius"],
        )
        placeholder.pack(fill="x", pady=SPACING["xl"])

        inner = ctk.CTkFrame(placeholder, fg_color="transparent")
        inner.pack(padx=SPACING["xxl"], pady=SPACING["xxl"])

        ctk.CTkLabel(
            inner, text="🔐",
            font=("Segoe UI", 28),
        ).pack(pady=(0, SPACING["md"]))

        ctk.CTkLabel(
            inner, text="Ready to analyze",
            font=FONTS["subheading"], text_color=COLORS["text_secondary"],
        ).pack()

        ctk.CTkLabel(
            inner, text="Enter a password above to see detailed strength analysis",
            font=FONTS["small"], text_color=COLORS["text_muted"],
        ).pack(pady=(SPACING["xs"], 0))

    def _toggle_visibility(self):
        self.password_entry.configure(show="" if self.show_var.get() else "•")

    def _analyze(self):
        password = self.password_entry.get()
        if not password:
            return

        result = analyze_password(password)

        # Update app state
        stats = self.app_state.setdefault("stats", {})
        stats["passwords_analyzed"] = stats.get("passwords_analyzed", 0) + 1
        if result.rating in ("weak", "fair"):
            stats["weak_found"] = stats.get("weak_found", 0) + 1

        history = self.app_state.setdefault("history", [])
        history.append({
            "time": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "action": "Password analyzed",
            "detail": f"Score: {result.score}/100 ({result.rating})",
        })

        self._display_results(result)

    def _display_results(self, result):
        """Render the full analysis results."""
        for w in self.results_frame.winfo_children():
            w.destroy()

        rating_color = get_rating_color(result.rating)

        # === Score Card ===
        score_card = ctk.CTkFrame(
            self.results_frame, fg_color=COLORS["bg_card"],
            corner_radius=DIMENSIONS["card_radius"],
        )
        score_card.pack(fill="x", pady=(0, SPACING["md"]))

        score_inner = ctk.CTkFrame(score_card, fg_color="transparent")
        score_inner.pack(fill="x", padx=SPACING["xl"], pady=SPACING["xl"])

        # Top row: score + rating badge + entropy
        score_top = ctk.CTkFrame(score_inner, fg_color="transparent")
        score_top.pack(fill="x", pady=(0, SPACING["md"]))

        # Big score number
        ctk.CTkLabel(
            score_top, text=str(result.score),
            font=FONTS["score_display"], text_color=rating_color,
        ).pack(side="left")

        # Score meta (right of number)
        meta_frame = ctk.CTkFrame(score_top, fg_color="transparent")
        meta_frame.pack(side="left", padx=(SPACING["md"], 0))

        ctk.CTkLabel(
            meta_frame, text="/ 100",
            font=FONTS["body"], text_color=COLORS["text_muted"],
        ).pack(anchor="w")

        # Rating badge
        badge_status = (
            "error" if result.rating in ("weak",) else
            "warning" if result.rating in ("fair", "moderate") else
            "success"
        )
        badge_style = get_status_style(badge_status)
        badge = ctk.CTkFrame(meta_frame, fg_color=badge_style["bg"], corner_radius=4)
        badge.pack(anchor="w", pady=(2, 0))
        ctk.CTkLabel(
            badge, text=f" {result.rating.upper()} ",
            font=FONTS["badge"], text_color=badge_style["text"],
        ).pack(padx=6, pady=2)

        # Entropy + length on the right
        stats_frame = ctk.CTkFrame(score_top, fg_color="transparent")
        stats_frame.pack(side="right")

        for label, value in [("Entropy", f"{result.entropy} bits"), ("Length", f"{result.length} chars")]:
            stat_item = ctk.CTkFrame(stats_frame, fg_color="transparent")
            stat_item.pack(anchor="e", pady=1)
            ctk.CTkLabel(
                stat_item, text=f"{label}: ",
                font=FONTS["small"], text_color=COLORS["text_muted"],
            ).pack(side="left")
            ctk.CTkLabel(
                stat_item, text=value,
                font=FONTS["small_bold"], text_color=COLORS["text_secondary"],
            ).pack(side="left")

        # Progress bar
        progress = ctk.CTkProgressBar(
            score_inner, progress_color=rating_color,
            fg_color=COLORS["progress_bg"],
            height=DIMENSIONS["progress_height"], corner_radius=3,
        )
        progress.pack(fill="x")
        progress.set(result.score / 100)

        # === Character Composition + Checks Row ===
        checks_row = ctk.CTkFrame(self.results_frame, fg_color="transparent")
        checks_row.pack(fill="x", pady=(0, SPACING["md"]))
        checks_row.columnconfigure((0, 1), weight=1)

        # Character composition card
        comp_card = ctk.CTkFrame(
            checks_row, fg_color=COLORS["bg_card"],
            corner_radius=DIMENSIONS["card_radius"],
        )
        comp_card.grid(row=0, column=0, sticky="nsew", padx=(0, SPACING["sm"]))

        comp_inner = ctk.CTkFrame(comp_card, fg_color="transparent")
        comp_inner.pack(fill="both", padx=SPACING["lg"], pady=SPACING["lg"])

        ctk.CTkLabel(
            comp_inner, text="Character Composition",
            font=FONTS["subheading"], text_color=COLORS["text_primary"], anchor="w",
        ).pack(fill="x", pady=(0, SPACING["md"]))

        checks = [
            ("Uppercase (A-Z)", result.has_upper),
            ("Lowercase (a-z)", result.has_lower),
            ("Numbers (0-9)", result.has_digit),
            ("Symbols (!@#$...)", result.has_special),
        ]

        for label, present in checks:
            check_row = ctk.CTkFrame(comp_inner, fg_color="transparent")
            check_row.pack(fill="x", pady=SPACING["xs"])

            # Status indicator
            indicator_color = COLORS["success"] if present else COLORS["border_muted"]
            indicator = ctk.CTkFrame(
                check_row, fg_color=indicator_color,
                width=8, height=8, corner_radius=4,
            )
            indicator.pack(side="left", padx=(0, SPACING["sm"]))

            ctk.CTkLabel(
                check_row, text=label,
                font=FONTS["body"], text_color=COLORS["text_primary"] if present else COLORS["text_muted"],
                anchor="w",
            ).pack(side="left")

            status_text = "Present" if present else "Missing"
            status_color = COLORS["success"] if present else COLORS["text_muted"]
            ctk.CTkLabel(
                check_row, text=status_text,
                font=FONTS["tiny"], text_color=status_color,
            ).pack(side="right")

        # Pattern detection card
        pattern_card = ctk.CTkFrame(
            checks_row, fg_color=COLORS["bg_card"],
            corner_radius=DIMENSIONS["card_radius"],
        )
        pattern_card.grid(row=0, column=1, sticky="nsew", padx=(SPACING["sm"], 0))

        pattern_inner = ctk.CTkFrame(pattern_card, fg_color="transparent")
        pattern_inner.pack(fill="both", padx=SPACING["lg"], pady=SPACING["lg"])

        ctk.CTkLabel(
            pattern_inner, text="Security Checks",
            font=FONTS["subheading"], text_color=COLORS["text_primary"], anchor="w",
        ).pack(fill="x", pady=(0, SPACING["md"]))

        security_checks = [
            ("Common password", not result.is_common, "Not found" if not result.is_common else "Detected!"),
            ("Pattern-free", not result.has_patterns, "Clean" if not result.has_patterns else "Patterns found"),
            ("Minimum length (8+)", result.length >= 8, "Pass" if result.length >= 8 else "Too short"),
            ("Strong length (12+)", result.length >= 12, "Pass" if result.length >= 12 else "Recommended"),
        ]

        for label, passing, status_text in security_checks:
            sec_row = ctk.CTkFrame(pattern_inner, fg_color="transparent")
            sec_row.pack(fill="x", pady=SPACING["xs"])

            indicator_color = COLORS["success"] if passing else COLORS["error"]
            indicator = ctk.CTkFrame(
                sec_row, fg_color=indicator_color,
                width=8, height=8, corner_radius=4,
            )
            indicator.pack(side="left", padx=(0, SPACING["sm"]))

            ctk.CTkLabel(
                sec_row, text=label,
                font=FONTS["body"],
                text_color=COLORS["text_primary"] if passing else COLORS["text_secondary"],
                anchor="w",
            ).pack(side="left")

            ctk.CTkLabel(
                sec_row, text=status_text,
                font=FONTS["tiny"], text_color=indicator_color,
            ).pack(side="right")

        # === Issues & Recommendations Row ===
        if result.issues or result.recommendations:
            advice_row = ctk.CTkFrame(self.results_frame, fg_color="transparent")
            advice_row.pack(fill="x", pady=(0, SPACING["md"]))
            advice_row.columnconfigure((0, 1), weight=1)

            # Issues card
            if result.issues:
                issues_card = ctk.CTkFrame(
                    advice_row, fg_color=COLORS["bg_card"],
                    corner_radius=DIMENSIONS["card_radius"],
                )
                issues_card.grid(row=0, column=0, sticky="nsew", padx=(0, SPACING["sm"]))

                issues_inner = ctk.CTkFrame(issues_card, fg_color="transparent")
                issues_inner.pack(fill="both", padx=SPACING["lg"], pady=SPACING["lg"])

                # Header with count badge
                issues_header = ctk.CTkFrame(issues_inner, fg_color="transparent")
                issues_header.pack(fill="x", pady=(0, SPACING["md"]))

                ctk.CTkLabel(
                    issues_header, text="Issues",
                    font=FONTS["subheading"], text_color=COLORS["error"],
                ).pack(side="left")

                count_badge = ctk.CTkFrame(issues_header, fg_color=COLORS["bg_tertiary"], corner_radius=4)
                count_badge.pack(side="left", padx=(SPACING["sm"], 0))
                ctk.CTkLabel(
                    count_badge, text=f" {len(result.issues)} ",
                    font=FONTS["badge"], text_color=COLORS["error"],
                ).pack(padx=4, pady=2)

                for issue in result.issues:
                    ctk.CTkLabel(
                        issues_inner, text=f"  •  {issue}",
                        font=FONTS["small"], text_color=COLORS["text_secondary"],
                        anchor="w", wraplength=300,
                    ).pack(fill="x", pady=1)

            # Recommendations card
            if result.recommendations:
                rec_card = ctk.CTkFrame(
                    advice_row, fg_color=COLORS["bg_card"],
                    corner_radius=DIMENSIONS["card_radius"],
                )
                col = 1 if result.issues else 0
                rec_card.grid(row=0, column=col, sticky="nsew", padx=(SPACING["sm"] if result.issues else 0, 0))

                rec_inner = ctk.CTkFrame(rec_card, fg_color="transparent")
                rec_inner.pack(fill="both", padx=SPACING["lg"], pady=SPACING["lg"])

                ctk.CTkLabel(
                    rec_inner, text="Recommendations",
                    font=FONTS["subheading"], text_color=COLORS["success"], anchor="w",
                ).pack(fill="x", pady=(0, SPACING["md"]))

                for rec in result.recommendations:
                    ctk.CTkLabel(
                        rec_inner, text=f"  →  {rec}",
                        font=FONTS["small"], text_color=COLORS["text_secondary"],
                        anchor="w", wraplength=300,
                    ).pack(fill="x", pady=1)
