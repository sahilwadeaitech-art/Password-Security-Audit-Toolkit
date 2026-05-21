"""
Main application window with polished sidebar navigation.
Modern dark theme with icon-based nav, hover states, and version badge.

Author: Sahil Wade
"""

import customtkinter as ctk
from app.theme import COLORS, FONTS, DIMENSIONS, SPACING, NAV_ICONS
from app.dashboard import DashboardView
from app.password_view import PasswordAnalysisView
from app.hash_view import HashAuditView
from app.report_view import ReportView


class MainWindow(ctk.CTk):
    """Root application window with premium sidebar navigation."""

    def __init__(self):
        super().__init__()

        # Window configuration
        self.title("Password Security Audit Toolkit")
        self.geometry("1200x760")
        self.minsize(960, 640)

        # Dark appearance
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("dark-blue")

        # Shared application state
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

        self._build_layout()
        self._show_view("dashboard")

    def _build_layout(self):
        """Create the sidebar + content layout."""
        self.configure(fg_color=COLORS["bg_primary"])

        # === Sidebar ===
        self.sidebar = ctk.CTkFrame(
            self, fg_color=COLORS["bg_sidebar"],
            width=DIMENSIONS["sidebar_width"],
            corner_radius=0,
        )
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        # Sidebar border (right edge line)
        self.sidebar_border = ctk.CTkFrame(
            self, fg_color=COLORS["border"], width=1, corner_radius=0,
        )
        self.sidebar_border.pack(side="left", fill="y")

        # --- Sidebar Header / Brand ---
        brand_frame = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        brand_frame.pack(fill="x", padx=SPACING["lg"], pady=(SPACING["xl"], SPACING["xxl"]))

        # App icon (shield-like)
        icon_frame = ctk.CTkFrame(
            brand_frame, fg_color=COLORS["accent_muted"],
            width=36, height=36, corner_radius=8,
        )
        icon_frame.pack(side="left")
        icon_frame.pack_propagate(False)
        ctk.CTkLabel(
            icon_frame, text="🛡", font=("Segoe UI", 16),
            text_color=COLORS["accent"],
        ).place(relx=0.5, rely=0.5, anchor="center")

        brand_text = ctk.CTkFrame(brand_frame, fg_color="transparent")
        brand_text.pack(side="left", padx=(SPACING["md"], 0))

        ctk.CTkLabel(
            brand_text, text="PassAudit",
            font=("Segoe UI", 15, "bold"), text_color=COLORS["text_primary"],
            anchor="w",
        ).pack(anchor="w")

        ctk.CTkLabel(
            brand_text, text="Security Toolkit",
            font=FONTS["tiny"], text_color=COLORS["text_muted"],
            anchor="w",
        ).pack(anchor="w")

        # --- Navigation Section ---
        nav_label = ctk.CTkLabel(
            self.sidebar, text="  NAVIGATION",
            font=FONTS["tiny"], text_color=COLORS["text_muted"], anchor="w",
        )
        nav_label.pack(fill="x", padx=SPACING["lg"], pady=(0, SPACING["sm"]))

        nav_items = [
            ("dashboard", "Dashboard", NAV_ICONS["dashboard"]),
            ("password", "Password Analysis", NAV_ICONS["password"]),
            ("hash", "Hash Audit", NAV_ICONS["hash"]),
            ("reports", "Reports", NAV_ICONS["reports"]),
        ]

        for view_name, label, icon in nav_items:
            self._create_nav_item(view_name, label, icon)

        # --- Spacer ---
        spacer = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        spacer.pack(fill="both", expand=True)

        # --- Bottom Section ---
        bottom_frame = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        bottom_frame.pack(fill="x", padx=SPACING["lg"], pady=(0, SPACING["lg"]))

        # Divider
        ctk.CTkFrame(
            bottom_frame, fg_color=COLORS["divider"], height=1,
        ).pack(fill="x", pady=(0, SPACING["md"]))

        # Status indicator
        status_row = ctk.CTkFrame(bottom_frame, fg_color="transparent")
        status_row.pack(fill="x", pady=(0, SPACING["sm"]))

        # Green dot = active
        dot = ctk.CTkFrame(status_row, fg_color=COLORS["success"], width=6, height=6, corner_radius=3)
        dot.pack(side="left", padx=(0, SPACING["sm"]))

        ctk.CTkLabel(
            status_row, text="Local Mode • Offline",
            font=FONTS["tiny"], text_color=COLORS["text_muted"],
        ).pack(side="left")

        # Version badge
        version_frame = ctk.CTkFrame(
            bottom_frame, fg_color=COLORS["bg_tertiary"], corner_radius=4,
        )
        version_frame.pack(fill="x", pady=(SPACING["sm"], 0))

        version_inner = ctk.CTkFrame(version_frame, fg_color="transparent")
        version_inner.pack(padx=SPACING["md"], pady=SPACING["sm"])

        ctk.CTkLabel(
            version_inner, text="v0.3.1",
            font=FONTS["small_bold"], text_color=COLORS["text_secondary"],
        ).pack(side="left")

        ctk.CTkLabel(
            version_inner, text=" • Sahil Wade",
            font=FONTS["small"], text_color=COLORS["text_muted"],
        ).pack(side="left")

        # === Content Area ===
        self.content_area = ctk.CTkFrame(
            self, fg_color=COLORS["bg_primary"], corner_radius=0,
        )
        self.content_area.pack(side="right", fill="both", expand=True)

    def _create_nav_item(self, view_name: str, label: str, icon: str):
        """Create a single navigation button with indicator."""
        container = ctk.CTkFrame(self.sidebar, fg_color="transparent", height=DIMENSIONS["nav_item_height"])
        container.pack(fill="x", padx=SPACING["sm"], pady=1)
        container.pack_propagate(False)

        # Active indicator bar (left edge)
        indicator = ctk.CTkFrame(
            container, fg_color="transparent",
            width=3, corner_radius=2,
        )
        indicator.pack(side="left", fill="y", padx=(0, 0), pady=SPACING["sm"])
        self._nav_indicators[view_name] = indicator

        # Button
        btn = ctk.CTkButton(
            container,
            text=f" {icon}   {label}",
            font=FONTS["nav_item"],
            anchor="w",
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
        """Switch to the specified view with nav state update."""
        if view_name == self._current_view_name:
            return

        # Destroy current view
        if self._current_view:
            self._current_view.destroy()

        # Update navigation styling
        for name, btn in self._nav_buttons.items():
            indicator = self._nav_indicators[name]
            if name == view_name:
                btn.configure(
                    fg_color=COLORS["bg_tertiary"],
                    text_color=COLORS["text_primary"],
                    font=FONTS["nav_item_active"],
                )
                indicator.configure(fg_color=COLORS["accent"])
            else:
                btn.configure(
                    fg_color="transparent",
                    text_color=COLORS["text_secondary"],
                    font=FONTS["nav_item"],
                )
                indicator.configure(fg_color="transparent")

        # Create new view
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

    def run(self):
        """Start the application main loop."""
        self.mainloop()
