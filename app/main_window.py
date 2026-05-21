"""
Main application window — polished sidebar navigation with brand header,
section labels, active indicators, settings modal, and toast notification system.

Author: Sahil Wade
"""

import customtkinter as ctk
from app.theme import COLORS, FONTS, DIMENSIONS, SPACING, TIMING, NAV_ICONS
from app.dashboard import DashboardView
from app.password_view import PasswordAnalysisView
from app.hash_view import HashAuditView
from app.report_view import ReportView


class ToastNotification(ctk.CTkFrame):
    """Animated toast notification that auto-dismisses."""

    def __init__(self, parent, message: str, status: str = "info", duration: int = None):
        super().__init__(
            parent, fg_color=COLORS["bg_elevated"],
            corner_radius=DIMENSIONS["card_radius_sm"],
            border_width=1,
            border_color=COLORS["border_muted"],
        )

        from app.theme import get_status_style
        style = get_status_style(status)
        duration = duration or TIMING["toast_duration"]

        inner = ctk.CTkFrame(self, fg_color="transparent")
        inner.pack(fill="x", padx=SPACING["lg"], pady=SPACING["md"])

        # Status dot
        dot = ctk.CTkFrame(
            inner, fg_color=style["text"],
            width=8, height=8, corner_radius=4,
        )
        dot.pack(side="left", padx=(0, SPACING["sm"]))

        # Message
        ctk.CTkLabel(
            inner, text=message,
            font=FONTS["small"], text_color=COLORS["text_primary"],
            wraplength=280,
        ).pack(side="left", fill="x", expand=True)

        # Close button
        close_btn = ctk.CTkButton(
            inner, text="✕", width=20, height=20,
            font=FONTS["tiny"],
            fg_color="transparent",
            hover_color=COLORS["bg_hover"],
            text_color=COLORS["text_muted"],
            corner_radius=4,
            command=self._dismiss,
        )
        close_btn.pack(side="right", padx=(SPACING["sm"], 0))

        # Auto-dismiss
        self._dismiss_id = self.after(duration, self._dismiss)

    def _dismiss(self):
        try:
            self.after_cancel(self._dismiss_id)
        except (ValueError, AttributeError):
            pass
        self.destroy()


class SettingsModal(ctk.CTkToplevel):
    """Lightweight settings panel (modal window)."""

    def __init__(self, parent, app_state):
        super().__init__(parent)
        self.title("Settings")
        self.geometry("420x360")
        self.resizable(False, False)
        self.configure(fg_color=COLORS["bg_primary"])
        self.app_state = app_state

        # Keep on top
        self.transient(parent)
        self.grab_set()

        self._build_ui()

    def _build_ui(self):
        # Header
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=SPACING["xl"], pady=(SPACING["xl"], SPACING["lg"]))

        ctk.CTkLabel(
            header, text="Settings",
            font=FONTS["heading"], text_color=COLORS["text_primary"],
        ).pack(side="left")

        ctk.CTkLabel(
            header, text="v1.0.0",
            font=FONTS["tiny"], text_color=COLORS["text_muted"],
        ).pack(side="right")

        # Settings sections
        content = ctk.CTkFrame(self, fg_color="transparent")
        content.pack(fill="both", expand=True, padx=SPACING["xl"])

        # Appearance section
        self._section_header(content, "APPEARANCE")

        theme_row = ctk.CTkFrame(content, fg_color="transparent")
        theme_row.pack(fill="x", pady=SPACING["sm"])
        ctk.CTkLabel(
            theme_row, text="Theme",
            font=FONTS["body"], text_color=COLORS["text_secondary"],
        ).pack(side="left")
        ctk.CTkLabel(
            theme_row, text="Dark (Default)",
            font=FONTS["small_bold"], text_color=COLORS["text_primary"],
        ).pack(side="right")

        font_row = ctk.CTkFrame(content, fg_color="transparent")
        font_row.pack(fill="x", pady=SPACING["sm"])
        ctk.CTkLabel(
            font_row, text="Font Family",
            font=FONTS["body"], text_color=COLORS["text_secondary"],
        ).pack(side="left")
        ctk.CTkLabel(
            font_row, text="Segoe UI / Cascadia Code",
            font=FONTS["small_bold"], text_color=COLORS["text_primary"],
        ).pack(side="right")

        # Audit section
        ctk.CTkFrame(content, fg_color=COLORS["divider"], height=1).pack(fill="x", pady=SPACING["lg"])
        self._section_header(content, "AUDIT")

        wl_row = ctk.CTkFrame(content, fg_color="transparent")
        wl_row.pack(fill="x", pady=SPACING["sm"])
        ctk.CTkLabel(
            wl_row, text="Default Wordlist",
            font=FONTS["body"], text_color=COLORS["text_secondary"],
        ).pack(side="left")
        ctk.CTkLabel(
            wl_row, text="common_passwords.txt",
            font=FONTS["mono_small"], text_color=COLORS["accent"],
        ).pack(side="right")

        report_row = ctk.CTkFrame(content, fg_color="transparent")
        report_row.pack(fill="x", pady=SPACING["sm"])
        ctk.CTkLabel(
            report_row, text="Report Output",
            font=FONTS["body"], text_color=COLORS["text_secondary"],
        ).pack(side="left")
        ctk.CTkLabel(
            report_row, text="./reports/",
            font=FONTS["mono_small"], text_color=COLORS["text_primary"],
        ).pack(side="right")

        # About section
        ctk.CTkFrame(content, fg_color=COLORS["divider"], height=1).pack(fill="x", pady=SPACING["lg"])
        self._section_header(content, "ABOUT")

        about_text = ctk.CTkLabel(
            content,
            text="Password Security Audit Toolkit\nBuilt by Sahil Wade • MIT License\nFor educational and authorized local testing only.",
            font=FONTS["small"], text_color=COLORS["text_muted"],
            justify="left",
        )
        about_text.pack(anchor="w", pady=SPACING["sm"])

        # Close button
        close_btn = ctk.CTkButton(
            self, text="Close",
            font=FONTS["body_medium"],
            fg_color=COLORS["bg_tertiary"],
            hover_color=COLORS["bg_hover"],
            text_color=COLORS["text_primary"],
            height=DIMENSIONS["button_height"],
            corner_radius=DIMENSIONS["button_radius"],
            command=self.destroy,
        )
        close_btn.pack(pady=SPACING["xl"])

    def _section_header(self, parent, text):
        ctk.CTkLabel(
            parent, text=text,
            font=FONTS["nav_section"], text_color=COLORS["text_muted"],
        ).pack(anchor="w", pady=(SPACING["sm"], SPACING["xs"]))


class MainWindow(ctk.CTk):
    """Root application window with premium sidebar and toast system."""

    def __init__(self):
        super().__init__()

        self.title("Password Security Audit Toolkit")
        self.geometry("1220x780")
        self.minsize(980, 660)

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("dark-blue")

        # Shared state
        self.app_state = {
            "stats": {
                "passwords_analyzed": 0,
                "weak_found": 0,
                "hashes_identified": 0,
                "reports_generated": 0,
            },
            "history": [],
        }

        self._current_view = None
        self._current_view_name = None
        self._nav_buttons = {}
        self._nav_indicators = {}
        self._toasts = []

        self._build_layout()
        self._show_view("dashboard")

    # ─────────────────────────────
    # LAYOUT
    # ─────────────────────────────

    def _build_layout(self):
        self.configure(fg_color=COLORS["bg_primary"])

        # ── Sidebar ──
        self.sidebar = ctk.CTkFrame(
            self, fg_color=COLORS["bg_sidebar"],
            width=DIMENSIONS["sidebar_width"], corner_radius=0,
        )
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        # Sidebar border
        ctk.CTkFrame(self, fg_color=COLORS["border"], width=1, corner_radius=0).pack(side="left", fill="y")

        # Brand
        brand = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        brand.pack(fill="x", padx=SPACING["lg"], pady=(SPACING["xl"], SPACING["xxl"]))

        icon_bg = ctk.CTkFrame(
            brand, fg_color=COLORS["accent"] + "20",
            width=36, height=36, corner_radius=10,
        )
        icon_bg.pack(side="left")
        icon_bg.pack_propagate(False)
        ctk.CTkLabel(
            icon_bg, text="🛡", font=("Segoe UI", 16),
        ).place(relx=0.5, rely=0.5, anchor="center")

        brand_text = ctk.CTkFrame(brand, fg_color="transparent")
        brand_text.pack(side="left", padx=(SPACING["md"], 0))

        ctk.CTkLabel(
            brand_text, text="PassAudit",
            font=("Segoe UI", 15, "bold"), text_color=COLORS["text_primary"],
        ).pack(anchor="w")
        ctk.CTkLabel(
            brand_text, text="Security Toolkit",
            font=FONTS["tiny"], text_color=COLORS["text_muted"],
        ).pack(anchor="w")

        # Navigation section label
        ctk.CTkLabel(
            self.sidebar, text="  NAVIGATION",
            font=FONTS["nav_section"], text_color=COLORS["text_muted"],
        ).pack(fill="x", padx=SPACING["lg"], pady=(0, SPACING["sm"]))

        # Nav items
        nav_items = [
            ("dashboard", "Dashboard", NAV_ICONS["dashboard"]),
            ("password", "Password Analysis", NAV_ICONS["password"]),
            ("hash", "Hash Audit", NAV_ICONS["hash"]),
            ("reports", "Reports", NAV_ICONS["reports"]),
        ]

        for view_name, label, icon in nav_items:
            self._nav_item(view_name, label, icon)

        # Spacer
        ctk.CTkFrame(self.sidebar, fg_color="transparent").pack(fill="both", expand=True)

        # Settings button
        settings_btn = ctk.CTkButton(
            self.sidebar, text=f" {NAV_ICONS['settings']}   Settings",
            font=FONTS["nav_item"], anchor="w",
            fg_color="transparent",
            text_color=COLORS["text_muted"],
            hover_color=COLORS["bg_hover"],
            corner_radius=DIMENSIONS["card_radius_sm"],
            height=DIMENSIONS["nav_item_height"],
            command=self._open_settings,
        )
        settings_btn.pack(fill="x", padx=SPACING["sm"], pady=(0, SPACING["sm"]))

        # Bottom section
        bottom = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        bottom.pack(fill="x", padx=SPACING["lg"], pady=(0, SPACING["lg"]))

        ctk.CTkFrame(bottom, fg_color=COLORS["divider"], height=1).pack(fill="x", pady=(0, SPACING["md"]))

        # Status
        status_row = ctk.CTkFrame(bottom, fg_color="transparent")
        status_row.pack(fill="x", pady=(0, SPACING["sm"]))

        ctk.CTkFrame(
            status_row, fg_color=COLORS["success"],
            width=6, height=6, corner_radius=3,
        ).pack(side="left", padx=(0, SPACING["sm"]))

        ctk.CTkLabel(
            status_row, text="Local Mode • Offline",
            font=FONTS["tiny"], text_color=COLORS["text_muted"],
        ).pack(side="left")

        # Version badge
        ver_frame = ctk.CTkFrame(bottom, fg_color=COLORS["bg_tertiary"], corner_radius=4)
        ver_frame.pack(fill="x", pady=(SPACING["xs"], 0))

        ver_inner = ctk.CTkFrame(ver_frame, fg_color="transparent")
        ver_inner.pack(padx=SPACING["md"], pady=SPACING["sm"])

        ctk.CTkLabel(
            ver_inner, text="v1.0.0",
            font=FONTS["small_bold"], text_color=COLORS["text_secondary"],
        ).pack(side="left")
        ctk.CTkLabel(
            ver_inner, text=" • Sahil Wade",
            font=FONTS["small"], text_color=COLORS["text_muted"],
        ).pack(side="left")

        # ── Content Area ──
        self.content_area = ctk.CTkFrame(self, fg_color=COLORS["bg_primary"], corner_radius=0)
        self.content_area.pack(side="right", fill="both", expand=True)

        # ── Toast Container (overlayed) ──
        self.toast_container = ctk.CTkFrame(
            self.content_area, fg_color="transparent",
        )
        self.toast_container.place(relx=1.0, rely=0.0, anchor="ne", x=-SPACING["xl"], y=SPACING["xl"])

    # ─────────────────────────────
    # NAVIGATION
    # ─────────────────────────────

    def _nav_item(self, view_name: str, label: str, icon: str):
        container = ctk.CTkFrame(
            self.sidebar, fg_color="transparent",
            height=DIMENSIONS["nav_item_height"],
        )
        container.pack(fill="x", padx=SPACING["sm"], pady=1)
        container.pack_propagate(False)

        # Active indicator
        indicator = ctk.CTkFrame(
            container, fg_color="transparent",
            width=DIMENSIONS["nav_indicator_width"],
            corner_radius=DIMENSIONS["nav_indicator_radius"],
        )
        indicator.pack(side="left", fill="y", pady=SPACING["sm"])
        self._nav_indicators[view_name] = indicator

        # Button
        btn = ctk.CTkButton(
            container,
            text=f" {icon}   {label}",
            font=FONTS["nav_item"], anchor="w",
            fg_color="transparent",
            text_color=COLORS["text_secondary"],
            hover_color=COLORS["bg_hover"],
            corner_radius=DIMENSIONS["card_radius_sm"],
            height=DIMENSIONS["nav_item_height"] - 4,
            command=lambda v=view_name: self._show_view(v),
        )
        btn.pack(side="left", fill="both", expand=True, padx=(SPACING["xs"], SPACING["sm"]))
        self._nav_buttons[view_name] = btn

    def _show_view(self, view_name: str):
        if view_name == self._current_view_name:
            return

        if self._current_view:
            self._current_view.destroy()

        # Update nav state
        for name, btn in self._nav_buttons.items():
            ind = self._nav_indicators[name]
            if name == view_name:
                btn.configure(fg_color=COLORS["bg_tertiary"], text_color=COLORS["text_primary"], font=FONTS["nav_item_active"])
                ind.configure(fg_color=COLORS["accent"])
            else:
                btn.configure(fg_color="transparent", text_color=COLORS["text_secondary"], font=FONTS["nav_item"])
                ind.configure(fg_color="transparent")

        views = {
            "dashboard": DashboardView,
            "password": PasswordAnalysisView,
            "hash": HashAuditView,
            "reports": ReportView,
        }

        view_class = views.get(view_name, DashboardView)
        self._current_view = view_class(self.content_area, self.app_state)
        self._current_view.pack(fill="both", expand=True)
        self._current_view_name = view_name

    # ─────────────────────────────
    # TOAST NOTIFICATIONS
    # ─────────────────────────────

    def show_toast(self, message: str, status: str = "info"):
        """Show a toast notification from anywhere in the app."""
        toast = ToastNotification(self.toast_container, message, status)
        toast.pack(pady=(0, SPACING["sm"]))
        self._toasts.append(toast)

        # Limit visible toasts
        if len(self._toasts) > 3:
            old = self._toasts.pop(0)
            try:
                old.destroy()
            except Exception:
                pass

    # ─────────────────────────────
    # SETTINGS
    # ─────────────────────────────

    def _open_settings(self):
        SettingsModal(self, self.app_state)

    # ─────────────────────────────
    # RUN
    # ─────────────────────────────

    def run(self):
        self.mainloop()
