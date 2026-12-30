"""Native Tkinter Right Inspector Panel:
- Publication-grade STIX TeX mathematics rendered inline & display
- Interactive Everyday Dialogue with optional voice playback in Explanation
- Quiet, deeply clear, interactive Step-by-Step Proof Guide & Everyday Non-Math Chats (NO proof voice!)
"""

from __future__ import annotations

import os
import tkinter as tk
import webbrowser
from pathlib import Path
from tkinter import ttk
from typing import Callable

from data.papers_meta import LOCAL_REPO_ROOT
from math_render import MathImageBank, insert_rich_math_text
from themes import EDGE_META, KIND_META, SPEAKER_COLOR_KEY, THEMES, scaled_font


class InspectorPanel(tk.Frame):
    """Scrollable native Tkinter inspector with STIX TeX math and dual interactive everyday dialogues."""

    def __init__(
        self,
        parent: tk.Widget,
        node_map: dict[str, dict],
        on_jump_node: Callable[[str], None],
        on_toggle_ego: Callable[[], None],
        on_play_chat: Callable[[list[dict], int], None],
        on_toggle_chat: Callable[[list[dict]], None],
        on_step_chat: Callable[[list[dict], int], None],
        on_stop: Callable[[], None],
        on_play_multi: Callable[[list[dict]], None],
        on_engine_change: Callable[[str], None],
        on_pause_change: Callable[[float], None],
        on_discuss_step: Callable[[int], None] | None = None,
    ) -> None:
        super().__init__(parent, bd=0)
        self.node_map = node_map
        self.on_jump_node = on_jump_node
        self.on_toggle_ego = on_toggle_ego
        self.on_play_chat = on_play_chat
        self.on_toggle_chat = on_toggle_chat
        self.on_step_chat = on_step_chat
        self.on_stop = on_stop
        self.on_play_multi = on_play_multi
        self.on_engine_change = on_engine_change
        self.on_pause_change = on_pause_change
        self.on_discuss_step = on_discuss_step

        self.theme_name = "dark"
        self.font_scale = 100
        self.active_tab = "explain"
        self.current_node: dict | None = None
        self.studio_configured = False
        self.is_playing = False
        self.speaking_idx = -1
        self.engine_badge_text = "Voice Studio"
        self.progress_text = "Ready"

        # Interactive state per selected node
        self._asked_qa_indices: list[int] = []  # clicked follow-up Q&A indices on Explanation tab
        self._open_step_chats: set[int] = {0}   # which proof steps have Everyday Chat expanded
        self._open_step_whys: set[int] = set()  # which proof steps have "Why needed?" expanded
        self._understood_steps: dict[str, set[int]] = {}  # persisted across node switches in session
        self._walkthrough_mode: bool = False
        self._walkthrough_step: int = 0

        # STIX Math image bank + pixel-exact height text boxes
        self._math_bank = MathImageBank()
        self._kept_photos: list = []
        self._math_holders: list[tuple[tk.Frame, tk.Text]] = []
        self._explain_cards: list[tk.Frame] = []
        self._wrap_labels: list[tuple[tk.Label, int]] = []
        self._content_width = 480

        self.engine_var = tk.StringVar(value="Auto (Best Available)")
        self.pause_var = tk.StringVar(value="Natural (0.28s)")

        self._engine_label_to_code = {
            "Auto (Best Available)": "auto",
            "Studio Expressive Voices": "studio_tts",
            "Cloud Neural Voices": "cloud_tts",
            "Standard US Voices": "standard_tts",
            "Offline US Voice": "offline_us",
        }
        self._pause_label_to_sec = {
            "Tight (0.15s)": 0.15,
            "Natural (0.28s)": 0.28,
            "Study (0.65s)": 0.65,
        }

        self._build_chrome()

    def _build_chrome(self) -> None:
        # Top Header Row (Action buttons packed right FIRST so they never clip)
        self.hdr_row = tk.Frame(self, bd=0)
        self.hdr_row.pack(fill="x", padx=14, pady=(10, 4))
        self.hdr_actions = tk.Frame(self.hdr_row, bd=0)
        self.hdr_actions.pack(side="right", padx=(6, 0))
        self.badges_wrap = tk.Frame(self.hdr_row, bd=0)
        self.badges_wrap.pack(side="left", fill="x", expand=True)

        self.btn_ego = tk.Button(self.hdr_actions, text="Proof Tree", relief="flat", bd=0, cursor="hand2", padx=8, pady=3, command=self.on_toggle_ego)
        self.btn_ego.pack(side="left", padx=2)
        self.btn_pdf = tk.Button(self.hdr_actions, text="📄 PDF", relief="flat", bd=0, cursor="hand2", padx=8, pady=3, command=self._open_current_pdf)
        self.btn_pdf.pack(side="left", padx=(2, 0))

        # Title & Subtitle
        self.title_lbl = tk.Label(self, text="Select a node on the map", anchor="w", justify="left", wraplength=460)
        self.title_lbl.pack(fill="x", padx=14, pady=(2, 2))
        self.subtitle_lbl = tk.Label(self, text="", anchor="w", justify="left", wraplength=460)
        self.subtitle_lbl.pack(fill="x", padx=14, pady=(0, 8))

        # Quick Action Strip: Spoken Everyday Dialogue (Explanation ONLY) + Interactive Proof Guide button
        self.quick_bar = tk.Frame(self, bd=0, highlightthickness=2, padx=10, pady=8)
        self.quick_bar.pack(fill="x", padx=14, pady=(0, 10))
        self.quick_btn_row = tk.Frame(self.quick_bar, bd=0)
        self.quick_btn_row.pack(fill="x")

        self.btn_quick_exp = tk.Button(
            self.quick_btn_row,
            text="▶ Everyday Dialogue",
            relief="flat",
            bd=0,
            cursor="hand2",
            padx=10,
            pady=6,
            command=lambda: self.on_toggle_chat(self.get_active_chat_turns()),
        )
        self.btn_quick_exp.pack(side="left", fill="x", expand=True, padx=(0, 4))

        self.btn_quick_proof = tk.Button(
            self.quick_btn_row,
            text="📖 Interactive Proof Guide",
            relief="flat",
            bd=0,
            highlightthickness=2,
            cursor="hand2",
            padx=10,
            pady=5,
            command=lambda: self.switch_tab("proof"),
        )
        self.btn_quick_proof.pack(side="left", fill="x", expand=True, padx=(4, 0))

        self.btn_quick_stop = tk.Button(
            self.quick_btn_row,
            text="■",
            relief="flat",
            bd=0,
            cursor="hand2",
            padx=8,
            pady=6,
            command=self.on_stop,
        )

        self.quick_meta = tk.Frame(self.quick_bar, bd=0)
        self.quick_meta.pack(fill="x", pady=(6, 0))
        self.engine_badge_lbl = tk.Label(self.quick_meta, text=self.engine_badge_text, padx=7, pady=1)
        self.engine_badge_lbl.pack(side="left")
        self.progress_lbl = tk.Label(self.quick_meta, text=self.progress_text, anchor="e")
        self.progress_lbl.pack(side="right", fill="x", expand=True, padx=(8, 0))

        # 3-Tab Header Strip
        self.tab_bar = tk.Frame(self, bd=0)
        self.tab_bar.pack(fill="x")
        self.tab_bar.columnconfigure(0, weight=1)
        self.tab_bar.columnconfigure(1, weight=1)
        self.tab_bar.columnconfigure(2, weight=1)

        self.tab_buttons: dict[str, tk.Button] = {}
        self.tab_underlines: dict[str, tk.Frame] = {}
        for idx, (key, title) in enumerate([("explain", "Explanation"), ("proof", "Proof Steps"), ("links", "Connections")]):
            col_fr = tk.Frame(self.tab_bar, bd=0)
            col_fr.grid(row=0, column=idx, sticky="ew")
            btn = tk.Button(col_fr, text=title, relief="flat", bd=0, cursor="hand2", pady=8, command=lambda k=key: self.switch_tab(k))
            btn.pack(fill="x")
            ul = tk.Frame(col_fr, height=3, bd=0)
            ul.pack(fill="x")
            self.tab_buttons[key] = btn
            self.tab_underlines[key] = ul

        # Scrollable Content Area
        self.scroll_container = tk.Frame(self, bd=0)
        self.scroll_container.pack(fill="both", expand=True)

        self.scroll_canvas = tk.Canvas(self.scroll_container, highlightthickness=0, bd=0)
        self.scrollbar = ttk.Scrollbar(self.scroll_container, orient="vertical", command=self.scroll_canvas.yview)
        self.scroll_canvas.configure(yscrollcommand=self.scrollbar.set)

        self.scrollbar.pack(side="right", fill="y")
        self.scroll_canvas.pack(side="left", fill="both", expand=True)

        self.inner = tk.Frame(self.scroll_canvas, bd=0)
        self._inner_win = self.scroll_canvas.create_window((0, 0), window=self.inner, anchor="nw")

        self.inner.bind("<Configure>", self._on_inner_configure)
        self.scroll_canvas.bind("<Configure>", self._on_canvas_configure)
        self._bind_wheel_recursive(self.scroll_container)

    def _bind_wheel_recursive(self, widget: tk.Widget) -> None:
        widget.bind("<MouseWheel>", self._on_mousewheel, add="+")
        widget.bind("<Button-4>", lambda _e: self.scroll_canvas.yview_scroll(-3, "units"), add="+")
        widget.bind("<Button-5>", lambda _e: self.scroll_canvas.yview_scroll(3, "units"), add="+")

    def _on_mousewheel(self, ev: tk.Event) -> None:
        self.scroll_canvas.yview_scroll(int(-1 * (ev.delta / 120)), "units")

    def _on_inner_configure(self, _ev: tk.Event) -> None:
        self.scroll_canvas.configure(scrollregion=self.scroll_canvas.bbox("all"))

    def _on_canvas_configure(self, ev: tk.Event) -> None:
        w = max(340, ev.width)
        self.scroll_canvas.itemconfigure(self._inner_win, width=w)
        if abs(w - self._content_width) > 12:
            self._content_width = w
            self.title_lbl.config(wraplength=max(260, w - 12))
            self.subtitle_lbl.config(wraplength=max(260, w - 12))
            for lbl, pad in self._wrap_labels:
                if lbl.winfo_exists():
                    lbl.config(wraplength=max(180, w - pad))
            self._reflow_math_holders()

    def _reflow_math_holders(self) -> None:
        for holder, txt in self._math_holders:
            if not holder.winfo_exists() or not txt.winfo_exists():
                continue
            try:
                txt.update_idletasks()
                ypix = txt.count("1.0", "end", "ypixels")
                if ypix and ypix[0]:
                    holder.config(height=max(24, int(ypix[0]) + 8))
            except Exception:
                pass
        self.scroll_canvas.configure(scrollregion=self.scroll_canvas.bbox("all"))

    def get_active_chat_turns(self) -> list[dict]:
        """Return base explanation dialogue plus any interactive Q&A follow-ups the user clicked."""
        if not self.current_node:
            return []
        turns = list(self.current_node.get("explanation_dialogue", []))
        qa_list = self.current_node.get("interactive_qa", [])
        for qidx in self._asked_qa_indices:
            if 0 <= qidx < len(qa_list):
                turns.extend(qa_list[qidx]["turns"])
        return turns

    def _open_current_pdf(self) -> None:
        if not self.current_node:
            return
        pdf_rel = self.current_node.get("pdf_rel")
        if pdf_rel:
            local_p = Path(LOCAL_REPO_ROOT) / pdf_rel
            if local_p.exists() and os.name == "nt":
                os.startfile(str(local_p))
                return
        url = self.current_node.get("github_pdf_url")
        if url:
            webbrowser.open(url)

    def apply_theme(self, theme_name: str, font_scale: int) -> None:
        self.theme_name = theme_name
        self.font_scale = font_scale
        t = THEMES[theme_name]

        self.config(bg=t["bg_surface"])
        self.hdr_row.config(bg=t["bg_surface"])
        self.badges_wrap.config(bg=t["bg_surface"])
        self.hdr_actions.config(bg=t["bg_surface"])
        self.btn_ego.config(bg=t["bg_elevated"], fg=t["text_primary"], activebackground=t["accent_primary"], activeforeground=t["accent_primary_fg"], font=scaled_font(9, font_scale, "bold"))
        self.btn_pdf.config(bg=t["bg_elevated"], fg=t["text_primary"], activebackground=t["accent_primary"], activeforeground=t["accent_primary_fg"], font=scaled_font(9, font_scale, "bold"))

        self.title_lbl.config(bg=t["bg_surface"], fg=t["text_primary"], font=scaled_font(12, font_scale, "bold"))
        self.subtitle_lbl.config(bg=t["bg_surface"], fg=t["text_muted"], font=scaled_font(9, font_scale))

        self.quick_bar.config(bg=t["bg_elevated"], highlightbackground=t["border_strong"], highlightcolor=t["border_strong"])
        self.quick_btn_row.config(bg=t["bg_elevated"])
        self.quick_meta.config(bg=t["bg_elevated"])
        self.engine_badge_lbl.config(bg=t["bg_surface"], fg=t["text_primary"], font=scaled_font(8, font_scale, "bold"))
        self.progress_lbl.config(bg=t["bg_elevated"], fg=t["text_secondary"], font=scaled_font(8, font_scale))
        self.btn_quick_stop.config(bg=t["bg_surface"], fg=t["text_primary"], font=scaled_font(9, font_scale, "bold"))

        self.tab_bar.config(bg=t["bg_elevated"])
        self.scroll_container.config(bg=t["bg_surface"])
        self.scroll_canvas.config(bg=t["bg_surface"])
        self.inner.config(bg=t["bg_surface"])

        self._style_tabs()
        self._style_quick_buttons()
        if self.current_node:
            self.set_node(self.current_node, preserve_scroll=True, keep_interactive_state=True)

    def _style_tabs(self) -> None:
        t = THEMES[self.theme_name]
        for key, btn in self.tab_buttons.items():
            active = key == self.active_tab
            btn.master.config(bg=t["bg_surface"] if active else t["bg_elevated"])
            btn.config(
                bg=t["bg_surface"] if active else t["bg_elevated"],
                fg=t["text_primary"] if active else t["text_secondary"],
                activebackground=t["bg_surface"],
                activeforeground=t["text_primary"],
                font=scaled_font(9, self.font_scale, "bold"),
            )
            self.tab_underlines[key].config(bg=t["accent_primary"] if active else t["border_subtle"])

    def _style_quick_buttons(self) -> None:
        t = THEMES[self.theme_name]
        self.btn_quick_exp.config(
            text="⏸ Pause Dialogue" if self.is_playing else "▶ Everyday Dialogue",
            bg=t["accent_primary"],
            fg=t["accent_primary_fg"],
            activebackground=t["accent_primary"],
            activeforeground=t["accent_primary_fg"],
            font=scaled_font(9, self.font_scale, "bold"),
        )
        proof_active = self.active_tab == "proof"
        self.btn_quick_proof.config(
            bg=t["prf_badge_bg"] if proof_active else t["prf_fill"],
            fg=t["prf_badge_fg"] if proof_active else t["text_primary"],
            highlightbackground=t["prf_stroke"],
            highlightcolor=t["prf_stroke"],
            activebackground=t["prf_badge_bg"],
            activeforeground=t["prf_badge_fg"],
            font=scaled_font(9, self.font_scale, "bold"),
        )

        if self.is_playing:
            if not self.btn_quick_stop.winfo_ismapped():
                self.btn_quick_stop.pack(side="left", padx=(6, 0))
        else:
            self.btn_quick_stop.pack_forget()

        if hasattr(self, "btn_exp_play") and self.btn_exp_play.winfo_exists():
            self.btn_exp_play.config(text="⏸ Pause Dialogue" if self.is_playing else "▶ Play Dialogue")

    def set_audio_state(
        self,
        is_playing: bool,
        turn_idx: int,
        status_text: str | None = None,
        engine_badge: str | None = None,
    ) -> None:
        self.is_playing = is_playing
        self.speaking_idx = turn_idx
        if status_text is not None:
            self.progress_text = status_text
            self.progress_lbl.config(text=status_text)
        if engine_badge is not None:
            self.engine_badge_text = engine_badge
            self.engine_badge_lbl.config(text=engine_badge)
        self._style_quick_buttons()
        self._apply_speaking_highlight()

    def set_studio_configured(self, configured: bool) -> None:
        changed = self.studio_configured != configured
        self.studio_configured = configured
        if changed and self.current_node:
            self.set_node(self.current_node, preserve_scroll=True, keep_interactive_state=True)

    def switch_tab(self, tab_key: str) -> None:
        if tab_key not in ("explain", "proof", "links"):
            return
        self.active_tab = tab_key
        self._style_tabs()
        self._style_quick_buttons()
        if self.current_node:
            self._render_active_tab()

    def set_node_map(self, node_map: dict[str, dict]) -> None:
        self.node_map = node_map

    def set_node(self, node: dict, preserve_scroll: bool = False, keep_interactive_state: bool = False) -> None:
        prev_id = self.current_node["id"] if self.current_node else None
        self.current_node = node
        if not keep_interactive_state or prev_id != node["id"]:
            self._asked_qa_indices = []
            self._open_step_chats = {0}
            self._open_step_whys = set()
            self._walkthrough_mode = False
            self._walkthrough_step = 0

        t = THEMES[self.theme_name]
        km = KIND_META[node["kind"]]
        pref = km["prefix"]

        for w in self.badges_wrap.winfo_children():
            w.destroy()
        tk.Label(
            self.badges_wrap,
            text=f"{km['badge']} · {km['label']}",
            bg=t[f"{pref}_badge_bg"],
            fg=t[f"{pref}_badge_fg"],
            font=scaled_font(8, self.font_scale, "bold"),
            padx=7,
            pady=2,
        ).pack(side="left", padx=(0, 5))

        tk.Label(
            self.badges_wrap,
            text=node["code"],
            bg=t["bg_elevated"],
            fg=t["text_primary"],
            highlightthickness=1,
            highlightbackground=t["border_strong"],
            font=scaled_font(8, self.font_scale, "bold"),
            padx=6,
            pady=1,
        ).pack(side="left", padx=(0, 4))

        if node.get("pdf_rel"):
            if not self.btn_pdf.winfo_ismapped():
                self.btn_pdf.pack(side="left", padx=(2, 0))
        else:
            self.btn_pdf.pack_forget()

        self.title_lbl.config(text=node["title"])
        sub = (
            f"{node['paper']} · {node['series']} · {node['difficulty']} — {node['paper_title']}"
            if node["paper"] != "PROOF"
            else f"Cross-Paper Mathematical Proof Pillar · {node['difficulty']}"
        )
        self.subtitle_lbl.config(text=sub)

        self._render_active_tab(preserve_scroll=preserve_scroll)

    def _clear_inner(self) -> None:
        for w in self.inner.winfo_children():
            w.destroy()
        self._explain_cards.clear()
        self._wrap_labels.clear()
        self._math_holders.clear()
        self._kept_photos.clear()
        self._math_bank.clear_if_large()

    def _make_card(self, parent: tk.Widget, heading: str, accent_color: str | None = None, right_badge: str | None = None) -> tk.Frame:
        t = THEMES[self.theme_name]
        outer = tk.Frame(parent, bg=t["bg_card"], highlightthickness=1, highlightbackground=t["border_subtle"])
        outer.pack(fill="x", padx=14, pady=(0, 11))
        self._bind_wheel_recursive(outer)

        if accent_color:
            tk.Frame(outer, width=4, bg=accent_color).pack(side="left", fill="y")

        body = tk.Frame(outer, bg=t["bg_card"], padx=12, pady=10)
        body.pack(side="left", fill="both", expand=True)
        self._bind_wheel_recursive(body)

        hdr = tk.Frame(body, bg=t["bg_card"])
        hdr.pack(fill="x", pady=(0, 7))
        tk.Label(
            hdr,
            text=heading.upper(),
            bg=t["bg_card"],
            fg=t["text_muted"],
            font=scaled_font(8, self.font_scale, "bold"),
            anchor="w",
        ).pack(side="left")
        if right_badge:
            tk.Label(
                hdr,
                text=right_badge,
                bg=t["bg_elevated"],
                fg=t["text_secondary"],
                highlightthickness=1,
                highlightbackground=t["border_strong"],
                font=scaled_font(8, self.font_scale, "bold"),
                padx=7,
                pady=1,
            ).pack(side="right")
        return body

    def _add_math_text(
        self,
        parent: tk.Widget,
        source: str,
        bg_key: str = "bg_card",
        fg_key: str = "text_primary",
        base_size: int = 10,
        pad_width: int = 72,
    ) -> tk.Frame:
        """Render rich prose + STIX TeX math inside a pixel-exact auto-sized holder."""
        t = THEMES[self.theme_name]
        bg = t[bg_key]
        fg = t[fg_key]

        holder = tk.Frame(parent, bg=bg, height=40)
        holder.pack(fill="x", expand=True)
        holder.pack_propagate(False)
        self._bind_wheel_recursive(holder)

        txt = tk.Text(
            holder,
            wrap="word",
            bg=bg,
            fg=fg,
            bd=0,
            highlightthickness=0,
            padx=0,
            pady=1,
            spacing1=2,
            spacing2=4,
            spacing3=2,
            font=scaled_font(base_size, self.font_scale),
            cursor="arrow",
        )
        txt.tag_configure("normal", font=scaled_font(base_size, self.font_scale), foreground=fg)
        txt.tag_configure("bold", font=scaled_font(base_size, self.font_scale, "bold"), foreground=fg)
        txt.tag_configure("italic", font=scaled_font(base_size, self.font_scale, "italic"), foreground=fg)
        txt.tag_configure("code", font=scaled_font(max(8, base_size - 1), self.font_scale, "normal", "Consolas"), background=t["bg_elevated"], foreground=t["text_primary"])

        max_w = max(220, self._content_width - pad_width)
        photos = insert_rich_math_text(
            txt=txt,
            source=source,
            bank=self._math_bank,
            fg_hex=fg,
            bg_hex=bg,
            base_pt=base_size,
            font_scale=self.font_scale,
            max_width=max_w,
        )
        self._kept_photos.extend(photos)

        txt.config(state="disabled")
        txt.pack(fill="both", expand=True)
        self._bind_wheel_recursive(txt)
        self._math_holders.append((holder, txt))
        return holder

    def _render_active_tab(self, preserve_scroll: bool = False) -> None:
        if not self.current_node:
            return
        y_frac = self.scroll_canvas.yview()[0] if preserve_scroll else 0.0
        self._clear_inner()

        if self.active_tab == "explain":
            self._render_explain_tab(self.current_node)
        elif self.active_tab == "proof":
            self._render_proof_tab(self.current_node)
        else:
            self._render_links_tab(self.current_node)

        self.inner.update_idletasks()
        self._reflow_math_holders()
        self.after(40, self._reflow_math_holders)
        self.scroll_canvas.yview_moveto(y_frac)
        self._apply_speaking_highlight()

    # =========================================================================
    # TAB 1: EXPLANATION + INTERACTIVE EVERYDAY DIALOGUE (WITH VOICE)
    # =========================================================================
    def _render_explain_tab(self, node: dict) -> None:
        t = THEMES[self.theme_name]
        tk.Frame(self.inner, height=10, bg=t["bg_surface"]).pack(fill="x")

        # 1. Formal Mathematical Statement (STIX TeX!)
        c1 = self._make_card(self.inner, "Formal Mathematical Statement", accent_color=t["thm_stroke"])
        self._add_math_text(c1, node["formal_statement_latex"], base_size=10)

        # 2. Deep Conceptual Explanation (STIX TeX!)
        c2 = self._make_card(self.inner, "Deep Conceptual Explanation")
        self._add_math_text(c2, node["deep_explanation"], base_size=10)

        # 3. Interactive Everyday Dialogue (Friendly normal people, non-math language + voice!)
        active_turns = self.get_active_chat_turns()
        c3 = self._make_card(
            self.inner,
            "Interactive Everyday Dialogue",
            accent_color=t["prf_stroke"],
            right_badge=f"{len(active_turns)} lines",
        )
        intro_lbl = tk.Label(
            c3,
            text="Friendly everyday people talking it through in plain, non-math language. Listen aloud or click a follow-up question below to join in.",
            bg=t["bg_card"],
            fg=t["text_secondary"],
            font=scaled_font(8, self.font_scale),
            anchor="w",
            justify="left",
            wraplength=max(240, self._content_width - 75),
        )
        intro_lbl.pack(fill="x", pady=(0, 8))
        self._wrap_labels.append((intro_lbl, 75))

        self._render_explanation_audio_bar(c3)

        base_len = len(node.get("explanation_dialogue", []))
        qa_list = node.get("interactive_qa", [])

        # Base everyday dialogue turns
        for idx in range(base_len):
            card = self._build_spoken_dialogue_card(c3, active_turns[idx], idx=idx)
            card.pack(fill="x", pady=(0, 8))
            self._explain_cards.append(card)

        # Appended interactive Q&A exchanges
        cursor = base_len
        for qidx in self._asked_qa_indices:
            if not (0 <= qidx < len(qa_list)):
                continue
            qa = qa_list[qidx]
            q_pill = tk.Label(
                c3,
                text=f"You asked: “{qa['question']}”",
                bg=t["thm_fill"],
                fg=t["text_primary"],
                highlightthickness=1,
                highlightbackground=t["thm_stroke"],
                font=scaled_font(8, self.font_scale, "bold"),
                anchor="w",
                justify="left",
                padx=9,
                pady=4,
                wraplength=max(230, self._content_width - 80),
            )
            q_pill.pack(fill="x", pady=(4, 6))
            self._wrap_labels.append((q_pill, 80))

            for _ in qa["turns"]:
                if cursor < len(active_turns):
                    card = self._build_spoken_dialogue_card(c3, active_turns[cursor], idx=cursor)
                    card.pack(fill="x", pady=(0, 8))
                    self._explain_cards.append(card)
                    cursor += 1

        # Interactive Question Buttons ("Ask Claire & Friends…")
        unasked = [qa for qa in qa_list if qa["index"] not in self._asked_qa_indices]
        qa_box = tk.Frame(c3, bg=t["bg_elevated"], highlightthickness=1, highlightbackground=t["border_strong"], padx=10, pady=8)
        qa_box.pack(fill="x", pady=(4, 0))
        self._bind_wheel_recursive(qa_box)

        qhdr = tk.Frame(qa_box, bg=t["bg_elevated"])
        qhdr.pack(fill="x", pady=(0, 6))
        tk.Label(
            qhdr,
            text="💬 Ask a friendly follow-up question:",
            bg=t["bg_elevated"],
            fg=t["text_primary"],
            font=scaled_font(8, self.font_scale, "bold"),
        ).pack(side="left")
        if self._asked_qa_indices:
            tk.Button(
                qhdr,
                text="↺ Reset Q&A",
                relief="flat",
                bd=0,
                cursor="hand2",
                bg=t["bg_surface"],
                fg=t["text_secondary"],
                font=scaled_font(8, self.font_scale, "bold"),
                padx=7,
                pady=2,
                command=self._reset_interactive_qa,
            ).pack(side="right")

        if unasked:
            for qa in unasked:
                btn = tk.Button(
                    qa_box,
                    text=f"→  {qa['question']}",
                    relief="flat",
                    bd=0,
                    cursor="hand2",
                    bg=t["bg_surface"],
                    fg=t["accent_primary"],
                    highlightthickness=1,
                    highlightbackground=t["border_subtle"],
                    activebackground=t["accent_primary"],
                    activeforeground=t["accent_primary_fg"],
                    font=scaled_font(9, self.font_scale, "bold"),
                    anchor="w",
                    justify="left",
                    padx=10,
                    pady=6,
                    wraplength=max(220, self._content_width - 105),
                    command=lambda qi=qa["index"]: self._ask_followup(qi),
                )
                btn.pack(fill="x", pady=3)
                self._bind_wheel_recursive(btn)
        else:
            tk.Label(
                qa_box,
                text="You've explored all follow-up questions for this topic! Click any line above to replay it, or reset Q&A.",
                bg=t["bg_elevated"],
                fg=t["text_muted"],
                font=scaled_font(8, self.font_scale),
                anchor="w",
                justify="left",
                wraplength=max(220, self._content_width - 95),
            ).pack(fill="x")

        # 4. Concrete Example (STIX TeX!)
        c4 = self._make_card(self.inner, "Concrete Example / Counterexample", accent_color=t["lem_stroke"])
        self._add_math_text(c4, node["key_example"], base_size=10)

        # 5. Benchmarks & Applications
        c5 = self._make_card(self.inner, "Engineering Applications & Verified IEEE Benchmarks")
        bench_wrap = tk.Frame(c5, bg=t["bg_card"])
        bench_wrap.pack(fill="x", pady=(0, 8))
        chips = []
        if node.get("py_peak_ms") is not None:
            chips.extend([
                f"🐍 Python 3 peak: {node['py_peak_ms']} ms",
                f"🦀 Rust peak: {node['rs_peak_ms']} ms",
                f"⚡ Speedup: {node['speedup']}",
            ])
        chips.append(f"📏 {node['scale_constraint']}")
        bench_wrap.columnconfigure(0, weight=1)
        bench_wrap.columnconfigure(1, weight=1)
        for idx_c, ch in enumerate(chips):
            r, col = divmod(idx_c, 2)
            tk.Label(
                bench_wrap,
                text=ch,
                bg=t["bg_elevated"],
                fg=t["text_primary"],
                highlightthickness=1,
                highlightbackground=t["border_strong"],
                font=scaled_font(8, self.font_scale, "bold"),
                anchor="w",
                padx=7,
                pady=3,
            ).grid(row=r, column=col, sticky="ew", padx=(0 if col == 0 else 4, 4 if col == 0 else 0), pady=2)

        for app_txt in node.get("applications", []):
            row = tk.Frame(c5, bg=t["bg_card"])
            row.pack(fill="x", pady=2)
            tk.Label(row, text="•", bg=t["bg_card"], fg=t["accent_primary"], font=scaled_font(10, self.font_scale, "bold")).pack(side="left", anchor="n", padx=(0, 6))
            abody = tk.Frame(row, bg=t["bg_card"])
            abody.pack(side="left", fill="both", expand=True)
            self._add_math_text(abody, app_txt, bg_key="bg_card", fg_key="text_secondary", base_size=9, pad_width=95)

        src_row = tk.Frame(c5, bg=t["bg_card"])
        src_row.pack(fill="x", pady=(8, 0))
        if node.get("pdf_rel"):
            tk.Button(
                src_row,
                text=f"📄 Open Local PDF ({node['paper']}_IEEE.pdf)",
                relief="flat",
                bd=0,
                cursor="hand2",
                bg=t["bg_elevated"],
                fg=t["accent_primary"],
                font=scaled_font(8, self.font_scale, "bold"),
                padx=8,
                pady=4,
                command=self._open_current_pdf,
            ).pack(side="left", padx=(0, 6))
        tk.Button(
            src_row,
            text="↗ View on GitHub",
            relief="flat",
            bd=0,
            cursor="hand2",
            bg=t["bg_elevated"],
            fg=t["accent_primary"],
            font=scaled_font(8, self.font_scale, "bold"),
            padx=8,
            pady=4,
            command=lambda u=node["github_pdf_url"]: webbrowser.open(u),
        ).pack(side="left")

    def _ask_followup(self, qidx: int) -> None:
        if qidx in self._asked_qa_indices:
            return
        start_play_idx = len(self.get_active_chat_turns())
        self._asked_qa_indices.append(qidx)
        self._render_active_tab(preserve_scroll=True)
        # Scroll gently to the newly revealed lines
        if start_play_idx < len(self._explain_cards):
            self.after(60, lambda idx=start_play_idx: self._scroll_widget_into_view(self._explain_cards[idx]) if idx < len(self._explain_cards) else None)

    def _reset_interactive_qa(self) -> None:
        self.on_stop()
        self._asked_qa_indices = []
        self._render_active_tab(preserve_scroll=True)

    def _render_explanation_audio_bar(self, parent: tk.Widget) -> None:
        t = THEMES[self.theme_name]
        box = tk.Frame(parent, bg=t["bg_elevated"], highlightthickness=1, highlightbackground=t["border_strong"], padx=9, pady=8)
        box.pack(fill="x", pady=(0, 10))
        self._bind_wheel_recursive(box)

        row1 = tk.Frame(box, bg=t["bg_elevated"])
        row1.pack(fill="x")
        tk.Button(row1, text="⏮ Prev", relief="flat", bd=0, cursor="hand2", bg=t["bg_surface"], fg=t["text_primary"], font=scaled_font(8, self.font_scale, "bold"), padx=7, pady=4, command=lambda: self.on_step_chat(self.get_active_chat_turns(), -1)).pack(side="left", padx=(0, 3))
        self.btn_exp_play = tk.Button(row1, text="▶ Play Dialogue", relief="flat", bd=0, cursor="hand2", bg=t["accent_primary"], fg=t["accent_primary_fg"], font=scaled_font(8, self.font_scale, "bold"), padx=10, pady=4, command=lambda: self.on_toggle_chat(self.get_active_chat_turns()))
        self.btn_exp_play.pack(side="left", padx=3)
        tk.Button(row1, text="Next ⏭", relief="flat", bd=0, cursor="hand2", bg=t["bg_surface"], fg=t["text_primary"], font=scaled_font(8, self.font_scale, "bold"), padx=7, pady=4, command=lambda: self.on_step_chat(self.get_active_chat_turns(), 1)).pack(side="left", padx=3)
        tk.Button(row1, text="■ Stop", relief="flat", bd=0, cursor="hand2", bg=t["bg_surface"], fg=t["text_primary"], font=scaled_font(8, self.font_scale, "bold"), padx=7, pady=4, command=self.on_stop).pack(side="left", padx=(3, 0))

        row2 = tk.Frame(box, bg=t["bg_elevated"])
        row2.pack(fill="x", pady=(7, 0))
        tk.Label(row2, text="Voice:", bg=t["bg_elevated"], fg=t["text_secondary"], font=scaled_font(8, self.font_scale, "bold")).pack(side="left")
        eng_cb = ttk.Combobox(row2, textvariable=self.engine_var, state="readonly", width=21, values=list(self._engine_label_to_code.keys()))
        eng_cb.pack(side="left", padx=(4, 10))
        eng_cb.bind("<<ComboboxSelected>>", lambda _e: self.on_engine_change(self._engine_label_to_code.get(self.engine_var.get(), "auto")))

        tk.Label(row2, text="Pace:", bg=t["bg_elevated"], fg=t["text_secondary"], font=scaled_font(8, self.font_scale, "bold")).pack(side="left")
        p_cb = ttk.Combobox(row2, textvariable=self.pause_var, state="readonly", width=13, values=list(self._pause_label_to_sec.keys()))
        p_cb.pack(side="left", padx=(4, 0))
        p_cb.bind("<<ComboboxSelected>>", lambda _e: self.on_pause_change(self._pause_label_to_sec.get(self.pause_var.get(), 0.28)))

        if self.studio_configured:
            tk.Button(
                box,
                text="✨ Play Full Multi-Speaker Studio Dialogue (WAV)",
                relief="flat",
                bd=0,
                cursor="hand2",
                bg=t["bg_surface"],
                fg=t["accent_primary"],
                highlightthickness=1,
                highlightbackground=t["accent_primary"],
                font=scaled_font(8, self.font_scale, "bold"),
                pady=4,
                command=lambda: self.on_play_multi(self.get_active_chat_turns()),
            ).pack(fill="x", pady=(7, 0))

        self._style_quick_buttons()

    def _build_spoken_dialogue_card(self, parent: tk.Widget, turn: dict, idx: int) -> tk.Frame:
        t = THEMES[self.theme_name]
        spk_col = t[SPEAKER_COLOR_KEY.get(turn["accent_token"], "speaker_claire")]
        bg = t["bg_elevated"]

        outer = tk.Frame(parent, bg=bg, highlightthickness=2, highlightbackground=t["border_subtle"], cursor="hand2")
        stripe = tk.Frame(outer, width=5, bg=spk_col, cursor="hand2")
        stripe.pack(side="left", fill="y")

        body = tk.Frame(outer, bg=bg, padx=10, pady=8, cursor="hand2")
        body.pack(side="left", fill="both", expand=True)

        top = tk.Frame(body, bg=bg, cursor="hand2")
        top.pack(fill="x", pady=(0, 5))

        tone_lbl = tk.Label(
            top,
            text=turn["tone"],
            bg=t["bg_surface"],
            fg=t["text_primary"],
            highlightthickness=1,
            highlightbackground=t["border_strong"],
            font=scaled_font(8, self.font_scale, "bold"),
            padx=7,
            pady=1,
            cursor="hand2",
        )
        tone_lbl.pack(side="right", anchor="n", padx=(6, 0))

        av = tk.Label(
            top,
            text=turn["initials"],
            bg=spk_col,
            fg=t["speaker_avatar_fg"],
            font=scaled_font(8, self.font_scale, "bold"),
            width=3,
            pady=2,
            cursor="hand2",
        )
        av.pack(side="left", padx=(0, 8))

        who = tk.Frame(top, bg=bg, cursor="hand2")
        who.pack(side="left", fill="x", expand=True)
        name_lbl = tk.Label(who, text=turn["speaker"], bg=bg, fg=t["text_primary"], font=scaled_font(9, self.font_scale, "bold"), anchor="w", cursor="hand2")
        name_lbl.pack(fill="x")
        role_lbl = tk.Label(who, text=f"{turn['role']} · {turn['voice_label']}", bg=bg, fg=t["text_muted"], font=scaled_font(8, self.font_scale), anchor="w", justify="left", wraplength=max(150, self._content_width - 235), cursor="hand2")
        role_lbl.pack(fill="x")
        self._wrap_labels.append((role_lbl, 235))

        txt_lbl = tk.Label(
            body,
            text=turn["text"],
            bg=bg,
            fg=t["text_primary"],
            font=scaled_font(9, self.font_scale),
            anchor="w",
            justify="left",
            wraplength=max(230, self._content_width - 96),
            cursor="hand2",
        )
        txt_lbl.pack(fill="x")
        self._wrap_labels.append((txt_lbl, 96))

        click_cb = lambda _ev, i=idx: self.on_play_chat(self.get_active_chat_turns(), i)
        for w in (outer, stripe, body, top, av, who, name_lbl, role_lbl, tone_lbl, txt_lbl):
            w.bind("<Button-1>", click_cb)
            self._bind_wheel_recursive(w)

        return outer

    # =========================================================================
    # TAB 2: PROOF STEPS (100% TEXT-ONLY INTERACTIVE GUIDE — ZERO VOICE AUDIO!)
    # =========================================================================
    def _render_proof_tab(self, node: dict) -> None:
        t = THEMES[self.theme_name]
        tk.Frame(self.inner, height=10, bg=t["bg_surface"]).pack(fill="x")

        # 1. How the Proof Works (Strategy + Pillars + Big-Picture Overview)
        c1 = self._make_card(self.inner, "How the Proof Works (Roadmap)", accent_color=t["prf_stroke"])
        self._add_math_text(c1, node["proof_method"], bg_key="bg_card", fg_key="prf_stroke", base_size=10)

        tk.Frame(c1, height=6, bg=t["bg_card"]).pack(fill="x")
        self._add_math_text(c1, node.get("proof_overview", ""), bg_key="bg_card", fg_key="text_primary", base_size=9)

        pillars = [
            self.node_map[e["source"]]
            for e in node["incoming"]
            if e["source"] in self.node_map and self.node_map[e["source"]]["kind"] == "proof"
        ]
        if pillars:
            prow = tk.Frame(c1, bg=t["bg_card"])
            prow.pack(fill="x", pady=(8, 0))
            for p in pillars:
                tk.Button(
                    prow,
                    text=f"∎ {p['code']}: {p['label_short']}",
                    relief="flat",
                    bd=0,
                    cursor="hand2",
                    bg=t["bg_elevated"],
                    fg=t["text_primary"],
                    highlightthickness=1,
                    highlightbackground=t["prf_stroke"],
                    font=scaled_font(8, self.font_scale, "bold"),
                    padx=8,
                    pady=4,
                    command=lambda pid=p["id"]: self.on_jump_node(pid),
                ).pack(anchor="w", pady=2)

        # 2. Interactive Proof Companion Controls & Step-by-Step Cards (NO AUDIO!)
        steps = node.get("proof_steps", [])
        guides = node.get("proof_step_guides", [])
        done_set = self._understood_steps.setdefault(node["id"], set())
        total_steps = len(steps)

        c2 = self._make_card(
            self.inner,
            "Step-by-Step Proof & Interactive Plain-English Companion",
            accent_color=t["thm_stroke"],
            right_badge=f"{len(done_set)}/{total_steps} understood",
        )

        # Interactive Walkthrough + Mastery Progress Bar
        ctrl = tk.Frame(c2, bg=t["bg_elevated"], highlightthickness=1, highlightbackground=t["border_strong"], padx=10, pady=8)
        ctrl.pack(fill="x", pady=(0, 10))
        self._bind_wheel_recursive(ctrl)

        # Mastery progress bar
        pbar_bg = tk.Frame(ctrl, bg=t["bg_surface"], height=7)
        pbar_bg.pack(fill="x", pady=(0, 7))
        ratio = (len(done_set) / total_steps) if total_steps else 0.0
        if ratio > 0:
            tk.Frame(pbar_bg, bg=t["cor_stroke"], height=7).place(relx=0.0, rely=0.0, relwidth=ratio, relheight=1.0)

        crow1 = tk.Frame(ctrl, bg=t["bg_elevated"])
        crow1.pack(fill="x")
        tk.Button(
            crow1,
            text="📋 Show All Steps" if self._walkthrough_mode else "🧭 Step-by-Step Focus",
            relief="flat",
            bd=0,
            cursor="hand2",
            bg=t["accent_primary"],
            fg=t["accent_primary_fg"],
            font=scaled_font(8, self.font_scale, "bold"),
            padx=9,
            pady=4,
            command=self._toggle_walkthrough_mode,
        ).pack(side="left", padx=(0, 5))

        all_open = len(self._open_step_chats) >= total_steps and total_steps > 0
        tk.Button(
            crow1,
            text="💬 Hide All Chats" if all_open else "💬 Open All Everyday Chats",
            relief="flat",
            bd=0,
            cursor="hand2",
            bg=t["bg_surface"],
            fg=t["text_primary"],
            font=scaled_font(8, self.font_scale, "bold"),
            padx=9,
            pady=4,
            command=lambda: self._set_all_step_chats(not all_open, total_steps),
        ).pack(side="left")

        if self._walkthrough_mode and total_steps > 0:
            wrow = tk.Frame(ctrl, bg=t["bg_elevated"])
            wrow.pack(fill="x", pady=(7, 0))
            tk.Button(
                wrow,
                text="← Prev Step",
                relief="flat",
                bd=0,
                cursor="hand2",
                state="disabled" if self._walkthrough_step <= 0 else "normal",
                bg=t["bg_surface"],
                fg=t["text_primary"],
                font=scaled_font(8, self.font_scale, "bold"),
                padx=9,
                pady=4,
                command=lambda: self._set_walkthrough_step(self._walkthrough_step - 1),
            ).pack(side="left")
            tk.Label(
                wrow,
                text=f"Viewing Step {self._walkthrough_step + 1} of {total_steps}",
                bg=t["bg_elevated"],
                fg=t["text_primary"],
                font=scaled_font(8, self.font_scale, "bold"),
            ).pack(side="left", expand=True)
            tk.Button(
                wrow,
                text="Next Step →",
                relief="flat",
                bd=0,
                cursor="hand2",
                state="disabled" if self._walkthrough_step >= total_steps - 1 else "normal",
                bg=t["accent_primary"],
                fg=t["accent_primary_fg"],
                font=scaled_font(8, self.font_scale, "bold"),
                padx=9,
                pady=4,
                command=lambda: self._set_walkthrough_step(self._walkthrough_step + 1),
            ).pack(side="right")

        # Determine which steps to display
        indices_to_show = [self._walkthrough_step] if (self._walkthrough_mode and total_steps > 0) else list(range(total_steps))

        for idx in indices_to_show:
            step_text = steps[idx]
            guide = guides[idx] if idx < len(guides) else None
            is_done = idx in done_set
            chat_open = idx in self._open_step_chats or self._walkthrough_mode
            why_open = idx in self._open_step_whys

            scard = tk.Frame(
                c2,
                bg=t["bg_elevated"],
                highlightthickness=2,
                highlightbackground=t["cor_stroke"] if is_done else t["border_subtle"],
            )
            scard.pack(fill="x", pady=(0, 12))
            self._bind_wheel_recursive(scard)

            # Step Header Strip
            shdr = tk.Frame(scard, bg=t["bg_surface"], padx=10, pady=6)
            shdr.pack(fill="x")
            self._bind_wheel_recursive(shdr)

            tk.Label(
                shdr,
                text=f"STEP {idx + 1} OF {total_steps}",
                bg=t["cor_badge_bg"] if is_done else t["prf_badge_bg"],
                fg=t["cor_badge_fg"] if is_done else t["prf_badge_fg"],
                font=scaled_font(8, self.font_scale, "bold"),
                padx=7,
                pady=1,
            ).pack(side="left")

            tk.Button(
                shdr,
                text="✓ Understood" if is_done else "○ Mark Understood",
                relief="flat",
                bd=0,
                cursor="hand2",
                bg=t["cor_fill"] if is_done else t["bg_elevated"],
                fg=t["text_primary"],
                highlightthickness=1,
                highlightbackground=t["cor_stroke"] if is_done else t["border_strong"],
                font=scaled_font(8, self.font_scale, "bold"),
                padx=8,
                pady=2,
                command=lambda i=idx: self._toggle_step_understood(i),
            ).pack(side="right")

            # Formal Math Step (STIX TeX rendered cleanly!)
            math_box = tk.Frame(scard, bg=t["bg_elevated"], padx=11, pady=9)
            math_box.pack(fill="x")
            self._bind_wheel_recursive(math_box)
            self._add_math_text(math_box, step_text, bg_key="bg_elevated", fg_key="text_primary", base_size=10, pad_width=88)

            # Thorough Plain-English Breakdown ("In plain words")
            if guide:
                plain_box = tk.Frame(scard, bg=t["bg_card"], padx=11, pady=8)
                plain_box.pack(fill="x")
                self._bind_wheel_recursive(plain_box)
                tk.Label(
                    plain_box,
                    text="WHAT THIS STEP MEANS",
                    bg=t["bg_card"],
                    fg=t["thm_stroke"],
                    font=scaled_font(7, self.font_scale, "bold"),
                    anchor="w",
                ).pack(fill="x", pady=(0, 3))
                self._add_math_text(plain_box, guide["plain_explanation"], bg_key="bg_card", fg_key="text_secondary", base_size=9, pad_width=88)

                # Interactive Question Buttons on this step (NO AUDIO — pure interactive text!)
                irow = tk.Frame(scard, bg=t["bg_card"], padx=11, pady=6)
                irow.pack(fill="x")
                self._bind_wheel_recursive(irow)

                tk.Button(
                    irow,
                    text="💬 Hide Chat" if chat_open else "💬 Everyday Chat",
                    relief="flat",
                    bd=0,
                    cursor="hand2",
                    bg=t["accent_primary"] if chat_open else t["bg_elevated"],
                    fg=t["accent_primary_fg"] if chat_open else t["text_primary"],
                    highlightthickness=1,
                    highlightbackground=t["accent_primary"] if chat_open else t["border_strong"],
                    font=scaled_font(8, self.font_scale, "bold"),
                    padx=8,
                    pady=4,
                    command=lambda i=idx: self._toggle_step_chat(i),
                ).pack(side="left", padx=(0, 5))

                tk.Button(
                    irow,
                    text="🤔 Hide Why" if why_open else "🤔 Why Needed?",
                    relief="flat",
                    bd=0,
                    cursor="hand2",
                    bg=t["lem_badge_bg"] if why_open else t["bg_elevated"],
                    fg=t["lem_badge_fg"] if why_open else t["text_primary"],
                    highlightthickness=1,
                    highlightbackground=t["lem_stroke"] if why_open else t["border_strong"],
                    font=scaled_font(8, self.font_scale, "bold"),
                    padx=8,
                    pady=4,
                    command=lambda i=idx: self._toggle_step_why(i),
                ).pack(side="left", padx=(0, 5))

                if self.on_discuss_step is not None:
                    tk.Button(
                        irow,
                        text="🎙 Talk in Corner Chat",
                        relief="flat",
                        bd=0,
                        cursor="hand2",
                        bg=t["prf_fill"],
                        fg=t["text_primary"],
                        highlightthickness=1,
                        highlightbackground=t["prf_stroke"],
                        font=scaled_font(8, self.font_scale, "bold"),
                        padx=8,
                        pady=4,
                        command=lambda i=idx: self.on_discuss_step(i),
                    ).pack(side="left")

                # Revealed "Why Needed" box
                if why_open:
                    wbox = tk.Frame(scard, bg=t["lem_fill"], padx=11, pady=8)
                    wbox.pack(fill="x")
                    self._bind_wheel_recursive(wbox)
                    tk.Label(
                        wbox,
                        text="WHY THIS STEP MATTERS (WHAT BREAKS WITHOUT IT)",
                        bg=t["lem_fill"],
                        fg=t["text_primary"],
                        font=scaled_font(7, self.font_scale, "bold"),
                        anchor="w",
                    ).pack(fill="x", pady=(0, 3))
                    self._add_math_text(wbox, guide["why_needed"], bg_key="lem_fill", fg_key="text_primary", base_size=9, pad_width=88)

                # Revealed Everyday Non-Math Friendly Chat (2 warm turns, text-only!)
                if chat_open:
                    chat_wrap = tk.Frame(scard, bg=t["bg_surface"], padx=10, pady=8)
                    chat_wrap.pack(fill="x")
                    self._bind_wheel_recursive(chat_wrap)
                    tk.Label(
                        chat_wrap,
                        text="EVERYDAY CHAT (PLAIN NON-MATH LANGUAGE)",
                        bg=t["bg_surface"],
                        fg=t["text_muted"],
                        font=scaled_font(7, self.font_scale, "bold"),
                        anchor="w",
                    ).pack(fill="x", pady=(0, 5))

                    for turn in guide.get("friendly_chat", []):
                        self._build_quiet_chat_bubble(chat_wrap, turn).pack(fill="x", pady=(0, 6))

        # 3. Formal Definitions in IEEE Paper (STIX TeX!)
        defs = node.get("paper_definitions", [])
        if defs:
            c3 = self._make_card(self.inner, "Formal Definitions in the IEEE Paper")
            for d in defs:
                row = tk.Frame(c3, bg=t["bg_card"])
                row.pack(fill="x", pady=3)
                tk.Label(row, text="▸", bg=t["bg_card"], fg=t["thm_stroke"], font=scaled_font(9, self.font_scale, "bold")).pack(side="left", anchor="n", padx=(0, 6))
                dbody = tk.Frame(row, bg=t["bg_card"])
                dbody.pack(side="left", fill="both", expand=True)
                self._add_math_text(dbody, d, bg_key="bg_card", fg_key="text_primary", base_size=9, pad_width=95)

    def _build_quiet_chat_bubble(self, parent: tk.Widget, turn: dict) -> tk.Frame:
        """Render a cozy text-only everyday chat turn (zero audio controls)."""
        t = THEMES[self.theme_name]
        spk_col = t[SPEAKER_COLOR_KEY.get(turn["accent_token"], "speaker_claire")]
        bg = t["bg_elevated"]

        outer = tk.Frame(parent, bg=bg, highlightthickness=1, highlightbackground=t["border_subtle"])
        tk.Frame(outer, width=4, bg=spk_col).pack(side="left", fill="y")
        body = tk.Frame(outer, bg=bg, padx=9, pady=7)
        body.pack(side="left", fill="both", expand=True)

        top = tk.Frame(body, bg=bg)
        top.pack(fill="x", pady=(0, 3))
        tk.Label(
            top,
            text=turn["initials"],
            bg=spk_col,
            fg=t["speaker_avatar_fg"],
            font=scaled_font(7, self.font_scale, "bold"),
            width=3,
            pady=1,
        ).pack(side="left", padx=(0, 7))
        tk.Label(top, text=turn["speaker"], bg=bg, fg=t["text_primary"], font=scaled_font(8, self.font_scale, "bold")).pack(side="left")
        tk.Label(top, text=f"  ·  {turn['role']}", bg=bg, fg=t["text_muted"], font=scaled_font(8, self.font_scale)).pack(side="left")

        lbl = tk.Label(
            body,
            text=turn["text"],
            bg=bg,
            fg=t["text_primary"],
            font=scaled_font(9, self.font_scale),
            anchor="w",
            justify="left",
            wraplength=max(210, self._content_width - 115),
        )
        lbl.pack(fill="x")
        self._wrap_labels.append((lbl, 115))
        self._bind_wheel_recursive(outer)
        self._bind_wheel_recursive(body)
        self._bind_wheel_recursive(lbl)
        return outer

    def _toggle_step_chat(self, idx: int) -> None:
        if idx in self._open_step_chats:
            self._open_step_chats.remove(idx)
        else:
            self._open_step_chats.add(idx)
        self._render_active_tab(preserve_scroll=True)

    def _toggle_step_why(self, idx: int) -> None:
        if idx in self._open_step_whys:
            self._open_step_whys.remove(idx)
        else:
            self._open_step_whys.add(idx)
        self._render_active_tab(preserve_scroll=True)

    def _toggle_step_understood(self, idx: int) -> None:
        if not self.current_node:
            return
        done = self._understood_steps.setdefault(self.current_node["id"], set())
        if idx in done:
            done.remove(idx)
        else:
            done.add(idx)
        self._render_active_tab(preserve_scroll=True)

    def _toggle_walkthrough_mode(self) -> None:
        self._walkthrough_mode = not self._walkthrough_mode
        self._walkthrough_step = 0
        self._render_active_tab(preserve_scroll=False)

    def _set_walkthrough_step(self, step_idx: int) -> None:
        if not self.current_node:
            return
        total = len(self.current_node.get("proof_steps", []))
        self._walkthrough_step = max(0, min(max(0, total - 1), step_idx))
        self._open_step_chats.add(self._walkthrough_step)
        self._render_active_tab(preserve_scroll=False)

    def _set_all_step_chats(self, open_all: bool, total: int) -> None:
        self._open_step_chats = set(range(total)) if open_all else set()
        self._render_active_tab(preserve_scroll=True)

    # =========================================================================
    # TAB 3: CONNECTIONS
    # =========================================================================
    def _render_links_tab(self, node: dict) -> None:
        t = THEMES[self.theme_name]
        tk.Frame(self.inner, height=10, bg=t["bg_surface"]).pack(fill="x")

        c_in = self._make_card(self.inner, f"Builds On / Proof Pillars ({len(node['incoming'])})")
        if not node["incoming"]:
            tk.Label(c_in, text="No incoming prerequisites — foundational starting point.", bg=t["bg_card"], fg=t["text_secondary"], font=scaled_font(9, self.font_scale), anchor="w").pack(fill="x")
        for e in node["incoming"]:
            self._build_link_card(c_in, e["source"], e["type"], e["label"])

        c_out = self._make_card(self.inner, f"Enables / Extends To ({len(node['outgoing'])})")
        if not node["outgoing"]:
            tk.Label(c_out, text="Terminal result or corollary in this map.", bg=t["bg_card"], fg=t["text_secondary"], font=scaled_font(9, self.font_scale), anchor="w").pack(fill="x")
        for e in node["outgoing"]:
            self._build_link_card(c_out, e["target"], e["type"], e["label"])

    def _build_link_card(self, parent: tk.Widget, target_id: str, edge_type: str, reason: str) -> None:
        target = self.node_map.get(target_id)
        if not target:
            return
        t = THEMES[self.theme_name]
        km = KIND_META[target["kind"]]
        pref = km["prefix"]
        edge_lbl = EDGE_META.get(edge_type, {}).get("label", edge_type)

        card = tk.Frame(parent, bg=t["bg_elevated"], highlightthickness=1, highlightbackground=t["border_subtle"], padx=10, pady=8, cursor="hand2")
        card.pack(fill="x", pady=(0, 7))

        top = tk.Frame(card, bg=t["bg_elevated"], cursor="hand2")
        top.pack(fill="x")
        b1 = tk.Label(top, text=f"{km['badge']} · {target['code']}", bg=t[f"{pref}_badge_bg"], fg=t[f"{pref}_badge_fg"], font=scaled_font(8, self.font_scale, "bold"), padx=6, pady=1, cursor="hand2")
        b1.pack(side="left")
        b2 = tk.Label(top, text=edge_lbl, bg=t["bg_surface"], fg=t["text_primary"], font=scaled_font(8, self.font_scale, "bold"), padx=6, pady=1, cursor="hand2")
        b2.pack(side="right")

        tlbl = tk.Label(card, text=target["title"], bg=t["bg_elevated"], fg=t["text_primary"], font=scaled_font(9, self.font_scale, "bold"), anchor="w", justify="left", wraplength=max(240, self._content_width - 80), cursor="hand2")
        tlbl.pack(fill="x", pady=(4, 2))
        self._wrap_labels.append((tlbl, 80))

        rlbl = tk.Label(card, text=reason, bg=t["bg_elevated"], fg=t["text_secondary"], font=scaled_font(8, self.font_scale), anchor="w", justify="left", wraplength=max(240, self._content_width - 80), cursor="hand2")
        rlbl.pack(fill="x")
        self._wrap_labels.append((rlbl, 80))

        for w in (card, top, b1, b2, tlbl, rlbl):
            w.bind("<Button-1>", lambda _ev, tid=target_id: self.on_jump_node(tid))
            self._bind_wheel_recursive(w)

    def _apply_speaking_highlight(self) -> None:
        t = THEMES[self.theme_name]
        active_card: tk.Frame | None = None

        for idx, card in enumerate(self._explain_cards):
            if not card.winfo_exists():
                continue
            on = self.is_playing and idx == self.speaking_idx
            card.config(highlightbackground=t["focus_ring"] if on else t["border_subtle"], highlightthickness=3 if on else 2)
            if on:
                active_card = card

        if active_card is not None:
            self._scroll_widget_into_view(active_card)

    def _scroll_widget_into_view(self, widget: tk.Widget) -> None:
        try:
            self.inner.update_idletasks()
            total_h = max(1, self.inner.winfo_height())
            vis_h = max(1, self.scroll_canvas.winfo_height())
            if total_h <= vis_h:
                return
            wy = widget.winfo_rooty() - self.inner.winfo_rooty()
            wh = widget.winfo_height()
            top_frac, bot_frac = self.scroll_canvas.yview()
            cur_top = top_frac * total_h
            cur_bot = bot_frac * total_h
            if wy < cur_top + 10 or (wy + wh) > cur_bot - 10:
                target = max(0.0, min(1.0, (wy - 36) / total_h))
                self.scroll_canvas.yview_moveto(target)
        except Exception:
            pass
