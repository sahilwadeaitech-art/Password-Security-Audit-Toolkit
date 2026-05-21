"""
Password Strength Analysis view.
Allows users to check password strength with real-time feedback.

Author: Sahil Wade
"""

import customtkinter as ctk
from app.theme import COLORS, FONTS, DIMENSIONS, get_rating_color
from core.strength_analyzer import analyze_password


class PasswordAnalysisView(ctk.CTkFrame):
    """Password strength analysis interface."""

    def __init__(self, parent, app_state):
        super().__init__(parent, fg_color=COLORS["bg_dark"])
        self.app_state = app_state
        self._build_ui()

    def _build_ui(self):
        # Header
        header = ctk.CTkLabel(
            self,
            text="Password Strength Analyzer",
            font=FONTS["heading"],
            text_color=COLORS["text_primary"],
            anchor="w",
        )
        header.pack(fill="x", padx=24, pady=(24, 4))

        desc = ctk.CTkLabel(
            self,
            text="Evaluate password security based on entropy, patterns, and known weaknesses",
            font=FONTS["small"],
            text_color=COLORS["text_secondary"],
            anchor="w",
        )
        desc.pack(fill="x", padx=24, pady=(0, 20))

        # Input section
        input_frame = ctk.CTkFrame(self, fg_color=COLORS["bg_card"], corner_radius=8)
        input_frame.pack(fill="x", padx=24, pady=(0, 16))

        input_label = ctk.CTkLabel(
            input_frame,
            text="Enter password to analyze:",
            font=FONTS["body"],
            text_color=COLORS["text_secondary"],
            anchor="w",
        )
        input_label.pack(fill="x", padx=16, pady=(16, 6))

        entry_row = ctk.CTkFrame(input_frame, fg_color="transparent")
        entry_row.pack(fill="x", padx=16, pady=(0, 16))

        self.password_entry = ctk.CTkEntry(
            entry_row,
            placeholder_text="Type a password...",
            font=FONTS["mono"],
            height=DIMENSIONS["input_height"],
            fg_color=COLORS["bg_input"],
            border_color=COLORS["border"],
            text_color=COLORS["text_primary"],
            show="*",
        )
        self.password_entry.pack(side="left", fill="x", expand=True, padx=(0, 8))

        self.show_var = ctk.BooleanVar(value=False)
        show_btn = ctk.CTkCheckBox(
            entry_row,
            text="Show",
            variable=self.show_var,
            command=self._toggle_visibility,
            font=FONTS["small"],
            text_color=COLORS["text_secondary"],
        )
        show_btn.pack(side="left", padx=(0, 8))

        analyze_btn = ctk.CTkButton(
            entry_row,
            text="Analyze",
            command=self._analyze,
            font=FONTS["body"],
            fg_color=COLORS["accent"],
            hover_color=COLORS["accent_hover"],
            height=DIMENSIONS["button_height"],
            width=100,
        )
        analyze_btn.pack(side="right")

        # Results area
        self.results_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.results_frame.pack(fill="both", expand=True, padx=24, pady=(0, 24))

        # Placeholder text
        self.placeholder = ctk.CTkLabel(
            self.results_frame,
            text="Enter a password above to see the analysis results",
            font=FONTS["body"],
            text_color=COLORS["text_muted"],
        )
        self.placeholder.pack(expand=True)

    def _toggle_visibility(self):
        if self.show_var.get():
            self.password_entry.configure(show="")
        else:
            self.password_entry.configure(show="*")

    def _analyze(self):
        password = self.password_entry.get()
        if not password:
            return

        result = analyze_password(password)

        # Track in app state
        stats = self.app_state.setdefault("stats", {})
        stats["passwords_analyzed"] = stats.get("passwords_analyzed", 0) + 1
        if result.rating in ("weak", "fair"):
            stats["weak_found"] = stats.get("weak_found", 0) + 1

        # Add to history
        from datetime import datetime
        history = self.app_state.setdefault("history", [])
        history.append({
            "time": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "action": "Password analyzed",
            "detail": f"Score: {result.score}/100 ({result.rating})",
        })

        self._display_results(result)

    def _display_results(self, result):
        """Show analysis results in the results frame."""
        # Clear previous results
        for widget in self.results_frame.winfo_children():
            widget.destroy()

        # Score display
        score_frame = ctk.CTkFrame(self.results_frame, fg_color=COLORS["bg_card"], corner_radius=8)
        score_frame.pack(fill="x", pady=(0, 12))

        rating_color = get_rating_color(result.rating)

        score_row = ctk.CTkFrame(score_frame, fg_color="transparent")
        score_row.pack(fill="x", padx=16, pady=16)

        score_label = ctk.CTkLabel(
            score_row,
            text=f"{result.score}",
            font=("Segoe UI", 36, "bold"),
            text_color=rating_color,
        )
        score_label.pack(side="left", padx=(0, 8))

        score_info = ctk.CTkFrame(score_row, fg_color="transparent")
        score_info.pack(side="left", fill="x")

        ctk.CTkLabel(
            score_info,
            text=f"/ 100  —  {result.rating.upper()}",
            font=FONTS["subheading"],
            text_color=rating_color,
            anchor="w",
        ).pack(anchor="w")

        ctk.CTkLabel(
            score_info,
            text=f"Entropy: {result.entropy} bits  |  Length: {result.length} chars",
            font=FONTS["small"],
            text_color=COLORS["text_secondary"],
            anchor="w",
        ).pack(anchor="w")

        # Progress bar for score
        progress = ctk.CTkProgressBar(score_frame, progress_color=rating_color,
                                       fg_color=COLORS["progress_bg"], height=8)
        progress.pack(fill="x", padx=16, pady=(0, 16))
        progress.set(result.score / 100)

        # Character composition
        comp_frame = ctk.CTkFrame(self.results_frame, fg_color=COLORS["bg_card"], corner_radius=8)
        comp_frame.pack(fill="x", pady=(0, 12))

        ctk.CTkLabel(
            comp_frame,
            text="Character Composition",
            font=FONTS["subheading"],
            text_color=COLORS["text_primary"],
            anchor="w",
        ).pack(fill="x", padx=16, pady=(12, 8))

        checks = [
            ("Uppercase (A-Z)", result.has_upper),
            ("Lowercase (a-z)", result.has_lower),
            ("Numbers (0-9)", result.has_digit),
            ("Special (!@#$...)", result.has_special),
        ]

        for label_text, present in checks:
            row = ctk.CTkFrame(comp_frame, fg_color="transparent")
            row.pack(fill="x", padx=16, pady=2)
            icon = "✓" if present else "✗"
            color = COLORS["success"] if present else COLORS["text_muted"]
            ctk.CTkLabel(
                row, text=f" {icon}  {label_text}",
                font=FONTS["body"], text_color=color, anchor="w",
            ).pack(side="left")

        # spacer at bottom of comp frame
        ctk.CTkFrame(comp_frame, fg_color="transparent", height=12).pack()

        # Issues and recommendations side by side
        bottom_row = ctk.CTkFrame(self.results_frame, fg_color="transparent")
        bottom_row.pack(fill="both", expand=True)
        bottom_row.columnconfigure((0, 1), weight=1)

        # Issues
        if result.issues:
            issues_frame = ctk.CTkFrame(bottom_row, fg_color=COLORS["bg_card"], corner_radius=8)
            issues_frame.grid(row=0, column=0, sticky="nsew", padx=(0, 6))

            ctk.CTkLabel(
                issues_frame, text="Issues Found",
                font=FONTS["subheading"], text_color=COLORS["error"], anchor="w",
            ).pack(fill="x", padx=12, pady=(12, 6))

            for issue in result.issues:
                ctk.CTkLabel(
                    issues_frame, text=f"  •  {issue}",
                    font=FONTS["small"], text_color=COLORS["text_secondary"],
                    anchor="w", wraplength=280,
                ).pack(fill="x", padx=12, pady=2)
            ctk.CTkFrame(issues_frame, fg_color="transparent", height=12).pack()

        # Recommendations
        if result.recommendations:
            rec_frame = ctk.CTkFrame(bottom_row, fg_color=COLORS["bg_card"], corner_radius=8)
            rec_frame.grid(row=0, column=1, sticky="nsew", padx=(6, 0))

            ctk.CTkLabel(
                rec_frame, text="Recommendations",
                font=FONTS["subheading"], text_color=COLORS["success"], anchor="w",
            ).pack(fill="x", padx=12, pady=(12, 6))

            for rec in result.recommendations:
                ctk.CTkLabel(
                    rec_frame, text=f"  •  {rec}",
                    font=FONTS["small"], text_color=COLORS["text_secondary"],
                    anchor="w", wraplength=280,
                ).pack(fill="x", padx=12, pady=2)
            ctk.CTkFrame(rec_frame, fg_color="transparent", height=12).pack()
