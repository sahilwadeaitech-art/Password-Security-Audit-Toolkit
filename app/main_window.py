"""
Main application window with sidebar navigation.

Author: Sahil Wade
"""

import customtkinter as ctk
from app.theme import COLORS, FONTS, DIMENSIONS
from app.dashboard import DashboardView
from app.password_view import PasswordAnalysisView
from app.hash_view import HashAuditView
from app.report_view import ReportView


class MainWindow(ctk.CTk):
    """Root application window with navigation sidebar."""

    def __init__(self):
        super().__init__()

        # Window config
        self.title("Password Security Audit Toolkit")
        self.geometry("1100x700")
        self.minsize(900, 600)

        # Set dark appearance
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
        self._nav_buttons = {}
        self._build_layout()
        self._show_view("dashboard")


    def _build_layout(self):
        """Create the sidebar + content area layout."""
        self.configure(fg_color=COLORS["bg_dark"])

        # Sidebar
        self.sidebar = ctk.CTkFrame(
            self, fg_color=COLORS["bg_card"],
            width=DIMENSIONS["sidebar_width"], corner_radius=0,
        )
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        # App title in sidebar
        title_frame = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        title_frame.pack(fill="x", padx=16, pady=(20, 24))

        ctk.CTkLabel(
            title_frame, text="PassAudit",
            font=("Segoe UI", 16, "bold"), text_color=COLORS["accent"],
        ).pack(anchor="w")

        ctk.CTkLabel(
            title_frame, text="Security Toolkit",
            font=FONTS["small"], text_color=COLORS["text_muted"],
        ).pack(anchor="w")

        # Navigation buttons
        nav_items = [
            ("dashboard", "Dashboard"),
            ("password", "Password Analysis"),
            ("hash", "Hash Audit"),
            ("reports", "Reports"),
        ]

        for view_name, label in nav_items:
            btn = ctk.CTkButton(
                self.sidebar, text=f"  {label}",
                font=FONTS["body"], anchor="w",
                fg_color="transparent",
                text_color=COLORS["text_secondary"],
                hover_color=COLORS["bg_input"],
                height=38,
                command=lambda v=view_name: self._show_view(v),
            )
            btn.pack(fill="x", padx=8, pady=2)
            self._nav_buttons[view_name] = btn

        # Version info at bottom of sidebar
        spacer = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        spacer.pack(fill="both", expand=True)

        ctk.CTkLabel(
            self.sidebar, text="v0.3.1  •  Sahil Wade",
            font=FONTS["small"], text_color=COLORS["text_muted"],
        ).pack(pady=(0, 16))

        # Content area
        self.content_area = ctk.CTkFrame(self, fg_color=COLORS["bg_dark"], corner_radius=0)
        self.content_area.pack(side="right", fill="both", expand=True)


    def _show_view(self, view_name: str):
        """Switch to the specified view."""
        # Destroy current view
        if self._current_view:
            self._current_view.destroy()

        # Update nav button styling
        for name, btn in self._nav_buttons.items():
            if name == view_name:
                btn.configure(
                    fg_color=COLORS["bg_input"],
                    text_color=COLORS["text_primary"],
                )
            else:
                btn.configure(
                    fg_color="transparent",
                    text_color=COLORS["text_secondary"],
                )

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

    def run(self):
        """Start the application main loop."""
        self.mainloop()
