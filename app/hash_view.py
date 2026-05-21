"""
Hash Identification and Audit view.
Modern card layout with status badges, audit history log,
filter/search bar, and animated progress tracking.

Author: Sahil Wade
"""

import customtkinter as ctk
from datetime import datetime
from app.theme import (
    COLORS, FONTS, DIMENSIONS, SPACING, TIMING,
    get_status_style,
)
from core.hash_identifier import identify_hash, get_hash_security_rating
from core.dictionary_attack import DictionaryAttackSimulator
from core.utils import get_wordlists_dir, format_duration


class HashAuditView(ctk.CTkFrame):
    """Hash identification and dictionary attack simulation with audit log."""

    def __init__(self, parent, app_state):
        super().__init__(parent, fg_color=COLORS["bg_primary"])
        self.app_state = app_state
        self.simulator = DictionaryAttackSimulator()
        self._attack_running = False
        self._audit_log = []  # local session log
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
            hdr, text="Hash Identifier & Audit",
            font=FONTS["heading"], text_color=COLORS["text_primary"],
        ).pack(side="left")

        edu_badge = ctk.CTkFrame(hdr, fg_color=COLORS["warning_bg"], corner_radius=6)
        edu_badge.pack(side="right")
        ctk.CTkLabel(
            edu_badge, text="  Educational Only  ",
            font=FONTS["tiny"], text_color=COLORS["warning"],
        ).pack(padx=6, pady=4)

        ctk.CTkLabel(
            c, text="Identify hash algorithms and simulate dictionary-based auditing (local/offline only)",
            font=FONTS["small"], text_color=COLORS["text_muted"], anchor="w",
        ).pack(fill="x", padx=SPACING["xl"], pady=(0, SPACING["lg"]))

        # ── Input Card ──
        input_card = ctk.CTkFrame(
            c, fg_color=COLORS["bg_card"],
            corner_radius=DIMENSIONS["card_radius"],
            border_width=DIMENSIONS["card_border_width"],
            border_color=COLORS["border"],
        )
        input_card.pack(fill="x", padx=SPACING["xl"], pady=(0, SPACING["md"]))

        inp = ctk.CTkFrame(input_card, fg_color="transparent")
        inp.pack(fill="x", padx=SPACING["xl"], pady=SPACING["xl"])

        ctk.CTkLabel(
            inp, text="Hash Value",
            font=FONTS["body_medium"], text_color=COLORS["text_primary"], anchor="w",
        ).pack(fill="x", pady=(0, SPACING["sm"]))

        self.hash_entry = ctk.CTkEntry(
            inp,
            placeholder_text="Paste a hash to identify (MD5, SHA-256, bcrypt, etc.)...",
            font=FONTS["mono"],
            height=DIMENSIONS["input_height"],
            fg_color=COLORS["bg_input"],
            border_color=COLORS["border_muted"],
            border_width=DIMENSIONS["input_border_width"],
            text_color=COLORS["text_primary"],
            corner_radius=DIMENSIONS["input_radius"],
        )
        self.hash_entry.pack(fill="x", pady=(0, SPACING["md"]))
        self.hash_entry.bind("<Return>", lambda e: self._identify())

        # Button row
        btn_row = ctk.CTkFrame(inp, fg_color="transparent")
        btn_row.pack(fill="x")

        ctk.CTkButton(
            btn_row, text="Identify Hash",
            command=self._identify,
            font=FONTS["body_medium"],
            fg_color=COLORS["accent"],
            hover_color=COLORS["accent_hover"],
            height=DIMENSIONS["button_height"],
            corner_radius=DIMENSIONS["button_radius"],
            width=130,
        ).pack(side="left", padx=(0, SPACING["sm"]))

        self.attack_btn = ctk.CTkButton(
            btn_row, text="Run Dictionary Audit",
            command=self._start_attack,
            font=FONTS["body_medium"],
            fg_color=COLORS["accent_muted"],
            hover_color=COLORS["accent"],
            height=DIMENSIONS["button_height"],
            corner_radius=DIMENSIONS["button_radius"],
            width=170,
        )
        self.attack_btn.pack(side="left", padx=(0, SPACING["sm"]))

        self.stop_btn = ctk.CTkButton(
            btn_row, text="Stop",
            command=self._stop_attack,
            font=FONTS["body_medium"],
            fg_color=COLORS["bg_tertiary"],
            hover_color=COLORS["error"],
            text_color=COLORS["text_secondary"],
            height=DIMENSIONS["button_height"],
            corner_radius=DIMENSIONS["button_radius"],
            width=80,
            state="disabled",
        )
        self.stop_btn.pack(side="left")

        ctk.CTkLabel(
            inp, text="Dictionary audit tests the hash against a local wordlist to demonstrate weak password risks.",
            font=FONTS["tiny"], text_color=COLORS["text_muted"], anchor="w",
        ).pack(fill="x", pady=(SPACING["sm"], 0))

        # ── Progress Card ──
        prog_card = ctk.CTkFrame(
            c, fg_color=COLORS["bg_card"],
            corner_radius=DIMENSIONS["card_radius"],
            border_width=DIMENSIONS["card_border_width"],
            border_color=COLORS["border"],
        )
        prog_card.pack(fill="x", padx=SPACING["xl"], pady=(0, SPACING["md"]))

        prog_inner = ctk.CTkFrame(prog_card, fg_color="transparent")
        prog_inner.pack(fill="x", padx=SPACING["xl"], pady=SPACING["lg"])

        prog_hdr = ctk.CTkFrame(prog_inner, fg_color="transparent")
        prog_hdr.pack(fill="x", pady=(0, SPACING["sm"]))

        ctk.CTkLabel(
            prog_hdr, text="Audit Progress",
            font=FONTS["small_bold"], text_color=COLORS["text_secondary"],
        ).pack(side="left")

        self.status_badge_frame = ctk.CTkFrame(
            prog_hdr, fg_color=COLORS["bg_tertiary"], corner_radius=DIMENSIONS["badge_radius"],
        )
        self.status_badge_frame.pack(side="right")
        self.status_badge_label = ctk.CTkLabel(
            self.status_badge_frame, text=" IDLE ",
            font=FONTS["badge"], text_color=COLORS["text_muted"],
        )
        self.status_badge_label.pack(padx=6, pady=2)

        self.progress_bar = ctk.CTkProgressBar(
            prog_inner, progress_color=COLORS["accent"],
            fg_color=COLORS["progress_bg"],
            height=DIMENSIONS["progress_height_lg"],
            corner_radius=DIMENSIONS["progress_radius"],
        )
        self.progress_bar.pack(fill="x", pady=(0, SPACING["sm"]))
        self.progress_bar.set(0)

        self.progress_label = ctk.CTkLabel(
            prog_inner, text="Waiting for input...",
            font=FONTS["mono_tiny"], text_color=COLORS["text_muted"], anchor="w",
        )
        self.progress_label.pack(fill="x")

        # ── Results Area ──
        self.results_frame = ctk.CTkFrame(c, fg_color="transparent")
        self.results_frame.pack(fill="x", padx=SPACING["xl"], pady=(0, SPACING["md"]))

        # ── Audit History Log ──
        self.log_section = ctk.CTkFrame(c, fg_color="transparent")
        self.log_section.pack(fill="x", padx=SPACING["xl"], pady=(0, SPACING["xl"]))

    # ─────────────────────────────
    # IDENTIFY
    # ─────────────────────────────

    def _identify(self):
        hash_val = self.hash_entry.get().strip()
        if not hash_val:
            return

        results = identify_hash(hash_val)

        stats = self.app_state.setdefault("stats", {})
        stats["hashes_identified"] = stats.get("hashes_identified", 0) + 1

        history = self.app_state.setdefault("history", [])
        detail = f"Type: {results[0].hash_type} ({results[0].confidence})" if results else "No match"
        history.append({
            "time": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "action": "Hash identified",
            "detail": detail,
        })

        # Local audit log
        self._audit_log.append({
            "time": datetime.now().strftime("%H:%M:%S"),
            "action": "identify",
            "hash_short": hash_val[:16] + "..." if len(hash_val) > 16 else hash_val,
            "result": results[0].hash_type if results else "Unknown",
            "status": "success" if results else "warning",
        })

        self._show_results(results)
        self._render_audit_log()

    def _show_results(self, results):
        for w in self.results_frame.winfo_children():
            w.destroy()

        if not results:
            card = ctk.CTkFrame(
                self.results_frame, fg_color=COLORS["bg_card"],
                corner_radius=DIMENSIONS["card_radius"],
                border_width=DIMENSIONS["card_border_width"],
                border_color=COLORS["border"],
            )
            card.pack(fill="x", pady=SPACING["sm"])
            inner = ctk.CTkFrame(card, fg_color="transparent")
            inner.pack(padx=SPACING["xl"], pady=SPACING["lg"])
            ctk.CTkLabel(inner, text="No Match Found", font=FONTS["subheading"], text_color=COLORS["warning"]).pack(anchor="w")
            ctk.CTkLabel(inner, text="Verify the hash is complete and correctly pasted.", font=FONTS["small"], text_color=COLORS["text_secondary"], wraplength=500).pack(anchor="w", pady=(SPACING["xs"], 0))
            return

        # Results header
        r_hdr = ctk.CTkFrame(self.results_frame, fg_color="transparent")
        r_hdr.pack(fill="x", pady=(0, SPACING["sm"]))
        ctk.CTkLabel(r_hdr, text="Identification Results", font=FONTS["subheading"], text_color=COLORS["text_primary"]).pack(side="left")
        cnt = ctk.CTkFrame(r_hdr, fg_color=COLORS["bg_tertiary"], corner_radius=DIMENSIONS["badge_radius"])
        cnt.pack(side="left", padx=(SPACING["sm"], 0))
        ctk.CTkLabel(cnt, text=f" {len(results)} ", font=FONTS["badge"], text_color=COLORS["text_secondary"]).pack(padx=4, pady=2)

        for info in results:
            self._result_card(info)

    def _result_card(self, info):
        card = ctk.CTkFrame(
            self.results_frame, fg_color=COLORS["bg_card"],
            corner_radius=DIMENSIONS["card_radius"],
            border_width=DIMENSIONS["card_border_width"],
            border_color=COLORS["border"],
        )
        card.pack(fill="x", pady=(0, SPACING["sm"]))

        inner = ctk.CTkFrame(card, fg_color="transparent")
        inner.pack(fill="x", padx=SPACING["xl"], pady=SPACING["lg"])

        # Top: type + confidence + bits
        top = ctk.CTkFrame(inner, fg_color="transparent")
        top.pack(fill="x", pady=(0, SPACING["sm"]))

        ctk.CTkLabel(top, text=info.hash_type, font=FONTS["subheading"], text_color=COLORS["accent"]).pack(side="left")

        conf_key = {"high": "success", "medium": "warning", "low": "neutral"}.get(info.confidence, "neutral")
        conf_style = get_status_style(conf_key)
        conf_badge = ctk.CTkFrame(top, fg_color=conf_style["bg"], corner_radius=DIMENSIONS["badge_radius"])
        conf_badge.pack(side="left", padx=(SPACING["sm"], 0))
        ctk.CTkLabel(conf_badge, text=f" {info.confidence.upper()} ", font=FONTS["badge"], text_color=conf_style["text"]).pack(padx=4, pady=2)

        if info.bit_length:
            ctk.CTkLabel(top, text=f"{info.bit_length}-bit", font=FONTS["mono_small"], text_color=COLORS["text_muted"]).pack(side="right")

        # Description
        ctk.CTkLabel(inner, text=info.description, font=FONTS["body"], text_color=COLORS["text_secondary"], anchor="w").pack(fill="x", pady=(0, SPACING["sm"]))

        # Security rating
        sec = get_hash_security_rating(info.hash_type)
        if sec.get("security") != "unknown":
            ctk.CTkFrame(inner, fg_color=COLORS["divider"], height=1).pack(fill="x", pady=SPACING["sm"])

            sec_row = ctk.CTkFrame(inner, fg_color="transparent")
            sec_row.pack(fill="x")

            sec_colors = {"insecure": COLORS["error"], "weak": COLORS["warning"], "secure": COLORS["success"], "recommended": COLORS["success"]}
            sec_color = sec_colors.get(sec["security"], COLORS["text_muted"])

            ctk.CTkFrame(sec_row, fg_color=sec_color, width=8, height=8, corner_radius=4).pack(side="left", padx=(0, SPACING["sm"]))
            ctk.CTkLabel(sec_row, text=f"Security: {sec['security'].upper()}", font=FONTS["small_bold"], text_color=sec_color).pack(side="left")

            if sec.get("recommendation"):
                ctk.CTkLabel(inner, text=f"→ {sec['recommendation']}", font=FONTS["small"], text_color=COLORS["text_muted"], anchor="w").pack(fill="x", pady=(SPACING["xs"], 0))

    # ─────────────────────────────
    # DICTIONARY ATTACK
    # ─────────────────────────────

    def _start_attack(self):
        hash_val = self.hash_entry.get().strip()
        if not hash_val or self._attack_running:
            return

        wl_dir = get_wordlists_dir()
        wordlists = list(wl_dir.glob("*.txt"))
        if not wordlists:
            self._set_status("error", "No wordlists found in wordlists/ directory")
            return

        results = identify_hash(hash_val)
        if not results:
            self._set_status("warning", "Cannot determine algorithm. Identify the hash first.")
            return

        algo_map = {"MD5": "md5", "SHA-1": "sha1", "SHA-256": "sha256", "SHA-512": "sha512"}
        algorithm = None
        for r in results:
            if r.hash_type in algo_map:
                algorithm = algo_map[r.hash_type]
                break

        if not algorithm:
            self._set_status("warning", "Only MD5/SHA-1/SHA-256/SHA-512 supported for dictionary audit")
            return

        self._attack_running = True
        self.attack_btn.configure(state="disabled")
        self.stop_btn.configure(state="normal", text_color=COLORS["error"])
        self._set_status("running", "Starting audit...")
        self.progress_bar.set(0)

        self.simulator.run_attack_threaded(
            target_hash=hash_val,
            algorithm=algorithm,
            wordlist_path=str(wordlists[0]),
            on_progress=self._on_progress,
            on_complete=self._on_complete,
        )

    def _stop_attack(self):
        self.simulator.stop()
        self._attack_running = False
        self.attack_btn.configure(state="normal")
        self.stop_btn.configure(state="disabled", text_color=COLORS["text_secondary"])
        self._set_status("warning", "Stopped by user")

        self._audit_log.append({
            "time": datetime.now().strftime("%H:%M:%S"),
            "action": "audit",
            "hash_short": "—",
            "result": "Stopped",
            "status": "warning",
        })
        self._render_audit_log()

    def _on_progress(self, progress):
        try:
            self.progress_bar.set(progress.percent / 100)
            candidate = progress.current_candidate[:30]
            self.progress_label.configure(
                text=f"Testing: {candidate}...  ({progress.current_word:,}/{progress.total_words:,})",
                text_color=COLORS["text_secondary"],
            )
        except Exception:
            pass

    def _on_complete(self, result):
        self._attack_running = False
        try:
            self.attack_btn.configure(state="normal")
            self.stop_btn.configure(state="disabled", text_color=COLORS["text_secondary"])

            if result.found:
                self.progress_bar.set(1.0)
                self._set_status("success", "MATCH FOUND")
                self.progress_label.configure(
                    text=f"Plaintext: \"{result.plaintext}\" • {format_duration(result.elapsed_time)} • "
                         f"{result.attempts:,} attempts • {result.speed:,.0f} H/s",
                    text_color=COLORS["success"],
                )
                log_result = f"Found: {result.plaintext}"
                log_status = "error"  # red = password was weak
            else:
                self._set_status("neutral", "NOT FOUND")
                self.progress_label.configure(
                    text=f"Exhausted wordlist • {result.attempts:,} candidates • "
                         f"{format_duration(result.elapsed_time)} • {result.speed:,.0f} H/s",
                    text_color=COLORS["text_muted"],
                )
                log_result = "Not found"
                log_status = "success"  # green = password resisted

            self._audit_log.append({
                "time": datetime.now().strftime("%H:%M:%S"),
                "action": "audit",
                "hash_short": result.target_hash[:16] + "...",
                "result": log_result,
                "status": log_status,
            })
            self._render_audit_log()
        except Exception:
            pass

    def _set_status(self, status: str, text: str = ""):
        status_map = {
            "running": (COLORS["accent"], COLORS["text_primary"], " RUNNING "),
            "success": (COLORS["success"], COLORS["bg_primary"], " FOUND "),
            "neutral": (COLORS["bg_tertiary"], COLORS["text_muted"], " NOT FOUND "),
            "warning": (COLORS["warning"], COLORS["bg_primary"], " WARNING "),
            "error": (COLORS["error"], COLORS["text_primary"], " ERROR "),
        }
        bg, fg, badge_text = status_map.get(status, (COLORS["bg_tertiary"], COLORS["text_muted"], " IDLE "))
        self.status_badge_frame.configure(fg_color=bg)
        self.status_badge_label.configure(text=badge_text, text_color=fg)
        if text:
            self.progress_label.configure(text=text)

    # ─────────────────────────────
    # AUDIT HISTORY LOG
    # ─────────────────────────────

    def _render_audit_log(self):
        for w in self.log_section.winfo_children():
            w.destroy()

        if not self._audit_log:
            return

        # Header
        hdr = ctk.CTkFrame(self.log_section, fg_color="transparent")
        hdr.pack(fill="x", pady=(0, SPACING["sm"]))

        ctk.CTkLabel(hdr, text="Audit Log", font=FONTS["subheading"], text_color=COLORS["text_primary"]).pack(side="left")

        cnt = ctk.CTkFrame(hdr, fg_color=COLORS["bg_tertiary"], corner_radius=DIMENSIONS["badge_radius"])
        cnt.pack(side="left", padx=(SPACING["sm"], 0))
        ctk.CTkLabel(cnt, text=f" {len(self._audit_log)} ", font=FONTS["badge"], text_color=COLORS["text_secondary"]).pack(padx=4, pady=2)

        # Filter
        self.log_filter = ctk.CTkEntry(
            self.log_section,
            placeholder_text="Filter log...",
            font=FONTS["small"],
            height=DIMENSIONS["button_height_sm"],
            fg_color=COLORS["bg_input"],
            border_color=COLORS["border_muted"],
            border_width=1,
            text_color=COLORS["text_primary"],
            corner_radius=DIMENSIONS["button_radius_sm"],
            width=180,
        )
        self.log_filter.pack(anchor="w", pady=(0, SPACING["sm"]))
        self.log_filter.bind("<KeyRelease>", lambda e: self._draw_log_rows())

        # Log card
        self.log_card = ctk.CTkFrame(
            self.log_section, fg_color=COLORS["bg_card"],
            corner_radius=DIMENSIONS["card_radius"],
            border_width=DIMENSIONS["card_border_width"],
            border_color=COLORS["border"],
        )
        self.log_card.pack(fill="x")
        self._draw_log_rows()

    def _draw_log_rows(self):
        for w in self.log_card.winfo_children():
            w.destroy()

        filter_text = ""
        if hasattr(self, "log_filter"):
            filter_text = self.log_filter.get().strip().lower()

        entries = self._audit_log[::-1][:15]
        if filter_text:
            entries = [e for e in entries if filter_text in e["result"].lower() or filter_text in e["action"]]

        if not entries:
            ctk.CTkLabel(self.log_card, text="No matching entries", font=FONTS["small"], text_color=COLORS["text_muted"]).pack(pady=SPACING["lg"])
            return

        for i, entry in enumerate(entries):
            row = ctk.CTkFrame(self.log_card, fg_color="transparent")
            row.pack(fill="x", padx=SPACING["lg"], pady=(SPACING["sm"], 0 if i < len(entries) - 1 else SPACING["sm"]))

            # Timestamp
            ctk.CTkLabel(row, text=entry["time"], font=FONTS["mono_tiny"], text_color=COLORS["text_muted"], width=60).pack(side="left")

            # Action badge
            action_color = COLORS["accent"] if entry["action"] == "identify" else COLORS["chart_purple"]
            a_badge = ctk.CTkFrame(row, fg_color=action_color + "20", corner_radius=3)
            a_badge.pack(side="left", padx=(SPACING["sm"], SPACING["md"]))
            ctk.CTkLabel(a_badge, text=f" {entry['action'].upper()} ", font=FONTS["badge"], text_color=action_color).pack(padx=3, pady=1)

            # Hash snippet
            ctk.CTkLabel(row, text=entry["hash_short"], font=FONTS["mono_small"], text_color=COLORS["text_secondary"]).pack(side="left")

            # Result on right
            r_style = get_status_style(entry["status"])
            r_badge = ctk.CTkFrame(row, fg_color=r_style["bg"], corner_radius=3)
            r_badge.pack(side="right")
            ctk.CTkLabel(r_badge, text=f" {entry['result']} ", font=FONTS["badge"], text_color=r_style["text"]).pack(padx=4, pady=1)

            if i < len(entries) - 1:
                ctk.CTkFrame(self.log_card, fg_color=COLORS["divider"], height=1).pack(fill="x", padx=SPACING["lg"])
