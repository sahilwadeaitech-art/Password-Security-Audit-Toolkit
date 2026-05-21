"""
Report Export view.
Allows users to generate and export audit reports.

Author: Sahil Wade
"""

import customtkinter as ctk
from app.theme import COLORS, FONTS, DIMENSIONS


class ReportView(ctk.CTkFrame):
    """Report generation and export interface."""

    def __init__(self, parent, app_state):
        super().__init__(parent, fg_color=COLORS["bg_dark"])
        self.app_state = app_state
        self._build_ui()

    def _build_ui(self):
        header = ctk.CTkLabel(
            self, text="Audit Reports",
            font=FONTS["heading"], text_color=COLORS["text_primary"], anchor="w",
        )
        header.pack(fill="x", padx=24, pady=(24, 4))

        desc = ctk.CTkLabel(
            self,
            text="Generate and export security audit reports",
            font=FONTS["small"], text_color=COLORS["text_secondary"], anchor="w",
        )
        desc.pack(fill="x", padx=24, pady=(0, 20))


        # Export options card
        options_card = ctk.CTkFrame(self, fg_color=COLORS["bg_card"], corner_radius=8)
        options_card.pack(fill="x", padx=24, pady=(0, 16))

        ctk.CTkLabel(
            options_card, text="Export Format",
            font=FONTS["subheading"], text_color=COLORS["text_primary"], anchor="w",
        ).pack(fill="x", padx=16, pady=(16, 8))

        # Format selection
        format_row = ctk.CTkFrame(options_card, fg_color="transparent")
        format_row.pack(fill="x", padx=16, pady=(0, 12))

        self.format_var = ctk.StringVar(value="json")

        for fmt, label in [("json", "JSON"), ("txt", "Plain Text")]:
            ctk.CTkRadioButton(
                format_row, text=label, variable=self.format_var, value=fmt,
                font=FONTS["body"], text_color=COLORS["text_secondary"],
            ).pack(side="left", padx=(0, 20))

        # Report name
        ctk.CTkLabel(
            options_card, text="Report Name (optional):",
            font=FONTS["body"], text_color=COLORS["text_secondary"], anchor="w",
        ).pack(fill="x", padx=16, pady=(4, 4))

        self.name_entry = ctk.CTkEntry(
            options_card, placeholder_text="audit_report",
            font=FONTS["body"], height=DIMENSIONS["input_height"],
            fg_color=COLORS["bg_input"], border_color=COLORS["border"],
            text_color=COLORS["text_primary"],
        )
        self.name_entry.pack(fill="x", padx=16, pady=(0, 16))

        # Generate button
        gen_btn = ctk.CTkButton(
            self, text="Generate Report", command=self._generate_report,
            font=FONTS["body"], fg_color=COLORS["accent"],
            hover_color=COLORS["accent_hover"],
            height=DIMENSIONS["button_height"], width=160,
        )
        gen_btn.pack(padx=24, pady=(0, 16), anchor="w")

        # Status area
        self.status_label = ctk.CTkLabel(
            self, text="",
            font=FONTS["body"], text_color=COLORS["text_muted"], anchor="w",
        )
        self.status_label.pack(fill="x", padx=24, pady=(0, 16))

        # Summary preview
        self.preview_frame = ctk.CTkFrame(self, fg_color=COLORS["bg_card"], corner_radius=8)
        self.preview_frame.pack(fill="both", expand=True, padx=24, pady=(0, 24))

        self._show_summary_preview()


    def _show_summary_preview(self):
        """Show a summary of what will be in the report."""
        for widget in self.preview_frame.winfo_children():
            widget.destroy()

        ctk.CTkLabel(
            self.preview_frame, text="Report Preview",
            font=FONTS["subheading"], text_color=COLORS["text_primary"], anchor="w",
        ).pack(fill="x", padx=16, pady=(16, 8))

        stats = self.app_state.get("stats", {})
        history = self.app_state.get("history", [])

        preview_items = [
            f"Total passwords analyzed: {stats.get('passwords_analyzed', 0)}",
            f"Weak passwords found: {stats.get('weak_found', 0)}",
            f"Hashes identified: {stats.get('hashes_identified', 0)}",
            f"Activity entries: {len(history)}",
        ]

        for item in preview_items:
            ctk.CTkLabel(
                self.preview_frame, text=f"  •  {item}",
                font=FONTS["body"], text_color=COLORS["text_secondary"], anchor="w",
            ).pack(fill="x", padx=16, pady=2)

        if not history:
            ctk.CTkLabel(
                self.preview_frame,
                text="\n  Run some audits first to generate a meaningful report.",
                font=FONTS["small"], text_color=COLORS["text_muted"], anchor="w",
            ).pack(fill="x", padx=16, pady=(8, 16))

    def _generate_report(self):
        """Generate and export the audit report."""
        from modules.report_generator import generate_report
        from core.utils import get_reports_dir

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

            from datetime import datetime
            history = self.app_state.setdefault("history", [])
            history.append({
                "time": datetime.now().strftime("%Y-%m-%d %H:%M"),
                "action": "Report exported",
                "detail": f"{fmt.upper()} → {filepath}",
            })

            self.status_label.configure(
                text=f"Report saved: {filepath}",
                text_color=COLORS["success"],
            )
        except Exception as e:
            self.status_label.configure(
                text=f"Error generating report: {e}",
                text_color=COLORS["error"],
            )
