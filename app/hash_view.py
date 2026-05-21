"""
Hash Identification and Audit view.
Identify hash types and run educational dictionary attacks.

Author: Sahil Wade
"""

import customtkinter as ctk
from pathlib import Path
from app.theme import COLORS, FONTS, DIMENSIONS
from core.hash_identifier import identify_hash, get_hash_security_rating, validate_hash_format
from core.dictionary_attack import DictionaryAttackSimulator, quick_hash
from core.utils import get_wordlists_dir, format_duration


class HashAuditView(ctk.CTkFrame):
    """Hash identification and dictionary attack simulation panel."""

    def __init__(self, parent, app_state):
        super().__init__(parent, fg_color=COLORS["bg_dark"])
        self.app_state = app_state
        self.simulator = DictionaryAttackSimulator()
        self._attack_running = False
        self._build_ui()

    def _build_ui(self):
        header = ctk.CTkLabel(
            self, text="Hash Identifier & Audit",
            font=FONTS["heading"], text_color=COLORS["text_primary"], anchor="w",
        )
        header.pack(fill="x", padx=24, pady=(24, 4))

        desc = ctk.CTkLabel(
            self,
            text="Identify hash types and simulate dictionary attacks (educational only)",
            font=FONTS["small"], text_color=COLORS["text_secondary"], anchor="w",
        )
        desc.pack(fill="x", padx=24, pady=(0, 20))

        # Hash input section
        input_card = ctk.CTkFrame(self, fg_color=COLORS["bg_card"], corner_radius=8)
        input_card.pack(fill="x", padx=24, pady=(0, 12))

        ctk.CTkLabel(
            input_card, text="Hash value:",
            font=FONTS["body"], text_color=COLORS["text_secondary"], anchor="w",
        ).pack(fill="x", padx=16, pady=(12, 4))

        self.hash_entry = ctk.CTkEntry(
            input_card, placeholder_text="Paste a hash to identify...",
            font=FONTS["mono"], height=DIMENSIONS["input_height"],
            fg_color=COLORS["bg_input"], border_color=COLORS["border"],
            text_color=COLORS["text_primary"],
        )
        self.hash_entry.pack(fill="x", padx=16, pady=(0, 8))


        # Buttons row
        btn_row = ctk.CTkFrame(input_card, fg_color="transparent")
        btn_row.pack(fill="x", padx=16, pady=(0, 12))

        identify_btn = ctk.CTkButton(
            btn_row, text="Identify Hash", command=self._identify,
            font=FONTS["body"], fg_color=COLORS["accent"],
            hover_color=COLORS["accent_hover"],
            height=DIMENSIONS["button_height"], width=120,
        )
        identify_btn.pack(side="left", padx=(0, 8))

        self.attack_btn = ctk.CTkButton(
            btn_row, text="Run Dictionary Audit", command=self._start_attack,
            font=FONTS["body"], fg_color="#2a6f97",
            hover_color="#3a8fbf",
            height=DIMENSIONS["button_height"], width=160,
        )
        self.attack_btn.pack(side="left", padx=(0, 8))

        self.stop_btn = ctk.CTkButton(
            btn_row, text="Stop", command=self._stop_attack,
            font=FONTS["body"], fg_color=COLORS["error"],
            hover_color="#ff6b6b",
            height=DIMENSIONS["button_height"], width=70,
            state="disabled",
        )
        self.stop_btn.pack(side="left")

        # Progress bar
        self.progress_frame = ctk.CTkFrame(self, fg_color=COLORS["bg_card"], corner_radius=8)
        self.progress_frame.pack(fill="x", padx=24, pady=(0, 12))

        self.progress_label = ctk.CTkLabel(
            self.progress_frame, text="Idle",
            font=FONTS["small"], text_color=COLORS["text_muted"], anchor="w",
        )
        self.progress_label.pack(fill="x", padx=16, pady=(10, 4))

        self.progress_bar = ctk.CTkProgressBar(
            self.progress_frame, progress_color=COLORS["accent"],
            fg_color=COLORS["progress_bg"], height=8,
        )
        self.progress_bar.pack(fill="x", padx=16, pady=(0, 10))
        self.progress_bar.set(0)

        # Results area
        self.results_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.results_frame.pack(fill="both", expand=True, padx=24, pady=(0, 24))


    def _identify(self):
        """Identify the hash type from user input."""
        hash_val = self.hash_entry.get().strip()
        if not hash_val:
            return

        results = identify_hash(hash_val)

        # Update app state
        stats = self.app_state.setdefault("stats", {})
        stats["hashes_identified"] = stats.get("hashes_identified", 0) + 1

        from datetime import datetime
        history = self.app_state.setdefault("history", [])
        if results:
            detail = f"Type: {results[0].hash_type} ({results[0].confidence} confidence)"
        else:
            detail = "No match found"
        history.append({
            "time": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "action": "Hash identified",
            "detail": detail,
        })

        self._show_identification_results(results)

    def _show_identification_results(self, results):
        """Display hash identification results."""
        for widget in self.results_frame.winfo_children():
            widget.destroy()

        if not results:
            ctk.CTkLabel(
                self.results_frame,
                text="Could not identify hash format. Check the input and try again.",
                font=FONTS["body"], text_color=COLORS["warning"],
            ).pack(pady=20)
            return

        for info in results:
            card = ctk.CTkFrame(self.results_frame, fg_color=COLORS["bg_card"], corner_radius=8)
            card.pack(fill="x", pady=(0, 8))

            # Hash type header
            header_row = ctk.CTkFrame(card, fg_color="transparent")
            header_row.pack(fill="x", padx=16, pady=(12, 4))

            ctk.CTkLabel(
                header_row, text=info.hash_type,
                font=FONTS["subheading"], text_color=COLORS["accent"],
            ).pack(side="left")

            conf_color = {"high": COLORS["success"], "medium": COLORS["warning"],
                         "low": COLORS["text_muted"]}.get(info.confidence, COLORS["text_muted"])
            ctk.CTkLabel(
                header_row, text=f"  ({info.confidence} confidence)",
                font=FONTS["small"], text_color=conf_color,
            ).pack(side="left")

            # Description
            ctk.CTkLabel(
                card, text=info.description,
                font=FONTS["body"], text_color=COLORS["text_secondary"], anchor="w",
            ).pack(fill="x", padx=16, pady=(0, 4))

            # Security info
            sec = get_hash_security_rating(info.hash_type)
            if sec.get("security") != "unknown":
                sec_color = {
                    "insecure": COLORS["error"], "weak": COLORS["warning"],
                    "secure": COLORS["success"], "recommended": COLORS["success"],
                }.get(sec["security"], COLORS["text_muted"])

                ctk.CTkLabel(
                    card, text=f"Security: {sec['security'].upper()} — {sec['notes']}",
                    font=FONTS["small"], text_color=sec_color, anchor="w", wraplength=500,
                ).pack(fill="x", padx=16, pady=(0, 12))


    def _start_attack(self):
        """Start dictionary attack simulation in background thread."""
        hash_val = self.hash_entry.get().strip()
        if not hash_val or self._attack_running:
            return

        # Find available wordlist
        wl_dir = get_wordlists_dir()
        wordlists = list(wl_dir.glob("*.txt"))
        if not wordlists:
            self.progress_label.configure(
                text="No wordlists found in wordlists/ directory",
                text_color=COLORS["error"],
            )
            return

        wordlist_path = str(wordlists[0])  # use first available

        # Detect algorithm from hash length
        results = identify_hash(hash_val)
        if not results:
            self.progress_label.configure(
                text="Cannot determine hash algorithm. Identify first.",
                text_color=COLORS["warning"],
            )
            return

        algo_map = {"MD5": "md5", "SHA-1": "sha1", "SHA-256": "sha256", "SHA-512": "sha512"}
        algorithm = None
        for r in results:
            if r.hash_type in algo_map:
                algorithm = algo_map[r.hash_type]
                break

        if not algorithm:
            self.progress_label.configure(
                text="Dictionary attack only supports MD5/SHA1/SHA256/SHA512",
                text_color=COLORS["warning"],
            )
            return

        self._attack_running = True
        self.attack_btn.configure(state="disabled")
        self.stop_btn.configure(state="normal")
        self.progress_label.configure(text="Starting audit...", text_color=COLORS["text_secondary"])
        self.progress_bar.set(0)

        self.simulator.run_attack_threaded(
            target_hash=hash_val,
            algorithm=algorithm,
            wordlist_path=wordlist_path,
            on_progress=self._on_progress,
            on_complete=self._on_complete,
        )

    def _stop_attack(self):
        """Stop the running attack."""
        self.simulator.stop()
        self._attack_running = False
        self.attack_btn.configure(state="normal")
        self.stop_btn.configure(state="disabled")
        self.progress_label.configure(text="Stopped by user", text_color=COLORS["warning"])

    def _on_progress(self, progress):
        """Update progress bar (called from worker thread)."""
        try:
            self.progress_bar.set(progress.percent / 100)
            self.progress_label.configure(
                text=f"Testing: {progress.current_candidate[:30]}... "
                     f"({progress.current_word}/{progress.total_words})",
                text_color=COLORS["text_secondary"],
            )
        except Exception:
            pass  # UI might be destroyed

    def _on_complete(self, result):
        """Handle attack completion (called from worker thread)."""
        self._attack_running = False
        try:
            self.attack_btn.configure(state="normal")
            self.stop_btn.configure(state="disabled")

            if result.found:
                self.progress_bar.set(1.0)
                self.progress_label.configure(
                    text=f"FOUND: '{result.plaintext}' in {format_duration(result.elapsed_time)} "
                         f"({result.attempts} attempts, {result.speed} h/s)",
                    text_color=COLORS["success"],
                )
            else:
                self.progress_label.configure(
                    text=f"Not found. Tested {result.attempts} candidates in "
                         f"{format_duration(result.elapsed_time)} ({result.speed} h/s)",
                    text_color=COLORS["text_muted"],
                )
        except Exception:
            pass
