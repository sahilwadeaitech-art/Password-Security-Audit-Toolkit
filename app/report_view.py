"""
Report Export view.
Professional layout with format selection cards, live preview panel,
status toasts, and export history.

Author: Sahil Wade
"""

import customtkinter as ctk
from datetime import datetime
from app.theme import (
    COLORS, FONTS, DIMENSIONS, SPACING,
    get_status_style,
)


class ReportView(ctk.CTkFrame):
    """Report generation and export interface with modern card layout."""

    def __init__(self, parent, app_state):
        super().__init__(parent, fg_color=COLORS["bg_primary"])
        self.app_state = app_state
        self._build_ui()

    def _build_ui(self):
        # Scrollable container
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
            header_frame, text="Audit Reports",
            font=FONTS["heading"], text_color=COLORS["text_primary"], anchor="w",
        ).pack(side="left")

        # Reports count badge
        stats = self.app_state.get("stats", {})
        count = stats.get("reports_generated", 0)
        count_badge = ctk.CTkFrame(header_frame, fg_color=COLORS["bg_tertiary"], corner_radius=6)
        count_badge.pack(side="right")
        ctk.CTkLabel(
            count_badge, text=f"  {count} exported  ",
            font=FONTS["tiny"], text_color=COLORS["text_secondary"],
        ).pack(padx=6, pady=4)

        ctk.CTkLabel(
            content,
            text="Generate and export security audit reports from your session data",
            font=FONTS["small"], text_color=COLORS["text_secondary"], anchor="w",
        ).pack(fill="x", padx=SPACING["xl"], pady=(0, SPACING["lg"]))

        # === Export Configuration Card ===
        config_card = ctk.CTkFrame(
            content, fg_color=COLORS["bg_card"],
            corner_radius=DIMENSIONS["card_radius"],
        )
        config_card.pack(fill="x", padx=SPACING["xl"], pady=(0, SPACING["md"]))

        config_inner = ctk.CTkFrame(config_card, fg_color="transparent")
        config_inner.pack(fill="x", padx=SPACING["xl"], pady=SPACING["xl"])

        ctk.CTkLabel(
            config_inner, text="Export Configuration",
            font=FONTS["subheading"], text_color=COLORS["text_primary"], anchor="w",
        ).pack(fill="x", pady=(0, SPACING["lg"]))

        # Format selection row
        ctk.CTkLabel(
            config_inner, text="Output Format",
            font=FONTS["small_bold"], text_color=COLORS["text_secondary"], anchor="w",
        ).pack(fill="x", pady=(0, SPACING["sm"]))

        format_row = ctk.CTkFrame(config_inner, fg_color="transparent")
        format_row.pack(fill="x", pady=(0, SPACING["lg"]))

        self.format_var = ctk.StringVar(value="json")

        # Format option cards
        self._create_format_option(format_row, "json", "JSON", "Structured data format • Machine readable", "{ }")
        self._create_format_option(format_row, "txt", "Plain Text", "Human-readable report • Easy to share", "TXT")

        # Report name input
        ctk.CTkLabel(
            config_inner, text="Report Name",
            font=FONTS["small_bold"], text_color=COLORS["text_secondary"], anchor="w",
        ).pack(fill="x", pady=(0, SPACING["sm"]))

        name_row = ctk.CTkFrame(config_inner, fg_color="transparent")
        name_row.pack(fill="x", pady=(0, SPACING["lg"]))

        self.name_entry = ctk.CTkEntry(
            name_row,
            placeholder_text="audit_report",
            font=FONTS["mono"],
            height=DIMENSIONS["input_height"],
            fg_color=COLORS["bg_input"],
            border_color=COLORS["border_muted"],
            border_width=1,
            text_color=COLORS["text_primary"],
            corner_radius=DIMENSIONS["input_radius"],
        )
        self.name_entry.pack(side="left", fill="x", expand=True, padx=(0, SPACING["md"]))

        # Timestamp suffix label
        ctk.CTkLabel(
            name_row, text="_YYYYMMDD_HHMMSS.ext",
            font=FONTS["mono_small"], text_color=COLORS["text_muted"],
        ).pack(side="left")

        # Generate button
        btn_row = ctk.CTkFrame(config_inner, fg_color="transparent")
        btn_row.pack(fill="x")

        generate_btn = ctk.CTkButton(
            btn_row, text="Generate Report",
            command=self._generate_report,
            font=FONTS["body_medium"],
            fg_color=COLORS["accent"],
            hover_color=COLORS["accent_hover"],
            height=DIMENSIONS["button_height"],
            corner_radius=DIMENSIONS["button_radius"],
            width=160,
        )
        generate_btn.pack(side="left")

        # Status toast area
        self.toast_frame = ctk.CTkFrame(btn_row, fg_color="transparent")
        self.toast_frame.pack(side="left", padx=(SPACING["md"], 0), fill="x", expand=True)

        # === Report Preview Card ===
        preview_card = ctk.CTkFrame(
            content, fg_color=COLORS["bg_card"],
            corner_radius=DIMENSIONS["card_radius"],
        )
        preview_card.pack(fill="x", padx=SPACING["xl"], pady=(0, SPACING["md"]))

        preview_inner = ctk.CTkFrame(preview_card, fg_color="transparent")
        preview_inner.pack(fill="x", padx=SPACING["xl"], pady=SPACING["xl"])

        # Preview header
        preview_header = ctk.CTkFrame(preview_inner, fg_color="transparent")
        preview_header.pack(fill="x", pady=(0, SPACING["md"]))

        ctk.CTkLabel(
            preview_header, text="Report Preview",
            font=FONTS["subheading"], text_color=COLORS["text_primary"],
        ).pack(side="left")

        ctk.CTkLabel(
            preview_header, text="Live data from current session",
            font=FONTS["tiny"], text_color=COLORS["text_muted"],
        ).pack(side="right")

        # Preview content
        self._build_preview(preview_inner)

        # === Output Directory Info ===
        info_card = ctk.CTkFrame(
            content, fg_color=COLORS["bg_card"],
            corner_radius=DIMENSIONS["card_radius"],
        )
        info_card.pack(fill="x", padx=SPACING["xl"], pady=(0, SPACING["xl"]))

        info_inner = ctk.CTkFrame(info_card, fg_color="transparent")
        info_inner.pack(fill="x", padx=SPACING["xl"], pady=SPACING["lg"])

        info_row = ctk.CTkFrame(info_inner, fg_color="transparent")
        info_row.pack(fill="x")

        ctk.CTkLabel(
            info_row, text="📁",
            font=("Segoe UI", 14),
        ).pack(side="left", padx=(0, SPACING["sm"]))

        ctk.CTkLabel(
            info_row, text="Output Directory",
            font=FONTS["small_bold"], text_color=COLORS["text_secondary"],
        ).pack(side="left")

        ctk.CTkLabel(
            info_inner, text="reports/    (relative to project root)",
            font=FONTS["mono_small"], text_color=COLORS["text_muted"], anchor="w",
        ).pack(fill="x", pady=(SPACING["xs"], 0))

    def _create_format_option(self, parent, value, title, description, icon_text):
        """Create a selectable format option card."""
        option = ctk.CTkRadioButton(
            parent, text="",
            variable=self.format_var, value=value,
            fg_color=COLORS["accent"],
            border_color=COLORS["border_muted"],
            hover_color=COLORS["accent_hover"],
            radiobutton_width=16, radiobutton_height=16,
        )
        option.pack(side="left", padx=(0, 4))

        # Clickable label area
        label_frame = ctk.CTkFrame(parent, fg_color="transparent")
        label_frame.pack(side="left", padx=(0, SPACING["xl"]))

        title_row = ctk.CTkFrame(label_frame, fg_color="transparent")
        title_row.pack(anchor="w")

        # Format icon badge
        icon_badge = ctk.CTkFrame(title_row, fg_color=COLORS["bg_tertiary"], corner_radius=3)
        icon_badge.pack(side="left", padx=(0, SPACING["sm"]))
        ctk.CTkLabel(
            icon_badge, text=f" {icon_text} ",
            font=FONTS["mono_small"], text_color=COLORS["accent"],
        ).pack(padx=4, pady=1)

        ctk.CTkLabel(
            title_row, text=title,
            font=FONTS["body_medium"], text_color=COLORS["text_primary"],
        ).pack(side="left")

        ctk.CTkLabel(
            label_frame, text=description,
            font=FONTS["tiny"], text_color=COLORS["text_muted"], anchor="w",
        ).pack(anchor="w")

    def _build_preview(self, parent):
        """Build the live preview panel showing what will be exported."""
        stats = self.app_state.get("stats", {})
        history = self.app_state.get("history", [])

        # Preview data rows
        preview_items = [
            ("Passwords Analyzed", str(stats.get("passwords_analyzed", 0)), COLORS["accent"]),
            ("Weak Credentials Found", str(stats.get("weak_found", 0)),
             COLORS["error"] if stats.get("weak_found", 0) > 0 else COLORS["text_muted"]),
            ("Hashes Identified", str(stats.get("hashes_identified", 0)), COLORS["chart_purple"]),
            ("Activity Log Entries", str(len(history)), COLORS["text_secondary"]),
        ]

        for label, value, color in preview_items:
            row = ctk.CTkFrame(parent, fg_color="transparent")
            row.pack(fill="x", pady=SPACING["xs"])

            ctk.CTkLabel(
                row, text=label,
                font=FONTS["body"], text_color=COLORS["text_secondary"],
            ).pack(side="left")

            ctk.CTkLabel(
                row, text=value,
                font=FONTS["body_medium"], text_color=color,
            ).pack(side="right")

        # Divider
        ctk.CTkFrame(parent, fg_color=COLORS["divider"], height=1).pack(fill="x", pady=SPACING["md"])

        # Risk assessment preview
        total = max(stats.get("passwords_analyzed", 0), 1)
        weak = stats.get("weak_found", 0)
        weak_pct = round((weak / total) * 100, 1) if total > 0 else 0

        risk_row = ctk.CTkFrame(parent, fg_color="transparent")
        risk_row.pack(fill="x")

        ctk.CTkLabel(
            risk_row, text="Risk Assessment",
            font=FONTS["small_bold"], text_color=COLORS["text_secondary"],
        ).pack(side="left")

        if stats.get("passwords_analyzed", 0) == 0:
            risk_text = "No data"
            risk_color = COLORS["text_muted"]
        elif weak_pct > 50:
            risk_text = f"CRITICAL ({weak_pct}% weak)"
            risk_color = COLORS["error"]
        elif weak_pct > 30:
            risk_text = f"HIGH ({weak_pct}% weak)"
            risk_color = COLORS["warning"]
        elif weak_pct > 10:
            risk_text = f"MODERATE ({weak_pct}% weak)"
            risk_color = COLORS["warning"]
        else:
            risk_text = f"LOW ({weak_pct}% weak)"
            risk_color = COLORS["success"]

        ctk.CTkLabel(
            risk_row, text=risk_text,
            font=FONTS["small_bold"], text_color=risk_color,
        ).pack(side="right")

    def _generate_report(self):
        """Generate and export the audit report."""
        from modules.report_generator import generate_report

        fmt = self.format_var.get()
        name = self.name_entry.get().strip() or "audit_report"

        try:
            filepath = generate_report(
                app_state=self.app_state,
                report_name=name,
                format=fmt,
            )

            # Update stats
            stats = self.app_state.setdefault("stats", {})
            stats["reports_generated"] = stats.get("reports_generated", 0) + 1

            history = self.app_state.setdefault("history", [])
            history.append({
                "time": datetime.now().strftime("%Y-%m-%d %H:%M"),
                "action": "Report exported",
                "detail": f"{fmt.upper()} → {filepath}",
            })

            self._show_toast("success", f"Report saved to: {filepath}")

        except Exception as e:
            self._show_toast("error", f"Export failed: {e}")

    def _show_toast(self, status: str, message: str):
        """Display a status toast notification."""
        for w in self.toast_frame.winfo_children():
            w.destroy()

        style = get_status_style(status if status != "success" else "success")

        toast = ctk.CTkFrame(
            self.toast_frame, fg_color=style["bg"],
            corner_radius=DIMENSIONS["card_radius_sm"],
        )
        toast.pack(fill="x")

        toast_inner = ctk.CTkFrame(toast, fg_color="transparent")
        toast_inner.pack(padx=SPACING["md"], pady=SPACING["sm"])

        # Status dot
        dot_color = COLORS["success"] if status == "success" else COLORS["error"]
        dot = ctk.CTkFrame(toast_inner, fg_color=dot_color, width=6, height=6, corner_radius=3)
        dot.pack(side="left", padx=(0, SPACING["sm"]))

        ctk.CTkLabel(
            toast_inner, text=message,
            font=FONTS["small"], text_color=style["text"],
            wraplength=400,
        ).pack(side="left")
