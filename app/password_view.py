"""
Password Strength Analysis view.
Animated score display, character composition cards, security checks,
recent analysis history with filter, and polished interactions.

Author: Sahil Wade
"""

import customtkinter as ctk
from datetime import datetime
from app.theme import (
    COLORS, FONTS, DIMENSIONS, SPACING, TIMING,
    get_rating_color, get_status_style,
)
from core.strength_analyzer import analyze_password


class PasswordAnalysisView(ctk.CTkFrame):
    """Premium password strength analysis with history and animated score."""

    def __init__(self, parent, app_state):
        super().__init__(parent, fg_color=COLORS["bg_primary"])
        self.app_state = app_state
        self._analysis_history = []  # local session history
        self._build_ui()

    def _build_ui(self):
        # Scrollable content
        self.scroll = ctk.CTkScrollableFrame(
            self, fg_color="transparent",
            scrollbar_button_color=COLORS["border"],
            scrollbar_button_hover_color=COLORS["border_muted"],
        )
        self.scroll.pack(fill="both", expand=True)
        c = self.scroll

        # ── Header ──
        hdr = ctk.CTkFrame(c, fg_color="transparent")
        hdr.pack(fill="x", padx=SPACING["xl"], pady=(SPACING["xl"], SPACING["xs"]))

        ctk.CTkLabel(
            hdr, text="Password Strength Analyzer",
            font=FONTS["heading"], text_color=COLORS["text_primary"],
        ).pack(side="left")

        # Entropy badge
        badge = ctk.CTkFrame(hdr, fg_color=COLORS["bg_tertiary"], corner_radius=6)
        badge.pack(side="right")
        ctk.CTkLabel(
            badge, text="  Entropy-based scoring  ",
            font=FONTS["tiny"], text_color=COLORS["text_secondary"],
        ).pack(padx=6, pady=4)

        ctk.CTkLabel(
            c, text="Evaluate password security with pattern detection, entropy analysis, and known-weakness matching",
            font=FONTS["small"], text_color=COLORS["text_muted"], anchor="w",
        ).pack(fill="x", padx=SPACING["xl"], pady=(0, SPACING["lg"]))

        # ── Input Card ──
        input_card = ctk.CTkFrame(
            c, fg_color=COLORS["bg_card"],
            corner_radius=DIMENSIONS["card_radius"],
            border_width=DIMENSIONS["card_border_width"],
            border_color=COLORS["border"],
        )
        input_card.pack(fill="x", padx=SPACING["xl"], pady=(0, SPACING["lg"]))

        inp_inner = ctk.CTkFrame(input_card, fg_color="transparent")
        inp_inner.pack(fill="x", padx=SPACING["xl"], pady=SPACING["xl"])

        ctk.CTkLabel(
            inp_inner, text="Enter password to analyze",
            font=FONTS["body_medium"], text_color=COLORS["text_primary"], anchor="w",
        ).pack(fill="x", pady=(0, SPACING["sm"]))

        # Input row
        entry_row = ctk.CTkFrame(inp_inner, fg_color="transparent")
        entry_row.pack(fill="x", pady=(0, SPACING["md"]))

        self.password_entry = ctk.CTkEntry(
            entry_row,
            placeholder_text="Type or paste a password...",
            font=FONTS["mono"],
            height=DIMENSIONS["input_height"],
            fg_color=COLORS["bg_input"],
            border_color=COLORS["border_muted"],
            border_width=DIMENSIONS["input_border_width"],
            text_color=COLORS["text_primary"],
            corner_radius=DIMENSIONS["input_radius"],
            show="•",
        )
        self.password_entry.pack(side="left", fill="x", expand=True, padx=(0, SPACING["sm"]))
        self.password_entry.bind("<Return>", lambda e: self._analyze())

        self.show_var = ctk.BooleanVar(value=False)
        show_btn = ctk.CTkCheckBox(
            entry_row, text="Show", variable=self.show_var,
            command=self._toggle_visibility,
            font=FONTS["small"], text_color=COLORS["text_secondary"],
            checkbox_width=16, checkbox_height=16, corner_radius=4,
            border_color=COLORS["border_muted"],
            hover_color=COLORS["bg_hover"],
            fg_color=COLORS["accent"],
        )
        show_btn.pack(side="left", padx=(0, SPACING["md"]))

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

        ctk.CTkLabel(
            inp_inner,
            text="Analyzed locally — never stored or transmitted.",
            font=FONTS["tiny"], text_color=COLORS["text_muted"], anchor="w",
        ).pack(fill="x")

        # ── Results Area ──
        self.results_frame = ctk.CTkFrame(c, fg_color="transparent")
        self.results_frame.pack(fill="both", expand=True, padx=SPACING["xl"], pady=(0, SPACING["lg"]))
        self._show_placeholder()

        # ── History Section ──
        self.history_section = ctk.CTkFrame(c, fg_color="transparent")
        self.history_section.pack(fill="x", padx=SPACING["xl"], pady=(0, SPACING["xl"]))
        self._build_history_section()

    def _show_placeholder(self):
        for w in self.results_frame.winfo_children():
            w.destroy()

        ph = ctk.CTkFrame(
            self.results_frame, fg_color=COLORS["bg_card"],
            corner_radius=DIMENSIONS["card_radius"],
            border_width=DIMENSIONS["card_border_width"],
            border_color=COLORS["border"],
        )
        ph.pack(fill="x", pady=SPACING["md"])

        inner = ctk.CTkFrame(ph, fg_color="transparent")
        inner.pack(padx=SPACING["xxl"], pady=SPACING["xxl"])

        ctk.CTkLabel(inner, text="🔐", font=("Segoe UI", 28)).pack(pady=(0, SPACING["md"]))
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

        # Update global state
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

        # Local history for this view
        masked = password[0] + "•" * (len(password) - 2) + password[-1] if len(password) > 2 else "••"
        self._analysis_history.append({
            "time": datetime.now().strftime("%H:%M:%S"),
            "masked": masked,
            "score": result.score,
            "rating": result.rating,
        })

        self._display_results(result)
        self._build_history_section()

    def _display_results(self, result):
        for w in self.results_frame.winfo_children():
            w.destroy()

        rating_color = get_rating_color(result.rating)

        # ── Score Card ──
        score_card = ctk.CTkFrame(
            self.results_frame, fg_color=COLORS["bg_card"],
            corner_radius=DIMENSIONS["card_radius"],
            border_width=DIMENSIONS["card_border_width"],
            border_color=COLORS["border"],
        )
        score_card.pack(fill="x", pady=(0, SPACING["md"]))

        sc_inner = ctk.CTkFrame(score_card, fg_color="transparent")
        sc_inner.pack(fill="x", padx=SPACING["xl"], pady=SPACING["xl"])

        # Score top row
        top = ctk.CTkFrame(sc_inner, fg_color="transparent")
        top.pack(fill="x", pady=(0, SPACING["md"]))

        ctk.CTkLabel(
            top, text=str(result.score),
            font=FONTS["score_display"], text_color=rating_color,
        ).pack(side="left")

        meta = ctk.CTkFrame(top, fg_color="transparent")
        meta.pack(side="left", padx=(SPACING["md"], 0))

        ctk.CTkLabel(meta, text="/ 100", font=FONTS["score_unit"], text_color=COLORS["text_muted"]).pack(anchor="w")

        badge_key = "error" if result.rating in ("weak",) else "warning" if result.rating in ("fair", "moderate") else "success"
        style = get_status_style(badge_key)
        badge = ctk.CTkFrame(meta, fg_color=style["bg"], corner_radius=DIMENSIONS["badge_radius"])
        badge.pack(anchor="w", pady=(SPACING["xs"], 0))
        ctk.CTkLabel(badge, text=f" {result.rating.upper()} ", font=FONTS["badge"], text_color=style["text"]).pack(padx=6, pady=2)

        # Stats on right
        stats_col = ctk.CTkFrame(top, fg_color="transparent")
        stats_col.pack(side="right")
        for lbl, val in [("Entropy", f"{result.entropy} bits"), ("Length", f"{result.length} chars")]:
            r = ctk.CTkFrame(stats_col, fg_color="transparent")
            r.pack(anchor="e", pady=1)
            ctk.CTkLabel(r, text=f"{lbl}: ", font=FONTS["small"], text_color=COLORS["text_muted"]).pack(side="left")
            ctk.CTkLabel(r, text=val, font=FONTS["small_bold"], text_color=COLORS["text_secondary"]).pack(side="left")

        # Animated progress bar
        self._result_progress = ctk.CTkProgressBar(
            sc_inner, progress_color=rating_color,
            fg_color=COLORS["progress_bg"],
            height=DIMENSIONS["progress_height_lg"],
            corner_radius=DIMENSIONS["progress_radius"],
        )
        self._result_progress.pack(fill="x")
        self._result_progress.set(0)
        self._animate_score(result.score / 100)

        # ── Two-Column: Composition + Security Checks ──
        cols = ctk.CTkFrame(self.results_frame, fg_color="transparent")
        cols.pack(fill="x", pady=(0, SPACING["md"]))
        cols.columnconfigure((0, 1), weight=1)

        # Character composition
        comp_card = ctk.CTkFrame(
            cols, fg_color=COLORS["bg_card"],
            corner_radius=DIMENSIONS["card_radius"],
            border_width=DIMENSIONS["card_border_width"],
            border_color=COLORS["border"],
        )
        comp_card.grid(row=0, column=0, padx=(0, SPACING["xs"]), sticky="nsew")

        comp_inner = ctk.CTkFrame(comp_card, fg_color="transparent")
        comp_inner.pack(fill="both", padx=SPACING["lg"], pady=SPACING["lg"])

        ctk.CTkLabel(comp_inner, text="Character Composition", font=FONTS["subheading"], text_color=COLORS["text_primary"], anchor="w").pack(fill="x", pady=(0, SPACING["md"]))

        for lbl, present in [("Uppercase (A-Z)", result.has_upper), ("Lowercase (a-z)", result.has_lower), ("Numbers (0-9)", result.has_digit), ("Symbols (!@#$...)", result.has_special)]:
            row = ctk.CTkFrame(comp_inner, fg_color="transparent")
            row.pack(fill="x", pady=SPACING["xs"])
            c_dot = COLORS["success"] if present else COLORS["border_muted"]
            ctk.CTkFrame(row, fg_color=c_dot, width=8, height=8, corner_radius=4).pack(side="left", padx=(0, SPACING["sm"]))
            ctk.CTkLabel(row, text=lbl, font=FONTS["body"], text_color=COLORS["text_primary"] if present else COLORS["text_muted"], anchor="w").pack(side="left")
            s_text = "Present" if present else "Missing"
            ctk.CTkLabel(row, text=s_text, font=FONTS["tiny"], text_color=c_dot).pack(side="right")

        # Security checks
        sec_card = ctk.CTkFrame(
            cols, fg_color=COLORS["bg_card"],
            corner_radius=DIMENSIONS["card_radius"],
            border_width=DIMENSIONS["card_border_width"],
            border_color=COLORS["border"],
        )
        sec_card.grid(row=0, column=1, padx=(SPACING["xs"], 0), sticky="nsew")

        sec_inner = ctk.CTkFrame(sec_card, fg_color="transparent")
        sec_inner.pack(fill="both", padx=SPACING["lg"], pady=SPACING["lg"])

        ctk.CTkLabel(sec_inner, text="Security Checks", font=FONTS["subheading"], text_color=COLORS["text_primary"], anchor="w").pack(fill="x", pady=(0, SPACING["md"]))

        checks = [
            ("Common password", not result.is_common, "Not found" if not result.is_common else "Detected!"),
            ("Pattern-free", not result.has_patterns, "Clean" if not result.has_patterns else "Patterns found"),
            ("Min length (8+)", result.length >= 8, "Pass" if result.length >= 8 else "Too short"),
            ("Strong length (12+)", result.length >= 12, "Pass" if result.length >= 12 else "Recommended"),
        ]

        for lbl, passing, status_text in checks:
            row = ctk.CTkFrame(sec_inner, fg_color="transparent")
            row.pack(fill="x", pady=SPACING["xs"])
            c_dot = COLORS["success"] if passing else COLORS["error"]
            ctk.CTkFrame(row, fg_color=c_dot, width=8, height=8, corner_radius=4).pack(side="left", padx=(0, SPACING["sm"]))
            ctk.CTkLabel(row, text=lbl, font=FONTS["body"], text_color=COLORS["text_primary"] if passing else COLORS["text_secondary"], anchor="w").pack(side="left")
            ctk.CTkLabel(row, text=status_text, font=FONTS["tiny"], text_color=c_dot).pack(side="right")

        # ── Issues & Recommendations ──
        if result.issues or result.recommendations:
            advice = ctk.CTkFrame(self.results_frame, fg_color="transparent")
            advice.pack(fill="x", pady=(0, SPACING["md"]))
            advice.columnconfigure((0, 1), weight=1)

            if result.issues:
                i_card = ctk.CTkFrame(advice, fg_color=COLORS["bg_card"], corner_radius=DIMENSIONS["card_radius"], border_width=DIMENSIONS["card_border_width"], border_color=COLORS["border"])
                i_card.grid(row=0, column=0, padx=(0, SPACING["xs"]), sticky="nsew")
                i_inner = ctk.CTkFrame(i_card, fg_color="transparent")
                i_inner.pack(fill="both", padx=SPACING["lg"], pady=SPACING["lg"])

                i_hdr = ctk.CTkFrame(i_inner, fg_color="transparent")
                i_hdr.pack(fill="x", pady=(0, SPACING["md"]))
                ctk.CTkLabel(i_hdr, text="Issues", font=FONTS["subheading"], text_color=COLORS["error"]).pack(side="left")
                cnt = ctk.CTkFrame(i_hdr, fg_color=COLORS["error_bg"], corner_radius=4)
                cnt.pack(side="left", padx=(SPACING["sm"], 0))
                ctk.CTkLabel(cnt, text=f" {len(result.issues)} ", font=FONTS["badge"], text_color=COLORS["error"]).pack(padx=4, pady=2)

                for issue in result.issues:
                    ctk.CTkLabel(i_inner, text=f"  •  {issue}", font=FONTS["small"], text_color=COLORS["text_secondary"], anchor="w", wraplength=280).pack(fill="x", pady=1)

            if result.recommendations:
                r_card = ctk.CTkFrame(advice, fg_color=COLORS["bg_card"], corner_radius=DIMENSIONS["card_radius"], border_width=DIMENSIONS["card_border_width"], border_color=COLORS["border"])
                col = 1 if result.issues else 0
                r_card.grid(row=0, column=col, padx=(SPACING["xs"] if result.issues else 0, 0), sticky="nsew")
                r_inner = ctk.CTkFrame(r_card, fg_color="transparent")
                r_inner.pack(fill="both", padx=SPACING["lg"], pady=SPACING["lg"])

                ctk.CTkLabel(r_inner, text="Recommendations", font=FONTS["subheading"], text_color=COLORS["success"], anchor="w").pack(fill="x", pady=(0, SPACING["md"]))
                for rec in result.recommendations:
                    ctk.CTkLabel(r_inner, text=f"  →  {rec}", font=FONTS["small"], text_color=COLORS["text_secondary"], anchor="w", wraplength=280).pack(fill="x", pady=1)

    def _animate_score(self, target: float):
        self._sc_target = target
        self._sc_current = 0.0
        self._sc_step()

    def _sc_step(self):
        if self._sc_current < self._sc_target:
            self._sc_current = min(self._sc_current + 0.025, self._sc_target)
            try:
                self._result_progress.set(self._sc_current)
                self.after(16, self._sc_step)
            except Exception:
                pass

    # ─────────────────────────────
    # HISTORY SECTION
    # ─────────────────────────────

    def _build_history_section(self):
        for w in self.history_section.winfo_children():
            w.destroy()

        if not self._analysis_history:
            return

        # Header with filter hint
        hdr = ctk.CTkFrame(self.history_section, fg_color="transparent")
        hdr.pack(fill="x", pady=(0, SPACING["sm"]))

        ctk.CTkLabel(
            hdr, text="Recent Analyses",
            font=FONTS["subheading"], text_color=COLORS["text_primary"],
        ).pack(side="left")

        count_badge = ctk.CTkFrame(hdr, fg_color=COLORS["bg_tertiary"], corner_radius=DIMENSIONS["badge_radius"])
        count_badge.pack(side="left", padx=(SPACING["sm"], 0))
        ctk.CTkLabel(
            count_badge, text=f" {len(self._analysis_history)} ",
            font=FONTS["badge"], text_color=COLORS["text_secondary"],
        ).pack(padx=4, pady=2)

        # Filter bar
        filter_row = ctk.CTkFrame(self.history_section, fg_color="transparent")
        filter_row.pack(fill="x", pady=(0, SPACING["sm"]))

        self.filter_entry = ctk.CTkEntry(
            filter_row,
            placeholder_text="Filter by rating...",
            font=FONTS["small"],
            height=DIMENSIONS["button_height_sm"],
            fg_color=COLORS["bg_input"],
            border_color=COLORS["border_muted"],
            border_width=1,
            text_color=COLORS["text_primary"],
            corner_radius=DIMENSIONS["button_radius_sm"],
            width=180,
        )
        self.filter_entry.pack(side="left")
        self.filter_entry.bind("<KeyRelease>", lambda e: self._render_history())

        # History card
        self.history_card = ctk.CTkFrame(
            self.history_section, fg_color=COLORS["bg_card"],
            corner_radius=DIMENSIONS["card_radius"],
            border_width=DIMENSIONS["card_border_width"],
            border_color=COLORS["border"],
        )
        self.history_card.pack(fill="x")

        self._render_history()

    def _render_history(self):
        """Render filtered history rows."""
        for w in self.history_card.winfo_children():
            w.destroy()

        filter_text = ""
        if hasattr(self, 'filter_entry'):
            filter_text = self.filter_entry.get().strip().lower()

        entries = self._analysis_history[::-1][:12]  # last 12, newest first
        if filter_text:
            entries = [e for e in entries if filter_text in e["rating"].lower()]

        if not entries:
            ctk.CTkLabel(
                self.history_card, text="No matching entries",
                font=FONTS["small"], text_color=COLORS["text_muted"],
            ).pack(pady=SPACING["lg"])
            return

        for i, entry in enumerate(entries):
            row = ctk.CTkFrame(self.history_card, fg_color="transparent")
            row.pack(fill="x", padx=SPACING["lg"], pady=(SPACING["sm"], 0 if i < len(entries) - 1 else SPACING["sm"]))

            # Time
            ctk.CTkLabel(
                row, text=entry["time"],
                font=FONTS["mono_tiny"], text_color=COLORS["text_muted"], width=60,
            ).pack(side="left")

            # Masked password
            ctk.CTkLabel(
                row, text=entry["masked"],
                font=FONTS["mono_small"], text_color=COLORS["text_secondary"],
            ).pack(side="left", padx=(SPACING["md"], 0))

            # Score + rating badge
            rating_color = get_rating_color(entry["rating"])
            score_frame = ctk.CTkFrame(row, fg_color="transparent")
            score_frame.pack(side="right")

            ctk.CTkLabel(
                score_frame, text=f"{entry['score']}/100",
                font=FONTS["small_bold"], text_color=rating_color,
            ).pack(side="left", padx=(0, SPACING["sm"]))

            r_badge = ctk.CTkFrame(score_frame, fg_color=rating_color + "20", corner_radius=3)
            r_badge.pack(side="left")
            ctk.CTkLabel(
                r_badge, text=f" {entry['rating'].upper()} ",
                font=FONTS["badge"], text_color=rating_color,
            ).pack(padx=4, pady=1)

            # Divider
            if i < len(entries) - 1:
                ctk.CTkFrame(self.history_card, fg_color=COLORS["divider"], height=1).pack(fill="x", padx=SPACING["lg"])
