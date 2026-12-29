#!/usr/bin/env python3
"""Entropy & Huffman — Interactive Theorem, Lemma & Proof Map (Pure Python 3 + Tkinter).

Zero HTML, zero browser required.
- Publication-grade STIX TeX mathematical rendering
- Friendly everyday non-math interactive dialogues (voice in Explanation; quiet interactive Q&A on Proof Steps)

Run:
    python app.py
"""

from __future__ import annotations

import argparse
import ctypes
import json
import os
import tkinter as tk
from pathlib import Path
from tkinter import ttk

from audio_player import ENGINE_DISPLAY_NAMES, NativeAudioPlayer
from data.graph_builder import build_graph
from dialogs import ShortcutsDialog, VoiceStudioDialog
from inspector_panel import InspectorPanel
from map_canvas import TheoremMapCanvas
from proof_chat_dock import CozyProofChatDock
from themes import FONT_SCALES, KIND_META, THEME_ORDER, THEMES, scaled_font

BASE_DIR = Path(__file__).resolve().parent
PREFS_FILE = BASE_DIR / ".ui_prefs.json"

LAYOUT_ORDER = ("layered", "swimlane", "ego")


def _enable_hidpi_windows() -> None:
    if os.name != "nt":
        return
    try:
        ctypes.windll.shcore.SetProcessDpiAwareness(1)
    except Exception:
        try:
            ctypes.windll.user32.SetProcessDPIAware()
        except Exception:
            pass


class TheoremMapApp(tk.Tk):
    """Main Tkinter desktop application for the Entropy & Huffman Theorem Map."""

    def __init__(self) -> None:
        super().__init__()
        self.title("Entropy & Huffman — Interactive Theorem, Lemma & Proof Map")
        self.geometry("1480x920")
        self.minsize(1040, 680)

        self.graph = build_graph()
        self.node_map = {n["id"]: n for n in self.graph["nodes"]}
        self.audio = NativeAudioPlayer()

        prefs = self._load_prefs()
        self.theme_name = prefs.get("theme", "dark") if prefs.get("theme") in THEMES else "dark"
        self.font_scale = prefs.get("font_scale", 100) if prefs.get("font_scale") in FONT_SCALES else 100
        self.engine_choice = prefs.get("engine", "auto")

        self.selected_id = "M17-T1"
        self.active_tour: dict | None = None
        self.tour_index = 0
        self.tts_status: dict | None = None

        self._style = ttk.Style(self)
        try:
            self._style.theme_use("clam")
        except Exception:
            pass

        self._build_topbar()
        self._build_filterbar()
        self._build_workspace()
        self._bind_shortcuts()

        self.protocol("WM_DELETE_WINDOW", self._on_close)

        self.apply_theme(self.theme_name)
        self.select_node(self.selected_id, center=False)
        self.after(80, self.map_view.fit_to_view)
        self._refresh_tts_status()

    def _load_prefs(self) -> dict:
        if PREFS_FILE.exists():
            try:
                return json.loads(PREFS_FILE.read_text(encoding="utf-8"))
            except Exception:
                return {}
        return {}

    def _save_prefs(self) -> None:
        try:
            PREFS_FILE.write_text(
                json.dumps(
                    {
                        "theme": self.theme_name,
                        "font_scale": self.font_scale,
                        "engine": self.engine_choice,
                    },
                    indent=2,
                ),
                encoding="utf-8",
            )
        except Exception:
            pass

    def _build_topbar(self) -> None:
        self.topbar = tk.Frame(self, bd=0, padx=12, pady=6)
        self.topbar.pack(fill="x")

        self.top_right = tk.Frame(self.topbar, bd=0)
        self.top_right.pack(side="right", padx=(8, 0))

        self.lbl_contrast = tk.Label(self.top_right, text="Contrast:")
        self.lbl_contrast.pack(side="left", padx=(0, 3))

        self.theme_btns: dict[str, tk.Button] = {}
        for tkey in THEME_ORDER:
            btn = tk.Button(
                self.top_right,
                text=THEMES[tkey]["name"],
                relief="flat",
                bd=0,
                highlightthickness=1,
                cursor="hand2",
                padx=7,
                pady=3,
                command=lambda k=tkey: self.apply_theme(k),
            )
            btn.pack(side="left", padx=2)
            self.theme_btns[tkey] = btn

        tk.Frame(self.top_right, width=6).pack(side="left")

        self.btn_font_down = tk.Button(self.top_right, text="A−", relief="flat", bd=0, highlightthickness=1, cursor="hand2", padx=6, pady=3, command=lambda: self._step_font(-1))
        self.btn_font_down.pack(side="left", padx=1)
        self.btn_font_reset = tk.Button(self.top_right, text=f"{self.font_scale}%", relief="flat", bd=0, highlightthickness=1, cursor="hand2", padx=6, pady=3, command=lambda: self._set_font(100))
        self.btn_font_reset.pack(side="left", padx=1)
        self.btn_font_up = tk.Button(self.top_right, text="A+", relief="flat", bd=0, highlightthickness=1, cursor="hand2", padx=6, pady=3, command=lambda: self._step_font(1))
        self.btn_font_up.pack(side="left", padx=1)

        tk.Frame(self.top_right, width=6).pack(side="left")

        self.btn_voice_studio = tk.Button(
            self.top_right,
            text="🎙 Voice Studio",
            relief="flat",
            bd=0,
            cursor="hand2",
            padx=9,
            pady=4,
            command=self._open_voice_dialog,
        )
        self.btn_voice_studio.pack(side="left", padx=2)

        self.btn_help = tk.Button(
            self.top_right,
            text="?",
            relief="flat",
            bd=0,
            highlightthickness=1,
            cursor="hand2",
            padx=7,
            pady=3,
            command=self._open_help_dialog,
        )
        self.btn_help.pack(side="left", padx=(2, 0))

        self.brand_frame = tk.Frame(self.topbar, bd=0)
        self.brand_frame.pack(side="left", fill="x", expand=True)

        self.brand_mark = tk.Label(self.brand_frame, text="∑", width=2, pady=2)
        self.brand_mark.pack(side="left", padx=(0, 8))

        self.brand_text = tk.Frame(self.brand_frame, bd=0)
        self.brand_text.pack(side="left")
        self.brand_title = tk.Label(self.brand_text, text="Entropy & Huffman — Theorem, Lemma & Proof Map", anchor="w")
        self.brand_title.pack(anchor="w")
        c = self.graph["meta"]["counts"]
        counts_txt = (
            f"{c['papers']} IEEE Papers · {c['theorems']} THM · {c['lemmas']} LEM · "
            f"{c['corollaries']} COR · {c['proofs']} PRF · {c['edges']} Links · {c['proof_steps']} Guided Proof Steps"
        )
        self.brand_sub = tk.Label(self.brand_text, text=counts_txt, anchor="w")
        self.brand_sub.pack(anchor="w")

        self.top_divider = tk.Frame(self, height=2, bd=0)
        self.top_divider.pack(fill="x")

    def _build_filterbar(self) -> None:
        self.filterbar = tk.Frame(self, bd=0, padx=12, pady=5)
        self.filterbar.pack(fill="x")

        self.filter_row1 = tk.Frame(self.filterbar, bd=0)
        self.filter_row1.pack(fill="x")
        self.filter_row2 = tk.Frame(self.filterbar, bd=0)
        self.filter_row2.pack(fill="x", pady=(5, 0))

        self.search_frame = tk.Frame(self.filter_row1, bd=0, highlightthickness=1)
        self.search_frame.pack(side="left", padx=(0, 8))
        self.search_icon = tk.Label(self.search_frame, text="⌕", padx=6)
        self.search_icon.pack(side="left")
        self.search_var = tk.StringVar()
        self.search_var.trace_add("write", lambda *_a: self._on_search_change())
        self.search_entry = tk.Entry(self.search_frame, textvariable=self.search_var, relief="flat", bd=0, width=26)
        self.search_entry.pack(side="left", ipady=3, padx=(0, 4))
        self.btn_clear_search = tk.Button(self.search_frame, text="✕", relief="flat", bd=0, cursor="hand2", padx=6, command=self._clear_search)

        self.series_btns: dict[str, tk.Button] = {}
        for skey, slbl in [("ALL", "All Series"), ("Entropy", "Entropy (7)"), ("Huffman", "Huffman (10)"), ("Proof", "Proof Pillars (10)")]:
            b = tk.Button(
                self.filter_row1,
                text=slbl,
                relief="flat",
                bd=0,
                highlightthickness=1,
                cursor="hand2",
                padx=8,
                pady=3,
                command=lambda s=skey: self._set_series(s),
            )
            b.pack(side="left", padx=2)
            self.series_btns[skey] = b

        tk.Frame(self.filter_row1, width=10).pack(side="left")

        self.kind_btns: dict[str, tk.Button] = {}
        for kkey, klbl in [("theorem", "■ Theorem"), ("lemma", "◆ Lemma"), ("corollary", "● Corollary"), ("proof", "▣ Proof")]:
            b = tk.Button(
                self.filter_row1,
                text=klbl,
                relief="flat",
                bd=0,
                highlightthickness=1,
                cursor="hand2",
                padx=8,
                pady=3,
                command=lambda k=kkey: self._toggle_kind(k),
            )
            b.pack(side="left", padx=2)
            self.kind_btns[kkey] = b

        self.lbl_paper = tk.Label(self.filter_row2, text="Paper:")
        self.lbl_paper.pack(side="left", padx=(0, 4))
        self.paper_values = ["All 17 IEEE Papers"]
        self._paper_label_to_id = {"All 17 IEEE Papers": "ALL"}
        for ser in ("Entropy", "Huffman"):
            for p in self.graph["papers"].values():
                if p["series"] == ser:
                    short_t = p["title"] if len(p["title"]) <= 34 else p["title"][:33] + "…"
                    lbl = f"{p['id']} ({p['difficulty']}) — {short_t}"
                    self.paper_values.append(lbl)
                    self._paper_label_to_id[lbl] = p["id"]
        self.paper_var = tk.StringVar(value="All 17 IEEE Papers")
        self.paper_combo = ttk.Combobox(self.filter_row2, textvariable=self.paper_var, state="readonly", width=34, values=self.paper_values)
        self.paper_combo.pack(side="left", padx=(0, 12))
        self.paper_combo.bind("<<ComboboxSelected>>", self._on_paper_select)

        self.lbl_layout = tk.Label(self.filter_row2, text="Layout:")
        self.lbl_layout.pack(side="left", padx=(0, 4))
        self.layout_btns: dict[str, tk.Button] = {}
        for lkey, llbl in [("layered", "Dependency Map"), ("swimlane", "Paper Zones"), ("ego", "Proof Focus")]:
            b = tk.Button(
                self.filter_row2,
                text=llbl,
                relief="flat",
                bd=0,
                highlightthickness=1,
                cursor="hand2",
                padx=9,
                pady=3,
                command=lambda l=lkey: self._set_layout(l),
            )
            b.pack(side="left", padx=2)
            self.layout_btns[lkey] = b

        self.tour_values = ["★ Guided Tours (4)…"]
        self._tour_title_to_id: dict[str, str] = {}
        for tour in self.graph["tours"]:
            self.tour_values.append(tour["title"])
            self._tour_title_to_id[tour["title"]] = tour["id"]
        self.tour_var = tk.StringVar(value="★ Guided Tours (4)…")
        self.tour_combo = ttk.Combobox(self.filter_row2, textvariable=self.tour_var, state="readonly", width=34, values=self.tour_values)
        self.tour_combo.pack(side="right")
        self.tour_combo.bind("<<ComboboxSelected>>", self._on_tour_select)

        self.filter_divider = tk.Frame(self, height=2, bd=0)
        self.filter_divider.pack(fill="x")

    def _build_workspace(self) -> None:
        self.paned = tk.PanedWindow(self, orient="horizontal", sashwidth=6, sashrelief="flat", bd=0)
        self.paned.pack(fill="both", expand=True)

        self.map_view = TheoremMapCanvas(
            self.paned,
            graph=self.graph,
            on_select_node=self.select_node,
            on_tour_prev=lambda: self._step_tour(self.tour_index - 1),
            on_tour_next=self._on_tour_next_click,
            on_tour_close=self._close_tour,
        )
        self.inspector = InspectorPanel(
            self.paned,
            node_map=self.node_map,
            on_jump_node=lambda nid: self.select_node(nid, center=True),
            on_toggle_ego=self._toggle_ego_layout,
            on_play_chat=self._play_chat_from,
            on_toggle_chat=self._toggle_chat_playback,
            on_step_chat=self._step_chat_turn,
            on_stop=self._stop_playback,
            on_play_multi=self._play_studio_multi,
            on_engine_change=self._set_engine_choice,
            on_pause_change=self.audio.set_turn_pause,
            on_discuss_step=self._discuss_step_in_corner_chat,
        )

        # Cozy bottom-right corner Proof Chat companion with Warcraft 3–style talking portrait
        self.proof_chat = CozyProofChatDock(
            self.map_view,
            node_map=self.node_map,
            on_speak_turns=self._speak_corner_chat_turns,
            on_stop_audio=self._stop_playback,
            on_highlight_step=self._on_corner_chat_step,
        )
        self.proof_chat.place(relx=1.0, rely=1.0, anchor="se", x=-14, y=-14, width=456)
        self.proof_chat.lift()

        code_to_lbl = {v: k for k, v in self.inspector._engine_label_to_code.items()}
        if self.engine_choice in code_to_lbl:
            self.inspector.engine_var.set(code_to_lbl[self.engine_choice])

        self.paned.add(self.map_view, minsize=520, stretch="always")
        self.paned.add(self.inspector, minsize=460, width=540, stretch="never")

    def _bind_shortcuts(self) -> None:
        self.bind_all("<KeyPress>", self._on_global_key)

    def _on_global_key(self, ev: tk.Event) -> None:
        w = self.focus_get()
        in_entry = isinstance(w, (tk.Entry, ttk.Entry, ttk.Combobox, tk.Text))

        if ev.keysym == "Escape":
            if in_entry:
                self.map_view.canvas.focus_set()
            return
        if in_entry:
            return

        if ev.char == "/":
            self.search_entry.focus_set()
            self.search_entry.select_range(0, "end")
            return "break"
        elif ev.keysym == "space":
            self._toggle_chat_playback(self.inspector.get_active_chat_turns())
            return "break"
        elif ev.char in ("f", "F"):
            self.map_view.fit_to_view()
            return "break"
        elif ev.char in ("l", "L"):
            nxt = LAYOUT_ORDER[(LAYOUT_ORDER.index(self.map_view.layout_mode) + 1) % len(LAYOUT_ORDER)]
            self._set_layout(nxt)
            return "break"
        elif ev.char in ("t", "T"):
            nxt = THEME_ORDER[(THEME_ORDER.index(self.theme_name) + 1) % len(THEME_ORDER)]
            self.apply_theme(nxt)
            return "break"
        elif ev.char == "?":
            self._open_help_dialog()
            return "break"
        elif ev.keysym == "Right" and self.active_tour:
            self._step_tour(self.tour_index + 1)
            return "break"
        elif ev.keysym == "Left" and self.active_tour:
            self._step_tour(self.tour_index - 1)
            return "break"

    def apply_theme(self, theme_name: str) -> None:
        if theme_name not in THEMES:
            return
        self.theme_name = theme_name
        self._save_prefs()
        t = THEMES[theme_name]

        self.configure(bg=t["bg_app"])
        self.paned.configure(bg=t["border_subtle"])

        self._style.configure(
            "TCombobox",
            fieldbackground=t["bg_surface"],
            background=t["bg_elevated"],
            foreground=t["text_primary"],
            arrowcolor=t["text_primary"],
            bordercolor=t["border_strong"],
            lightcolor=t["border_strong"],
            darkcolor=t["border_strong"],
        )
        self._style.map(
            "TCombobox",
            fieldbackground=[("readonly", t["bg_surface"])],
            foreground=[("readonly", t["text_primary"])],
            selectbackground=[("readonly", t["accent_primary"])],
            selectforeground=[("readonly", t["accent_primary_fg"])],
        )
        self._style.configure(
            "Vertical.TScrollbar",
            background=t["bg_elevated"],
            troughcolor=t["bg_surface"],
            arrowcolor=t["text_primary"],
            bordercolor=t["border_subtle"],
        )

        self.topbar.config(bg=t["bg_surface"])
        self.brand_frame.config(bg=t["bg_surface"])
        self.brand_text.config(bg=t["bg_surface"])
        self.top_right.config(bg=t["bg_surface"])
        self.top_divider.config(bg=t["border_subtle"])
        self.brand_mark.config(bg=t["accent_primary"], fg=t["accent_primary_fg"], font=scaled_font(14, self.font_scale, "bold"))
        self.brand_title.config(bg=t["bg_surface"], fg=t["text_primary"], font=scaled_font(11, self.font_scale, "bold"))
        self.brand_sub.config(bg=t["bg_surface"], fg=t["text_muted"], font=scaled_font(8, self.font_scale))
        self.lbl_contrast.config(bg=t["bg_surface"], fg=t["text_secondary"], font=scaled_font(8, self.font_scale, "bold"))

        for child in self.top_right.winfo_children():
            if isinstance(child, tk.Frame):
                child.config(bg=t["bg_surface"])

        for k, btn in self.theme_btns.items():
            on = k == theme_name
            btn.config(
                bg=t["accent_primary"] if on else t["bg_elevated"],
                fg=t["accent_primary_fg"] if on else t["text_primary"],
                highlightbackground=t["accent_primary"] if on else t["border_subtle"],
                activebackground=t["accent_primary"],
                activeforeground=t["accent_primary_fg"],
                font=scaled_font(8, self.font_scale, "bold"),
            )

        for btn in (self.btn_font_down, self.btn_font_reset, self.btn_font_up, self.btn_help):
            btn.config(
                bg=t["bg_elevated"],
                fg=t["text_primary"],
                highlightbackground=t["border_subtle"],
                activebackground=t["accent_primary"],
                activeforeground=t["accent_primary_fg"],
                font=scaled_font(8, self.font_scale, "bold"),
            )
        self.btn_font_reset.config(text=f"{self.font_scale}%")
        self.btn_voice_studio.config(
            bg=t["accent_primary"],
            fg=t["accent_primary_fg"],
            activebackground=t["accent_primary"],
            activeforeground=t["accent_primary_fg"],
            font=scaled_font(9, self.font_scale, "bold"),
        )

        self.filterbar.config(bg=t["bg_elevated"])
        self.filter_row1.config(bg=t["bg_elevated"])
        self.filter_row2.config(bg=t["bg_elevated"])
        self.filter_divider.config(bg=t["border_subtle"])
        for row in (self.filter_row1, self.filter_row2):
            for child in row.winfo_children():
                if isinstance(child, tk.Frame) and child is not self.search_frame:
                    child.config(bg=t["bg_elevated"])
        self.lbl_paper.config(bg=t["bg_elevated"], fg=t["text_secondary"], font=scaled_font(8, self.font_scale, "bold"))
        self.lbl_layout.config(bg=t["bg_elevated"], fg=t["text_secondary"], font=scaled_font(8, self.font_scale, "bold"))
        self.search_frame.config(bg=t["bg_surface"], highlightbackground=t["border_strong"], highlightcolor=t["focus_ring"])
        self.search_icon.config(bg=t["bg_surface"], fg=t["text_muted"], font=scaled_font(10, self.font_scale))
        self.search_entry.config(bg=t["bg_surface"], fg=t["text_primary"], insertbackground=t["text_primary"], font=scaled_font(9, self.font_scale))
        self.btn_clear_search.config(bg=t["bg_surface"], fg=t["text_secondary"], font=scaled_font(8, self.font_scale, "bold"))

        self._sync_filter_button_styles()
        self.map_view.apply_theme(theme_name, self.font_scale)
        self.inspector.apply_theme(theme_name, self.font_scale)
        self.proof_chat.apply_theme(theme_name, self.font_scale)
        self.proof_chat.lift()

    def _sync_filter_button_styles(self) -> None:
        t = THEMES[self.theme_name]
        for k, b in self.series_btns.items():
            on = k == self.map_view.series_filter
            b.config(
                bg=t["accent_primary"] if on else t["bg_surface"],
                fg=t["accent_primary_fg"] if on else t["text_primary"],
                highlightbackground=t["accent_primary"] if on else t["border_subtle"],
                font=scaled_font(8, self.font_scale, "bold"),
            )
        for k, b in self.kind_btns.items():
            on = k in self.map_view.kind_filter
            pref = KIND_META[k]["prefix"]
            b.config(
                bg=t[f"{pref}_fill"] if on else t["bg_elevated"],
                fg=t["text_primary"] if on else t["text_muted"],
                highlightbackground=t[f"{pref}_stroke"] if on else t["border_subtle"],
                font=scaled_font(8, self.font_scale, "bold" if on else "normal"),
            )
        for k, b in self.layout_btns.items():
            on = k == self.map_view.layout_mode
            b.config(
                bg=t["accent_primary"] if on else t["bg_surface"],
                fg=t["accent_primary_fg"] if on else t["text_primary"],
                highlightbackground=t["accent_primary"] if on else t["border_subtle"],
                font=scaled_font(8, self.font_scale, "bold"),
            )

    def _step_font(self, delta: int) -> None:
        idx = FONT_SCALES.index(self.font_scale)
        nxt = max(0, min(len(FONT_SCALES) - 1, idx + delta))
        self._set_font(FONT_SCALES[nxt])

    def _set_font(self, scale: int) -> None:
        if scale not in FONT_SCALES:
            return
        self.font_scale = scale
        self._save_prefs()
        self.apply_theme(self.theme_name)

    def _on_search_change(self) -> None:
        q = self.search_var.get()
        self.map_view.search_query = q
        if q:
            if not self.btn_clear_search.winfo_ismapped():
                self.btn_clear_search.pack(side="left")
        else:
            self.btn_clear_search.pack_forget()
        self.map_view.render()

    def _clear_search(self) -> None:
        self.search_var.set("")
        self.search_entry.focus_set()

    def _set_series(self, series: str) -> None:
        self.map_view.series_filter = series
        self._sync_filter_button_styles()
        self.map_view.fit_to_view()

    def _toggle_kind(self, kind: str) -> None:
        if kind in self.map_view.kind_filter:
            if len(self.map_view.kind_filter) > 1:
                self.map_view.kind_filter.remove(kind)
        else:
            self.map_view.kind_filter.add(kind)
        self._sync_filter_button_styles()
        self.map_view.render()

    def _on_paper_select(self, _ev: tk.Event) -> None:
        pid = self._paper_label_to_id.get(self.paper_var.get(), "ALL")
        self.map_view.paper_filter = pid
        self.map_view.fit_to_view()

    def _set_layout(self, layout: str) -> None:
        self.map_view.layout_mode = layout
        self._sync_filter_button_styles()
        self.map_view.fit_to_view()

    def _toggle_ego_layout(self) -> None:
        nxt = "layered" if self.map_view.layout_mode == "ego" else "ego"
        self._set_layout(nxt)

    def _on_tour_select(self, _ev: tk.Event) -> None:
        tid = self._tour_title_to_id.get(self.tour_var.get())
        if not tid:
            self._close_tour()
            return
        tour = next((tr for tr in self.graph["tours"] if tr["id"] == tid), None)
        if not tour:
            return
        self.active_tour = tour
        self.tour_index = 0
        self._step_tour(0)

    def _step_tour(self, idx: int) -> None:
        if not self.active_tour:
            return
        total = len(self.active_tour["nodes"])
        self.tour_index = max(0, min(total - 1, idx))
        self.map_view.series_filter = "ALL"
        self.map_view.paper_filter = "ALL"
        self.paper_var.set("All 17 IEEE Papers")
        self._sync_filter_button_styles()
        self.map_view.set_tour_banner(self.active_tour, self.tour_index)
        self.select_node(self.active_tour["nodes"][self.tour_index], center=True)

    def _on_tour_next_click(self) -> None:
        if self.active_tour and self.tour_index >= len(self.active_tour["nodes"]) - 1:
            self._close_tour()
        else:
            self._step_tour(self.tour_index + 1)

    def _close_tour(self) -> None:
        self.active_tour = None
        self.tour_var.set("★ Guided Tours (4)…")
        self.map_view.set_tour_banner(None)

    def select_node(self, node_id: str, center: bool = False) -> None:
        node = self.node_map.get(node_id)
        if not node:
            return
        self._stop_playback()
        self.selected_id = node_id
        self.map_view.selected_id = node_id
        self.inspector.set_node(node)
        self.proof_chat.set_node(node)
        self.proof_chat.lift()
        if center or self.map_view.layout_mode == "ego":
            if self.map_view.layout_mode == "ego":
                self.map_view.fit_to_view()
            else:
                self.map_view.center_on_node(node_id)
        else:
            self.map_view.render()

    def _discuss_step_in_corner_chat(self, step_idx: int) -> None:
        self.proof_chat.discuss_proof_step(step_idx)

    def _on_corner_chat_step(self, step_idx: int) -> None:
        # Keep inspector's proof step chat in sync if Proof Steps tab is open
        if self.inspector.active_tab == "proof":
            self.inspector._open_step_chats.add(step_idx)

    # =========================================================================
    # Spoken Audio Playback + Live Warcraft 3 Portrait Lip-Sync
    # =========================================================================
    def _set_engine_choice(self, engine_code: str) -> None:
        self.engine_choice = engine_code
        self._save_prefs()

    def _stop_playback(self) -> None:
        self.audio.stop()
        self.inspector.set_audio_state(False, -1, status_text="Ready")
        self.proof_chat.on_speaking_finished("Ready to chat!")

    def _toggle_chat_playback(self, turns: list[dict]) -> None:
        if self.audio.is_playing:
            self._stop_playback()
        else:
            self._play_chat_from(turns, 0)

    def _step_chat_turn(self, turns: list[dict], delta: int) -> None:
        if not turns:
            return
        base = self.audio.current_turn_idx if self.audio.current_turn_idx >= 0 else 0
        target = max(0, min(len(turns) - 1, base + delta))
        self._play_chat_from(turns, target)

    def _play_chat_from(self, turns: list[dict], start_idx: int) -> None:
        if not turns:
            return
        if self.inspector.active_tab != "explain":
            self.inspector.switch_tab("explain")

        def on_turn_start(idx: int, turn: dict, total: int) -> None:
            def _u() -> None:
                self.inspector.set_audio_state(True, idx)
                self.proof_chat.on_speaker_started(turn["speaker"], f"{turn['speaker']} · Line {idx + 1}/{total}")
            self.after(0, _u)

        def on_engine_badge(badge: str) -> None:
            self.after(0, lambda: self.inspector.set_audio_state(self.audio.is_playing, self.audio.current_turn_idx, engine_badge=badge))

        def on_status(msg: str) -> None:
            self.after(0, lambda: self.inspector.set_audio_state(self.audio.is_playing, self.audio.current_turn_idx, status_text=msg))

        def on_lip_sync(amp: float, variant: int) -> None:
            self.after(0, lambda a=amp, v=variant: self.proof_chat.on_lip_sync_frame(a, v))

        def on_finished(completed: bool) -> None:
            msg = "Playback complete" if completed else "Ready"
            def _done() -> None:
                self.inspector.set_audio_state(False, -1, status_text=msg)
                self.proof_chat.on_speaking_finished("Ready to chat!")
            self.after(0, _done)

        self.audio.play_turns(
            node_id=self.selected_id,
            turns=turns,
            start_idx=start_idx,
            engine_choice=self.engine_choice,
            on_turn_start=on_turn_start,
            on_engine_badge=on_engine_badge,
            on_status=on_status,
            on_finished=on_finished,
            on_lip_sync=on_lip_sync,
        )

    def _speak_corner_chat_turns(self, node_id: str, turns: list[dict], start_idx: int) -> None:
        """Speak back-and-forth Cozy Proof Chat turns with live Warcraft 3 mouth animation."""
        if not turns:
            return

        def on_turn_start(idx: int, turn: dict, total: int) -> None:
            self.after(0, lambda: self.proof_chat.on_speaker_started(turn["speaker"], f"{turn['speaker']} is speaking ({idx + 1}/{total})…"))

        def on_engine_badge(badge: str) -> None:
            self.after(0, lambda: self.inspector.set_audio_state(self.audio.is_playing, -1, engine_badge=badge))

        def on_status(msg: str) -> None:
            self.after(0, lambda: self.inspector.set_audio_state(self.audio.is_playing, -1, status_text=msg))

        def on_lip_sync(amp: float, variant: int) -> None:
            self.after(0, lambda a=amp, v=variant: self.proof_chat.on_lip_sync_frame(a, v))

        def on_finished(completed: bool) -> None:
            def _done() -> None:
                self.inspector.set_audio_state(False, -1, status_text="Ready")
                self.proof_chat.on_speaking_finished("Your turn — ask another question!" if completed else "Ready to chat!")
            self.after(0, _done)

        self.audio.play_turns(
            node_id=node_id,
            turns=turns,
            start_idx=start_idx,
            engine_choice=self.engine_choice,
            on_turn_start=on_turn_start,
            on_engine_badge=on_engine_badge,
            on_status=on_status,
            on_finished=on_finished,
            on_lip_sync=on_lip_sync,
        )

    def _play_studio_multi(self, turns: list[dict]) -> None:
        if not turns:
            return
        if self.inspector.active_tab != "explain":
            self.inspector.switch_tab("explain")

        def on_engine_badge(badge: str) -> None:
            self.after(0, lambda: self.inspector.set_audio_state(True, -1, engine_badge=badge))

        def on_status(msg: str) -> None:
            self.after(0, lambda: self.inspector.set_audio_state(True, -1, status_text=msg))

        def on_lip_sync(amp: float, variant: int) -> None:
            self.after(0, lambda a=amp, v=variant: self.proof_chat.on_lip_sync_frame(a, v))

        def on_finished(completed: bool) -> None:
            msg = "Playback complete" if completed else "Ready"
            def _done() -> None:
                self.inspector.set_audio_state(False, -1, status_text=msg)
                self.proof_chat.on_speaking_finished("Ready to chat!")
            self.after(0, _done)

        self.proof_chat.on_speaker_started(turns[0]["speaker"], "Playing multi-speaker studio dialogue…")
        self.audio.play_multi_speaker_studio(
            node_id=self.selected_id,
            turns=turns,
            on_engine_badge=on_engine_badge,
            on_status=on_status,
            on_finished=on_finished,
            on_lip_sync=on_lip_sync,
        )

    def _refresh_tts_status(self, extra_cb=None) -> None:
        def _done(st: dict) -> None:
            self.tts_status = st
            auto = st.get("active_auto_engine", "standard_tts")
            badge = ENGINE_DISPLAY_NAMES.get(auto, "Voice Studio")
            studio_ok = bool(st.get("engines", {}).get("studio_tts", {}).get("configured"))

            def _apply() -> None:
                self.btn_voice_studio.config(text=f"🎙 {badge}")
                self.inspector.set_audio_state(self.audio.is_playing, self.audio.current_turn_idx, engine_badge=badge)
                self.inspector.set_studio_configured(studio_ok)
                if extra_cb:
                    extra_cb(st)

            self.after(0, _apply)

        self.audio.get_status_async(_done)

    def _open_voice_dialog(self) -> None:
        VoiceStudioDialog(
            parent=self,
            theme_name=self.theme_name,
            font_scale=self.font_scale,
            voice_cast=self.graph["voice_cast"],
            tts_status=self.tts_status,
            on_refresh_status=self._refresh_tts_status,
        )

    def _open_help_dialog(self) -> None:
        ShortcutsDialog(self, self.theme_name, self.font_scale)

    def _on_close(self) -> None:
        self.audio.shutdown()
        self.destroy()


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Entropy & Huffman — Interactive Theorem, Lemma & Proof Map (Tkinter)."
    )
    parser.add_argument("--smoke-test", action="store_true", help="Launch briefly, exercise themes/layouts/tabs/Q&A, and exit cleanly.")
    args = parser.parse_args()

    _enable_hidpi_windows()
    app = TheoremMapApp()

    if args.smoke_test:
        def _run_smoke() -> None:
            for th in THEME_ORDER:
                app.apply_theme(th)
                app.update_idletasks()
            app.apply_theme("dark")
            for lay in LAYOUT_ORDER:
                app._set_layout(lay)
                app.update_idletasks()
            app._set_layout("layered")
            # Exercise interactive Q&A on Explanation tab
            app.inspector._ask_followup(0)
            app.update_idletasks()
            # Exercise Proof tab interactive step toggles + walkthrough mode
            app.inspector.switch_tab("proof")
            app.inspector._toggle_step_why(0)
            app.inspector._toggle_step_understood(0)
            app.inspector._toggle_walkthrough_mode()
            app.update_idletasks()
            app.inspector._toggle_walkthrough_mode()
            app.inspector.switch_tab("links")
            app.update_idletasks()
            app.inspector.switch_tab("explain")
            # Exercise Cozy Corner Proof Chat + Warcraft 3 portrait lip-sync frames across all 4 characters
            app.proof_chat.voice_enabled = False
            app.proof_chat.send_user_message("Walk me through the whole proof!")
            app.proof_chat.send_user_message("Explain step 1")
            for spk in ("Claire Bennett", "Samir Patel", "Hannah Brooks", "Owen Morales"):
                app.proof_chat.portrait.set_speaker(spk, speaking=True)
                for amp in (0.0, 0.18, 0.45, 0.85):
                    app.proof_chat.portrait.update_lip_sync(amp, 1)
            app.proof_chat.toggle_minimize()
            app.proof_chat.toggle_minimize()
            app.update_idletasks()
            print("TKINTER_SMOKE_TEST_OK")
            app._on_close()

        app.after(250, _run_smoke)

    app.mainloop()


if __name__ == "__main__":
    main()
