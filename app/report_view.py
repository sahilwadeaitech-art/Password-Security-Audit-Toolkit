"""
Report Export view.
Format selector cards, live preview panel, export history table,
loading state during generation, and toast feedback.

Author: Sahil Wade
"""

import customtkinter as ctk
from datetime import datetime
from app.theme import (
    COLORS, FONTS, DIMENSIONS, SPACING, TIMING,
    get_status_style,
)


class ReportView(ctk.CTkFrame):
    """Report generation with export history and live preview."""

    def __init__(self, parent, app_state):
        super().__init__(parent, fg_color=COLORS["bg_primary"])
        self.app_state = app_state
        self._export_history = []  # local session exports
        self._generating = False
        self._build_ui()

    def _build_ui(self):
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
            hdr, text="Audit Reports",
            font=FONTS["heading"], text_color=COLORS["text_primary"],
        ).pack(side="left")

        stats = self.app_state.get("stats", {})
        count = stats.get("reports_generated", 0)
        badge = ctk.CTkFrame(hdr, fg_color=COLORS["bg_tertiary"], corner_radius=6)
        badge.pack(side="right")
        ctk.CTkLabel(
            badge, text=f"  {count} exported  ",
            font=FONTS["tiny"], text_color=COLORS["text_secondary"],
        ).pack(padx=6, pady=4)

        ctk.CTkLabel(
            c, text="Generate and export security audit reports from your session data",
            font=FONTS["small"], text_color=COLORS["text_muted"], anchor="w",
        ).pack(fill="x", padx=SPACING["xl"], pady=(0, SPACING["lg"]))

        # ── Export Configuration Card ──
        config_card = ctk.CTkFrame(
            c, fg_color=COLORS["bg_card"],
            corner_radius=DIMENSIONS["card_radius"],
            border_width=DIMENSIONS["card_border_width"],
            border_color=COLORS["border"],
        )
        config_card.pack(fill="x", padx=SPACING["xl"], pady=(0, SPACING["md"]))

        cfg = ctk.CTkFrame(config_card, fg_color="transparent")
        cfg.pack(fill="x", padx=SPACING["xl"], pady=SPACING["xl"])

        ctk.CTkLabel(
            cfg, text="Export Configuration",
            font=FONTS["subheading"], text_color=COLORS["text_primary"], anchor="w",
        ).pack(fill="x", pady=(0, SPACING["lg"]))

        # Format selection
        ctk.CTkLabel(
            cfg, text="OUTPUT FORMAT",
            font=FONTS["nav_section"], text_color=COLORS["text_muted"], anchor="w",
        ).pack(fill="x", pady=(0, SPACING["sm"]))

        fmt_row = ctk.CTkFrame(cfg, fg_color="transparent")
        fmt_row.pack(fill="x", pady=(0, SPACING["lg"]))

        self.format_var = ctk.StringVar(value="json")

        self._format_option(fmt_row, "json", "JSON", "Structured • Machine-readable", "{ }")
        self._format_option(fmt_row, "txt", "Plain Text", "Human-readable • Easy to share", "TXT")

        # Report name
        ctk.CTkLabel(
            cfg, text="REPORT NAME",
            font=FONTS["nav_section"], text_color=COLORS["text_muted"], anchor="w",
        ).pack(fill="x", pady=(0, SPACING["sm"]))

        name_row = ctk.CTkFrame(cfg, fg_color="transparent")
        name_row.pack(fill="x", pady=(0, SPACING["lg"]))

        self.name_entry = ctk.CTkEntry(
            name_row,
            placeholder_text="audit_report",
            font=FONTS["mono"],
            height=DIMENSIONS["input_height"],
            fg_color=COLORS["bg_input"],
            border_color=COLORS["border_muted"],
            border_width=DIMENSIONS["input_border_width"],
            text_color=COLORS["text_primary"],
            corner_radius=DIMENSIONS["input_radius"],
        )
        self.name_entry.pack(side="left", fill="x", expand=True, padx=(0, SPACING["md"]))

        ctk.CTkLabel(
            name_row, text="_YYYYMMDD_HHMMSS.ext",
            font=FONTS["mono_tiny"], text_color=COLORS["text_muted"],
        ).pack(side="left")

        # Generate button + status area
        btn_row = ctk.CTkFrame(cfg, fg_color="transparent")
        btn_row.pack(fill="x")

        self.gen_btn = ctk.CTkButton(
            btn_row, text="Generate Report",
            command=self._generate_report,
            font=FONTS["body_medium"],
            fg_color=COLORS["accent"],
            hover_color=COLORS["accent_hover"],
            height=DIMENSIONS["button_height"],
            corner_radius=DIMENSIONS["button_radius"],
            width=160,
        )
        self.gen_btn.pack(side="left")

        self.toast_frame = ctk.CTkFrame(btn_row, fg_color="transparent")
        self.toast_frame.pack(side="left", padx=(SPACING["md"], 0), fill="x", expand=True)

        # ── Live Preview Card ──
        preview_card = ctk.CTkFrame(
            c, fg_color=COLORS["bg_card"],
            corner_radius=DIMENSIONS["card_radius"],
            border_width=DIMENSIONS["card_border_width"],
            border_color=COLORS["border"],
        )
        preview_card.pack(fill="x", padx=SPACING["xl"], pady=(0, SPACING["md"]))

        pv = ctk.CTkFrame(preview_card, fg_color="transparent")
        pv.pack(fill="x", padx=SPACING["xl"], pady=SPACING["xl"])

        pv_hdr = ctk.CTkFrame(pv, fg_color="transparent")
        pv_hdr.pack(fill="x", pady=(0, SPACING["md"]))

        ctk.CTkLabel(pv_hdr, text="Report Preview", font=FONTS["subheading"], text_color=COLORS["text_primary"]).pack(side="left")
        ctk.CTkLabel(pv_hdr, text="Live session data", font=FONTS["tiny"], text_color=COLORS["text_muted"]).pack(side="right")

        self._build_preview(pv)

        # ── Export History ──
        self.history_section = ctk.CTkFrame(c, fg_color="transparent")
        self.history_section.pack(fill="x", padx=SPACING["xl"], pady=(0, SPACING["md"]))

        # ── Output Info ──
        info_card = ctk.CTkFrame(
            c, fg_color=COLORS["bg_card"],
            corner_radius=DIMENSIONS["card_radius"],
            border_width=DIMENSIONS["card_border_width"],
            border_color=COLORS["border"],
        )
        info_card.pack(fill="x", padx=SPACING["xl"], pady=(0, SPACING["xl"]))

        info_inner = ctk.CTkFrame(info_card, fg_color="transparent")
        info_inner.pack(fill="x", padx=SPACING["xl"], pady=SPACING["lg"])

        info_row = ctk.CTkFrame(info_inner, fg_color="transparent")
        info_row.pack(fill="x")
        ctk.CTkLabel(info_row, text="📁", font=("Segoe UI", 13)).pack(side="left", padx=(0, SPACING["sm"]))
        ctk.CTkLabel(info_row, text="Output Directory", font=FONTS["small_bold"], text_color=COLORS["text_secondary"]).pack(side="left")

        ctk.CTkLabel(
            info_inner, text="reports/    (relative to project root)",
            font=FONTS["mono_small"], text_color=COLORS["text_muted"], anchor="w",
        ).pack(fill="x", pady=(SPACING["xs"], 0))

    def _format_option(self, parent, value, title, desc, icon_text):
        option = ctk.CTkRadioButton(
            parent, text="", variable=self.format_var, value=value,
            fg_color=COLORS["accent"],
            border_color=COLORS["border_muted"],
            hover_color=COLORS["accent_hover"],
            radiobutton_width=16, radiobutton_height=16,
        )
        option.pack(side="left", padx=(0, 4))

        lbl_frame = ctk.CTkFrame(parent, fg_color="transparent")
        lbl_frame.pack(side="left", padx=(0, SPACING["xxl"]))

        title_row = ctk.CTkFrame(lbl_frame, fg_color="transparent")
        title_row.pack(anchor="w")

        icon_badge = ctk.CTkFrame(title_row, fg_color=COLORS["bg_tertiary"], corner_radius=3)
        icon_badge.pack(side="left", padx=(0, SPACING["sm"]))
        ctk.CTkLabel(icon_badge, text=f" {icon_text} ", font=FONTS["mono_small"], text_color=COLORS["accent"]).pack(padx=4, pady=1)

        ctk.CTkLabel(title_row, text=title, font=FONTS["body_medium"], text_color=COLORS["text_primary"]).pack(side="left")

        ctk.CTkLabel(lbl_frame, text=desc, font=FONTS["tiny"], text_color=COLORS["text_muted"], anchor="w").pack(anchor="w")

    def _build_preview(self, parent):
        stats = self.app_state.get("stats", {})
        history = self.app_state.get("history", [])

        items = [
            ("Passwords Analyzed", str(stats.get("passwords_analyzed", 0)), COLORS["accent"]),
            ("Weak Credentials", str(stats.get("weak_found", 0)),
             COLORS["error"] if stats.get("weak_found", 0) > 0 else COLORS["text_muted"]),
            ("Hashes Identified", str(stats.get("hashes_identified", 0)), COLORS["chart_purple"]),
            ("Activity Entries", str(len(history)), COLORS["text_secondary"]),
        ]

        for label, value, color in items:
            row = ctk.CTkFrame(parent, fg_color="transparent")
            row.pack(fill="x", pady=SPACING["xs"])
            ctk.CTkLabel(row, text=label, font=FONTS["body"], text_color=COLORS["text_secondary"]).pack(side="left")
            ctk.CTkLabel(row, text=value, font=FONTS["body_medium"], text_color=color).pack(side="right")

        # Divider + risk
        ctk.CTkFrame(parent, fg_color=COLORS["divider"], height=1).pack(fill="x", pady=SPACING["md"])

        total = max(stats.get("passwords_analyzed", 0), 1)
        weak = stats.get("weak_found", 0)
        pct = round((weak / total) * 100, 1) if stats.get("passwords_analyzed", 0) > 0 else 0

        risk_row = ctk.CTkFrame(parent, fg_color="transparent")
        risk_row.pack(fill="x")
        ctk.CTkLabel(risk_row, text="Risk Assessment", font=FONTS["small_bold"], text_color=COLORS["text_secondary"]).pack(side="left")

        if stats.get("passwords_analyzed", 0) == 0:
            r_text, r_color = "No data", COLORS["text_muted"]
        elif pct > 50:
            r_text, r_color = f"CRITICAL ({pct}% weak)", COLORS["error"]
        elif pct > 30:
            r_text, r_color = f"HIGH ({pct}% weak)", COLORS["warning"]
        elif pct > 10:
            r_text, r_color = f"MODERATE ({pct}% weak)", COLORS["warning"]
        else:
            r_text, r_color = f"LOW ({pct}% weak)", COLORS["success"]

        ctk.CTkLabel(risk_row, text=r_text, font=FONTS["small_bold"], text_color=r_color).pack(side="right")

    # ─────────────────────────────
    # GENERATE
    # ─────────────────────────────

    def _generate_report(self):
        if self._generating:
            return

        self._generating = True
        self.gen_btn.configure(state="disabled", text="Generating...")

        # Simulate brief loading delay for realism
        self.after(TIMING["slow"], self._do_generate)

    def _do_generate(self):
        from modules.report_generator import generate_report

        fmt = self.format_var.get()
        name = self.name_entry.get().strip() or "audit_report"

        try:
            filepath = generate_report(
                app_state=self.app_state,
                report_name=name,
                format=fmt,
            )

            stats = self.app_state.setdefault("stats", {})
            stats["reports_generated"] = stats.get("reports_generated", 0) + 1

            history = self.app_state.setdefault("history", [])
            history.append({
                "time": datetime.now().strftime("%Y-%m-%d %H:%M"),
                "action": "Report exported",
                "detail": f"{fmt.upper()} → {filepath}",
            })

            self._export_history.append({
                "time": datetime.now().strftime("%H:%M:%S"),
                "format": fmt.upper(),
                "filename": filepath.split("/")[-1] if "/" in filepath else filepath.split("\\")[-1],
                "status": "success",
            })

            self._show_toast("success", f"Saved: {filepath}")

        except Exception as e:
            self._export_history.append({
                "time": datetime.now().strftime("%H:%M:%S"),
                "format": fmt.upper(),
                "filename": "—",
                "status": "error",
            })
            self._show_toast("error", f"Export failed: {e}")

        self._generating = False
        self.gen_btn.configure(state="normal", text="Generate Report")
        self._render_export_history()

    def _show_toast(self, status: str, message: str):
        for w in self.toast_frame.winfo_children():
            w.destroy()

        style = get_status_style(status)
        toast = ctk.CTkFrame(self.toast_frame, fg_color=style["bg"], corner_radius=DIMENSIONS["card_radius_sm"])
        toast.pack(fill="x")

        inner = ctk.CTkFrame(toast, fg_color="transparent")
        inner.pack(padx=SPACING["md"], pady=SPACING["sm"])

        ctk.CTkFrame(inner, fg_color=style["text"], width=6, height=6, corner_radius=3).pack(side="left", padx=(0, SPACING["sm"]))
        ctk.CTkLabel(inner, text=message, font=FONTS["small"], text_color=style["text"], wraplength=350).pack(side="left")

        # Auto-clear
        self.after(TIMING["toast_duration"], lambda: self._clear_toast(toast))

    def _clear_toast(self, toast):
        try:
            toast.destroy()
        except Exception:
            pass

    # ─────────────────────────────
    # EXPORT HISTORY
    # ─────────────────────────────

    def _render_export_history(self):
        for w in self.history_section.winfo_children():
            w.destroy()

        if not self._export_history:
            return

        hdr = ctk.CTkFrame(self.history_section, fg_color="transparent")
        hdr.pack(fill="x", pady=(0, SPACING["sm"]))

        ctk.CTkLabel(hdr, text="Export History", font=FONTS["subheading"], text_color=COLORS["text_primary"]).pack(side="left")

        cnt = ctk.CTkFrame(hdr, fg_color=COLORS["bg_tertiary"], corner_radius=DIMENSIONS["badge_radius"])
        cnt.pack(side="left", padx=(SPACING["sm"], 0))
        ctk.CTkLabel(cnt, text=f" {len(self._export_history)} ", font=FONTS["badge"], text_color=COLORS["text_secondary"]).pack(padx=4, pady=2)

        card = ctk.CTkFrame(
            self.history_section, fg_color=COLORS["bg_card"],
            corner_radius=DIMENSIONS["card_radius"],
            border_width=DIMENSIONS["card_border_width"],
            border_color=COLORS["border"],
        )
        card.pack(fill="x")

        for i, entry in enumerate(self._export_history[::-1][:10]):
            row = ctk.CTkFrame(card, fg_color="transparent")
            row.pack(fill="x", padx=SPACING["lg"], pady=(SPACING["sm"], 0 if i < min(9, len(self._export_history) - 1) else SPACING["sm"]))

            # Time
            ctk.CTkLabel(row, text=entry["time"], font=FONTS["mono_tiny"], text_color=COLORS["text_muted"], width=60).pack(side="left")

            # Format badge
            fmt_color = COLORS["accent"] if entry["format"] == "JSON" else COLORS["chart_purple"]
            f_badge = ctk.CTkFrame(row, fg_color=fmt_color + "20", corner_radius=3)
            f_badge.pack(side="left", padx=(SPACING["sm"], SPACING["md"]))
            ctk.CTkLabel(f_badge, text=f" {entry['format']} ", font=FONTS["badge"], text_color=fmt_color).pack(padx=3, pady=1)

            # Filename
            ctk.CTkLabel(row, text=entry["filename"], font=FONTS["mono_small"], text_color=COLORS["text_secondary"]).pack(side="left")

            # Status
            s_style = get_status_style(entry["status"])
            s_badge = ctk.CTkFrame(row, fg_color=s_style["bg"], corner_radius=3)
            s_badge.pack(side="right")
            s_text = "Saved" if entry["status"] == "success" else "Failed"
            ctk.CTkLabel(s_badge, text=f" {s_text} ", font=FONTS["badge"], text_color=s_style["text"]).pack(padx=4, pady=1)

            if i < min(9, len(self._export_history) - 1):
                ctk.CTkFrame(card, fg_color=COLORS["divider"], height=1).pack(fill="x", padx=SPACING["lg"])
