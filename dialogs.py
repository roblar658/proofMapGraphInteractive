"""Native Tkinter Modal Dialogs: Voice Studio & Keyboard Shortcuts."""

from __future__ import annotations

import tkinter as tk
from typing import Callable

from themes import SPEAKER_COLOR_KEY, THEMES, scaled_font
from tts_engine import save_api_key


class VoiceStudioDialog(tk.Toplevel):
    """Native Tkinter Voice Studio modal showing engine status, local .env key entry, and everyday cast."""

    def __init__(
        self,
        parent: tk.Widget,
        theme_name: str,
        font_scale: int,
        voice_cast: dict,
        tts_status: dict | None,
        on_refresh_status: Callable[[Callable[[dict], None]], None],
    ) -> None:
        super().__init__(parent)
        self.theme_name = theme_name
        self.font_scale = font_scale
        self.voice_cast = voice_cast
        self.tts_status = tts_status
        self.on_refresh_status = on_refresh_status

        t = THEMES[theme_name]
        self.title("Voice Studio — Everyday Dialogue Cast (US English)")
        self.geometry("680x640")
        self.minsize(560, 520)
        self.configure(bg=t["bg_surface"])
        self.transient(parent)
        self.grab_set()
        self.bind("<Escape>", lambda _e: self.destroy())

        self._build_ui()
        self.on_refresh_status(self._on_status_updated)

    def _build_ui(self) -> None:
        t = THEMES[self.theme_name]

        hdr = tk.Frame(self, bg=t["bg_surface"], padx=18, pady=12)
        hdr.pack(fill="x")
        tk.Label(
            hdr,
            text="🎙 Voice Studio — Everyday Dialogue Voices (US English)",
            bg=t["bg_surface"],
            fg=t["text_primary"],
            font=scaled_font(12, self.font_scale, "bold"),
        ).pack(side="left")
        tk.Button(
            hdr,
            text="✕ Close",
            relief="flat",
            bd=0,
            cursor="hand2",
            bg=t["bg_elevated"],
            fg=t["text_primary"],
            font=scaled_font(9, self.font_scale, "bold"),
            padx=10,
            pady=4,
            command=self.destroy,
        ).pack(side="right")

        tk.Frame(self, height=2, bg=t["border_subtle"]).pack(fill="x")

        body = tk.Frame(self, bg=t["bg_surface"], padx=18, pady=14)
        body.pack(fill="both", expand=True)

        intro = (
            "Friendly everyday dialogues in the Explanation tab and the bottom-corner Cozy Proof Chat Companion "
            "are voiced in natural American English with live Warcraft 3–style mouth animation and local caching "
            "in audio_cache/. Configure a Studio Voice API key below to unlock full 24 kHz cast voices "
            "(Sulafat, Puck, Zephyr, Charon) and multi-speaker WAV chats."
        )
        tk.Label(
            body,
            text=intro,
            bg=t["bg_surface"],
            fg=t["text_secondary"],
            font=scaled_font(9, self.font_scale),
            anchor="w",
            justify="left",
            wraplength=630,
        ).pack(fill="x", pady=(0, 12))

        self.engines_wrap = tk.Frame(body, bg=t["bg_surface"])
        self.engines_wrap.pack(fill="x", pady=(0, 12))
        self._render_engines()

        key_card = tk.Frame(body, bg=t["bg_elevated"], highlightthickness=1, highlightbackground=t["border_strong"], padx=12, pady=10)
        key_card.pack(fill="x", pady=(0, 14))
        tk.Label(
            key_card,
            text="Studio Voice API Key (stored strictly locally in .env on this machine):",
            bg=t["bg_elevated"],
            fg=t["text_primary"],
            font=scaled_font(9, self.font_scale, "bold"),
            anchor="w",
        ).pack(fill="x")

        krow = tk.Frame(key_card, bg=t["bg_elevated"])
        krow.pack(fill="x", pady=(6, 0))
        self.key_var = tk.StringVar()
        self.key_entry = tk.Entry(
            krow,
            textvariable=self.key_var,
            show="•",
            bg=t["bg_surface"],
            fg=t["text_primary"],
            insertbackground=t["text_primary"],
            relief="flat",
            highlightthickness=2,
            highlightbackground=t["border_strong"],
            highlightcolor=t["focus_ring"],
            font=scaled_font(9, self.font_scale),
        )
        self.key_entry.pack(side="left", fill="x", expand=True, ipady=4, padx=(0, 8))
        tk.Button(
            krow,
            text="Save & Activate",
            relief="flat",
            bd=0,
            cursor="hand2",
            bg=t["accent_primary"],
            fg=t["accent_primary_fg"],
            font=scaled_font(9, self.font_scale, "bold"),
            padx=12,
            pady=5,
            command=self._save_key,
        ).pack(side="left")

        self.feedback_lbl = tk.Label(
            key_card,
            text="",
            bg=t["bg_elevated"],
            fg=t["cor_stroke"],
            font=scaled_font(8, self.font_scale, "bold"),
            anchor="w",
        )
        self.feedback_lbl.pack(fill="x", pady=(5, 0))

        tk.Label(
            body,
            text="Meet the Everyday Dialogue Cast",
            bg=t["bg_surface"],
            fg=t["text_primary"],
            font=scaled_font(10, self.font_scale, "bold"),
            anchor="w",
        ).pack(fill="x", pady=(0, 6))

        grid = tk.Frame(body, bg=t["bg_surface"])
        grid.pack(fill="x")
        grid.columnconfigure(0, weight=1)
        grid.columnconfigure(1, weight=1)

        for idx, (name, info) in enumerate(self.voice_cast.items()):
            r, c = divmod(idx, 2)
            col = t[SPEAKER_COLOR_KEY.get(info["accent_token"], "speaker_claire")]
            tile = tk.Frame(grid, bg=t["bg_elevated"], highlightthickness=1, highlightbackground=t["border_subtle"])
            tile.grid(row=r, column=c, sticky="nsew", padx=(0 if c == 0 else 5, 5 if c == 0 else 0), pady=4)
            tk.Frame(tile, width=5, bg=col).pack(side="left", fill="y")
            tb = tk.Frame(tile, bg=t["bg_elevated"], padx=10, pady=8)
            tb.pack(side="left", fill="both", expand=True)
            tk.Label(tb, text=name, bg=t["bg_elevated"], fg=t["text_primary"], font=scaled_font(9, self.font_scale, "bold"), anchor="w").pack(fill="x")
            tk.Label(tb, text=info["role"], bg=t["bg_elevated"], fg=t["text_secondary"], font=scaled_font(8, self.font_scale), anchor="w").pack(fill="x")
            tk.Label(tb, text=f"Voice profile: {info['voice_label']}", bg=t["bg_elevated"], fg=t["text_muted"], font=scaled_font(8, self.font_scale, "bold"), anchor="w").pack(fill="x", pady=(2, 0))

    def _render_engines(self) -> None:
        t = THEMES[self.theme_name]
        for w in self.engines_wrap.winfo_children():
            w.destroy()
        engines = (self.tts_status or {}).get("engines", {})
        if not engines:
            tk.Label(self.engines_wrap, text="Checking voice engines…", bg=t["bg_surface"], fg=t["text_muted"], font=scaled_font(9, self.font_scale)).pack(anchor="w")
            return

        for info in engines.values():
            ready = bool(info.get("configured"))
            card = tk.Frame(
                self.engines_wrap,
                bg=t["bg_elevated"],
                highlightthickness=1,
                highlightbackground=t["cor_stroke"] if ready else t["border_subtle"],
                padx=10,
                pady=7,
            )
            card.pack(fill="x", pady=3)
            top = tk.Frame(card, bg=t["bg_elevated"])
            top.pack(fill="x")
            tk.Label(top, text=info["name"], bg=t["bg_elevated"], fg=t["text_primary"], font=scaled_font(9, self.font_scale, "bold")).pack(side="left")
            tk.Label(
                top,
                text="Ready" if ready else "Not configured",
                bg=t["cor_badge_bg"] if ready else t["bg_surface"],
                fg=t["cor_badge_fg"] if ready else t["text_secondary"],
                font=scaled_font(8, self.font_scale, "bold"),
                padx=7,
                pady=1,
            ).pack(side="right")
            tk.Label(
                card,
                text=info.get("setup_hint", ""),
                bg=t["bg_elevated"],
                fg=t["text_secondary"],
                font=scaled_font(8, self.font_scale),
                anchor="w",
                justify="left",
                wraplength=600,
            ).pack(fill="x", pady=(3, 0))

    def _save_key(self) -> None:
        key = self.key_var.get().strip()
        save_api_key(key)
        self.key_var.set("")
        self.feedback_lbl.config(
            text="Saved! Studio Expressive Voices (24 kHz WAV) are now active."
            if key
            else "API key cleared. Switched to the next available voice engine."
        )
        self.on_refresh_status(self._on_status_updated)

    def _on_status_updated(self, status: dict) -> None:
        self.tts_status = status
        if self.winfo_exists():
            self.after(0, self._render_engines)


class ShortcutsDialog(tk.Toplevel):
    """Native Tkinter Keyboard Shortcuts & Accessibility Reference modal."""

    def __init__(self, parent: tk.Widget, theme_name: str, font_scale: int) -> None:
        super().__init__(parent)
        t = THEMES[theme_name]
        self.title("Keyboard Shortcuts & Accessibility")
        self.geometry("540x430")
        self.resizable(False, False)
        self.configure(bg=t["bg_surface"])
        self.transient(parent)
        self.grab_set()
        self.bind("<Escape>", lambda _e: self.destroy())

        hdr = tk.Frame(self, bg=t["bg_surface"], padx=18, pady=12)
        hdr.pack(fill="x")
        tk.Label(hdr, text="⌨ Keyboard Shortcuts & Accessibility", bg=t["bg_surface"], fg=t["text_primary"], font=scaled_font(12, font_scale, "bold")).pack(side="left")
        tk.Button(hdr, text="✕ Close", relief="flat", bd=0, cursor="hand2", bg=t["bg_elevated"], fg=t["text_primary"], font=scaled_font(9, font_scale, "bold"), padx=10, pady=4, command=self.destroy).pack(side="right")

        tk.Frame(self, height=2, bg=t["border_subtle"]).pack(fill="x")

        body = tk.Frame(self, bg=t["bg_surface"], padx=18, pady=14)
        body.pack(fill="both", expand=True)

        shortcuts = [
            ("/", "Focus the search box"),
            ("Space", "Play or pause the friendly Explanation Dialogue"),
            ("D", "Switch domain (Entropy & Huffman ↔ Fourier & FFT)"),
            ("F", "Fit the entire map into view"),
            ("L", "Cycle map layout (Dependency Map → Paper Zones → Proof Focus)"),
            ("T", "Cycle contrast theme (Dark → Light → Ultra AAA 21:1 → Colorblind)"),
            ("← / →", "Step through an active guided tour"),
            ("Esc", "Close dialogs or leave the search input"),
            ("?", "Open or close this shortcuts reference"),
        ]
        for key_txt, desc in shortcuts:
            row = tk.Frame(body, bg=t["bg_surface"])
            row.pack(fill="x", pady=4)
            tk.Label(
                row,
                text=key_txt,
                bg=t["bg_elevated"],
                fg=t["text_primary"],
                highlightthickness=1,
                highlightbackground=t["border_strong"],
                font=scaled_font(9, font_scale, "bold", "Consolas"),
                width=7,
                pady=2,
            ).pack(side="left", padx=(0, 12))
            tk.Label(row, text=desc, bg=t["bg_surface"], fg=t["text_primary"], font=scaled_font(9, font_scale), anchor="w").pack(side="left", fill="x", expand=True)

        tk.Label(
            body,
            text=(
                "Accessibility guarantee: Every node kind is redundantly encoded by color, distinct geometric "
                "silhouette (rounded card THM, hexagon LEM, pill COR, double-frame PRF), and text badge; "
                "every edge type uses a distinct dash pattern; mathematics is rendered in crisp STIX TeX."
            ),
            bg=t["bg_surface"],
            fg=t["text_secondary"],
            font=scaled_font(8, font_scale),
            anchor="w",
            justify="left",
            wraplength=500,
        ).pack(fill="x", pady=(14, 0))
