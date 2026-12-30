"""Cozy Bottom-Corner Interactive Proof Chat Companion with Warcraft 3–style Talking Portrait.

Sits neatly in the bottom-right corner of the map canvas, featuring:
- Animated Warcraft 3–style talking character portrait driven by live speech amplitude
- Back-and-forth friendly everyday conversations specifically tailored to the CURRENT proof
- Voice audio ON by default for every chat exchange (with one-click mute/stop/replay)
- Smart free-text question box + one-click proof walkthrough & step-by-step dialogue chips
"""

from __future__ import annotations

import re
import tkinter as tk
from tkinter import ttk
from typing import Callable

from math_format import latex_to_unicode
from portrait_widget import WarcraftPortraitWidget
from themes import SPEAKER_COLOR_KEY, THEMES, scaled_font


def _clean_for_speech(text: str) -> str:
    """Ensure any plain-English explanation spoken in chat reads naturally without raw LaTeX."""
    s = latex_to_unicode(text)
    s = re.sub(r"`([^`]+)`", r"\1", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"\1", s)
    s = re.sub(r"\*([^*]+)\*", r"\1", s)
    s = s.replace("∎", "").strip()
    return s


def _make_turn(speaker: str, emotion: str, text: str, tag: str) -> dict:
    accent_map = {
        "Claire Bennett": ("CB", "speaker-claire"),
        "Samir Patel": ("SP", "speaker-samir"),
        "Hannah Brooks": ("HB", "speaker-hannah"),
        "Owen Morales": ("OM", "speaker-owen"),
    }
    initials, accent = accent_map.get(speaker, ("SP", "speaker-samir"))
    return {
        "speaker": speaker,
        "initials": initials,
        "accent_token": accent,
        "emotion": emotion,
        "text": _clean_for_speech(text),
        "cache_tag": tag,
    }


def build_proof_chat_reply(
    node: dict,
    node_map: dict[str, dict],
    user_query: str,
    focus_step_idx: int,
) -> tuple[list[dict], int]:
    """Generate a warm, back-and-forth plain-English conversation for the current proof."""
    q = user_query.strip().lower()
    nid = node["id"]
    guides = node.get("proof_step_guides", [])
    total = len(guides)
    qa_list = node.get("interactive_qa", [])
    next_step = focus_step_idx

    # 1. Explicit step request ("step 2", "explain step 3", "3")
    step_match = re.search(r"\bstep\s*(\d+)\b", q) or (re.fullmatch(r"(\d+)", q))
    if step_match and total > 0:
        idx = max(0, min(total - 1, int(step_match.group(1)) - 1))
        g = guides[idx]
        if any(w in q for w in ("why", "need", "skip", "break", "matter", "without")):
            turns = [
                _make_turn("Claire Bennett", "curious", f"Wait—why do we really need step {idx + 1} here? What breaks if we skip it?", f"pchat_why_q_{idx}"),
                _make_turn("Samir Patel", "thoughtful", g["why_needed"], f"pchat_why_a_{idx}"),
            ]
        else:
            chat = g.get("friendly_chat", [])
            turns = [
                _make_turn(t["speaker"], "curious" if i == 0 else "warm", t["text"], f"pchat_step_{idx}_{i}")
                for i, t in enumerate(chat)
            ]
            if not turns:
                turns = [_make_turn("Samir Patel", "warm", g["plain_explanation"], f"pchat_step_fb_{idx}")]
        return turns, min(total - 1, idx + 1)

    # 2. Full proof walkthrough back-and-forth
    if any(w in q for w in ("whole proof", "full proof", "walk me through", "walkthrough", "from start", "overview", "big picture", "roadmap")):
        turns = [
            _make_turn("Claire Bennett", "curious", f"Okay, let's zoom out on {node['title']}. How does the whole proof fit together from start to finish?", "pchat_full_0"),
            _make_turn("Owen Morales", "warm", node.get("proof_overview", node["plain_summary"]), "pchat_full_1"),
        ]
        # Add the heart of step 1 and final step as lively back-and-forth
        if total >= 1 and guides[0].get("friendly_chat"):
            c0 = guides[0]["friendly_chat"]
            turns.append(_make_turn(c0[0]["speaker"], "curious", c0[0]["text"], "pchat_full_s0_0"))
            if len(c0) > 1:
                turns.append(_make_turn(c0[1]["speaker"], "warm", c0[1]["text"], "pchat_full_s0_1"))
        if total >= 2 and guides[-1].get("friendly_chat"):
            cl = guides[-1]["friendly_chat"]
            turns.append(_make_turn("Hannah Brooks", "excited", f"And to bring it all home at the finish: {cl[-1]['text']}", "pchat_full_end"))
        return turns, 0

    # 3. "Next step" progression
    if any(w in q for w in ("next step", "continue", "keep going", "next")):
        if total > 0:
            idx = max(0, min(total - 1, focus_step_idx))
            g = guides[idx]
            chat = g.get("friendly_chat", [])
            turns = [
                _make_turn(t["speaker"], "curious" if i == 0 else "warm", t["text"], f"pchat_step_{idx}_{i}")
                for i, t in enumerate(chat)
            ]
            if idx == total - 1:
                turns.append(_make_turn("Owen Morales", "triumphant", "And that wraps up the final piece of the proof! Every link in the chain holds tight.", f"pchat_step_done_{idx}"))
                next_step = 0
            else:
                next_step = idx + 1
            return turns, next_step

    # 4. "Why needed / what breaks"
    if any(w in q for w in ("why", "break", "wrong", "fail", "ignore", "skip", "matter")):
        if "ignore" in q or "wrong" in q:
            if len(qa_list) >= 2:
                turns = [
                    _make_turn(t["speaker"], t["emotion"], t["text"], f"pchat_qa1_{i}")
                    for i, t in enumerate(qa_list[1]["turns"])
                ]
                return turns, focus_step_idx
        if total > 0:
            idx = max(0, min(total - 1, focus_step_idx))
            turns = [
                _make_turn("Claire Bennett", "skeptical", f"Hold on—what would actually go wrong in step {idx + 1} if we got sloppy?", f"pchat_why_q_{idx}"),
                _make_turn("Hannah Brooks", "thoughtful", guides[idx]["why_needed"], f"pchat_why_a_{idx}"),
            ]
            return turns, focus_step_idx

    # 5. Analogy / real-life / example
    if any(w in q for w in ("analogy", "example", "real life", "everyday", "simple", "plain", "picture", "metaphor")):
        if qa_list:
            turns = [
                _make_turn(t["speaker"], t["emotion"], t["text"], f"pchat_qa0_{i}")
                for i, t in enumerate(qa_list[0]["turns"])
            ]
            return turns, focus_step_idx

    # 6. Connections / neighbors / prerequisites
    if any(w in q for w in ("connect", "neighbor", "depend", "before", "after", "unlock", "relate", "pillar", "link")):
        ins = [node_map[e["source"]]["title"] for e in node.get("incoming", []) if e["source"] in node_map]
        outs = [node_map[e["target"]]["title"] for e in node.get("outgoing", []) if e["target"] in node_map]
        in_str = ", ".join(ins[:3]) if ins else "first principles all on its own"
        out_str = ", ".join(outs[:3]) if outs else "a finished destination on this map"
        turns = [
            _make_turn("Claire Bennett", "curious", "How does this proof fit into the bigger map around it?", "pchat_conn_0"),
            _make_turn(
                "Owen Morales",
                "warm",
                f"It builds directly on {in_str}. And once you nail this result, it immediately opens the door to {out_str}!",
                "pchat_conn_1",
            ),
        ]
        return turns, focus_step_idx

    # 7. Summary / TL;DR / one sentence
    if any(w in q for w in ("summary", "summarize", "short", "one sentence", "breath", "tldr", "recap")):
        if len(qa_list) >= 3:
            turns = [
                _make_turn(t["speaker"], t["emotion"], t["text"], f"pchat_qa2_{i}")
                for i, t in enumerate(qa_list[2]["turns"])
            ]
            return turns, focus_step_idx

    # 8. Greeting
    if re.fullmatch(r"(hi|hey|hello|yo|good morning|good evening|hola)[!.?]*", q):
        turns = [
            _make_turn("Samir Patel", "excited", f"Hey there! Pull up a chair—we're looking at {node['title']} right now. Want to walk through the whole proof together, or jump right into step one?", "pchat_greet"),
        ]
        return turns, focus_step_idx

    # 9. Smart keyword match across all step guides & interactive Q&A
    q_words = {w for w in re.findall(r"[a-z]{3,}", q) if w not in ("the", "and", "for", "that", "this", "with", "what", "how", "can", "you", "about", "does", "proof")}
    best_score = 0
    best_step = -1
    for idx, g in enumerate(guides):
        hay = (g["plain_explanation"] + " " + g["why_needed"] + " " + " ".join(c["text"] for c in g.get("friendly_chat", []))).lower()
        score = sum(1 for w in q_words if w in hay)
        if score > best_score:
            best_score = score
            best_step = idx

    if best_step >= 0 and best_score >= 1:
        g = guides[best_step]
        chat = g.get("friendly_chat", [])
        turns = [
            _make_turn("Claire Bennett", "curious", f"That ties right into step {best_step + 1} of the proof!", f"pchat_kw_h_{best_step}"),
            _make_turn("Samir Patel", "warm", chat[-1]["text"] if chat else g["plain_explanation"], f"pchat_kw_b_{best_step}"),
        ]
        return turns, min(total - 1, best_step + 1)

    # 10. Friendly general fallback grounded in the current proof
    ed = node.get("explanation_dialogue", [])
    reply_txt = ed[1]["text"] if len(ed) > 1 else node.get("proof_overview", node["plain_summary"])
    turns = [
        _make_turn("Claire Bennett", "warm", f"Great question! Let's break down {node['title']} in plain everyday terms.", f"pchat_gen_0_{nid}"),
        _make_turn("Samir Patel", "warm", reply_txt, f"pchat_gen_1_{nid}"),
    ]
    return turns, focus_step_idx


class CozyProofChatDock(tk.Frame):
    """Bottom-corner cozy interactive Proof Chat AI with Warcraft 3 animated talking portrait & voice."""

    def __init__(
        self,
        parent: tk.Widget,
        node_map: dict[str, dict],
        on_speak_turns: Callable[[str, list[dict], int], None],
        on_stop_audio: Callable[[], None],
        on_highlight_step: Callable[[int], None],
    ) -> None:
        super().__init__(parent, bd=0, highlightthickness=2)
        self.node_map = node_map
        self.on_speak_turns = on_speak_turns
        self.on_stop_audio = on_stop_audio
        self.on_highlight_step = on_highlight_step

        self.theme_name = "dark"
        self.font_scale = 100
        self.current_node: dict | None = None
        self.voice_enabled = True
        self.minimized = False
        self.focus_step_idx = 0

        self._messages: list[dict] = []  # {kind: 'user'|'turn', text/turn, id}
        self._msg_widgets: list[tk.Widget] = []
        self._active_bubble_idx = -1

        self._build_ui()

    def _build_ui(self) -> None:
        # Top Section: Warcraft 3 Portrait (Left) + Companion Header & Controls (Right)
        self.top_row = tk.Frame(self, bd=0, padx=10, pady=8)
        self.top_row.pack(fill="x")

        self.portrait = WarcraftPortraitWidget(self.top_row, size=104)
        self.portrait.pack(side="left", anchor="n")

        self.header_right = tk.Frame(self.top_row, bd=0)
        self.header_right.pack(side="left", fill="both", expand=True, padx=(10, 0))

        self.title_bar = tk.Frame(self.header_right, bd=0)
        self.title_bar.pack(fill="x")
        self.btn_toggle_min = tk.Button(
            self.title_bar,
            text="▾",
            relief="flat",
            bd=0,
            cursor="hand2",
            padx=7,
            pady=1,
            command=self.toggle_minimize,
        )
        self.btn_toggle_min.pack(side="right", padx=(4, 0))
        self.chat_title = tk.Label(self.title_bar, text="💬 Cozy Proof Chat", anchor="w")
        self.chat_title.pack(side="left")
        self.node_pill = tk.Label(self.title_bar, text="M17 · T1", padx=6, pady=1)
        self.node_pill.pack(side="left", padx=(6, 0))

        self.status_lbl = tk.Label(
            self.header_right,
            text="Ask me anything about this proof!",
            anchor="w",
            justify="left",
            wraplength=295,
        )
        self.status_lbl.pack(fill="x", pady=(4, 6))

        self.ctrl_row = tk.Frame(self.header_right, bd=0)
        self.ctrl_row.pack(fill="x")

        self.btn_full_chat = tk.Button(
            self.ctrl_row,
            text="▶ Full Proof Chat",
            relief="flat",
            bd=0,
            cursor="hand2",
            padx=8,
            pady=4,
            command=self.play_full_proof_chat,
        )
        self.btn_full_chat.pack(side="left", padx=(0, 4))

        self.btn_voice_toggle = tk.Button(
            self.ctrl_row,
            text="🔊 Voice ON",
            relief="flat",
            bd=0,
            highlightthickness=1,
            cursor="hand2",
            padx=7,
            pady=3,
            command=self._toggle_voice,
        )
        self.btn_voice_toggle.pack(side="left", padx=(0, 4))

        self.btn_stop = tk.Button(
            self.ctrl_row,
            text="■",
            relief="flat",
            bd=0,
            highlightthickness=1,
            cursor="hand2",
            padx=7,
            pady=3,
            command=self.on_stop_audio,
        )
        self.btn_stop.pack(side="left")

        # Expandable Body (Chat stream + Quick prompt chips + Input bar)
        self.body_frame = tk.Frame(self, bd=0)
        self.body_frame.pack(fill="both", expand=True)

        self.body_divider = tk.Frame(self.body_frame, height=1, bd=0)
        self.body_divider.pack(fill="x")

        # Scrollable Chat Transcript
        self.chat_wrap = tk.Frame(self.body_frame, bd=0, height=156)
        self.chat_wrap.pack(fill="both", expand=True, padx=8, pady=(6, 4))
        self.chat_wrap.pack_propagate(False)

        self.chat_canvas = tk.Canvas(self.chat_wrap, highlightthickness=0, bd=0)
        self.chat_scroll = ttk.Scrollbar(self.chat_wrap, orient="vertical", command=self.chat_canvas.yview)
        self.chat_canvas.configure(yscrollcommand=self.chat_scroll.set)
        self.chat_scroll.pack(side="right", fill="y")
        self.chat_canvas.pack(side="left", fill="both", expand=True)

        self.chat_inner = tk.Frame(self.chat_canvas, bd=0)
        self._chat_win = self.chat_canvas.create_window((0, 0), window=self.chat_inner, anchor="nw")
        self.chat_inner.bind("<Configure>", lambda _e: self.chat_canvas.configure(scrollregion=self.chat_canvas.bbox("all")))
        self.chat_canvas.bind("<Configure>", lambda e: self.chat_canvas.itemconfigure(self._chat_win, width=max(240, e.width)))
        self._bind_wheel(self.chat_wrap)
        self._bind_wheel(self.chat_canvas)
        self._bind_wheel(self.chat_inner)

        # Interactive Quick-Topic Chips
        self.chips_row = tk.Frame(self.body_frame, bd=0, padx=8, pady=4)
        self.chips_row.pack(fill="x")

        self.btn_chip_step = tk.Button(self.chips_row, text="🪜 Step 1", relief="flat", bd=0, highlightthickness=1, cursor="hand2", padx=7, pady=3, command=self._ask_next_step)
        self.btn_chip_step.pack(side="left", padx=(0, 4))
        self.btn_chip_why = tk.Button(self.chips_row, text="🤔 Why?", relief="flat", bd=0, highlightthickness=1, cursor="hand2", padx=7, pady=3, command=lambda: self.send_user_message("Why do we need this step?"))
        self.btn_chip_why.pack(side="left", padx=(0, 4))
        self.btn_chip_analogy = tk.Button(self.chips_row, text="☕ Analogy", relief="flat", bd=0, highlightthickness=1, cursor="hand2", padx=7, pady=3, command=lambda: self.send_user_message("Give me a simple everyday analogy"))
        self.btn_chip_analogy.pack(side="left", padx=(0, 4))
        self.btn_chip_links = tk.Button(self.chips_row, text="🔗 Links", relief="flat", bd=0, highlightthickness=1, cursor="hand2", padx=7, pady=3, command=lambda: self.send_user_message("How does this connect to neighbors?"))
        self.btn_chip_links.pack(side="left")

        # Bottom Free-Text Chat Input ("Ask about this proof…")
        self.input_row = tk.Frame(self.body_frame, bd=0, padx=8, pady=6)
        self.input_row.pack(fill="x")

        self._placeholder = "Ask anything about this proof…"
        self._has_placeholder = True
        self.input_var = tk.StringVar(value=self._placeholder)
        self.input_entry = tk.Entry(self.input_row, textvariable=self.input_var, relief="flat", bd=0, highlightthickness=1)
        self.input_entry.pack(side="left", fill="x", expand=True, ipady=4, padx=(0, 6))
        self.input_entry.bind("<FocusIn>", self._on_input_focus_in)
        self.input_entry.bind("<FocusOut>", self._on_input_focus_out)
        self.input_entry.bind("<Return>", lambda _e: self._on_send_input())

        self.btn_send = tk.Button(
            self.input_row,
            text="Send ↵",
            relief="flat",
            bd=0,
            cursor="hand2",
            padx=10,
            pady=4,
            command=self._on_send_input,
        )
        self.btn_send.pack(side="right")

    def _bind_wheel(self, w: tk.Widget) -> None:
        w.bind("<MouseWheel>", lambda e: self.chat_canvas.yview_scroll(int(-1 * (e.delta / 120)), "units"), add="+")
        w.bind("<Button-4>", lambda _e: self.chat_canvas.yview_scroll(-2, "units"), add="+")
        w.bind("<Button-5>", lambda _e: self.chat_canvas.yview_scroll(2, "units"), add="+")

    def apply_theme(self, theme_name: str, font_scale: int) -> None:
        self.theme_name = theme_name
        self.font_scale = font_scale
        t = THEMES[theme_name]

        self.config(bg=t["bg_surface"], highlightbackground=t["accent_primary"], highlightcolor=t["accent_primary"])
        self.top_row.config(bg=t["bg_surface"])
        self.header_right.config(bg=t["bg_surface"])
        self.title_bar.config(bg=t["bg_surface"])
        self.ctrl_row.config(bg=t["bg_surface"])
        self.body_frame.config(bg=t["bg_surface"])
        self.body_divider.config(bg=t["border_subtle"])
        self.chat_wrap.config(bg=t["bg_canvas"])
        self.chat_canvas.config(bg=t["bg_canvas"])
        self.chat_inner.config(bg=t["bg_canvas"])
        self.chips_row.config(bg=t["bg_surface"])
        self.input_row.config(bg=t["bg_surface"])

        self.portrait.apply_theme(theme_name, font_scale)

        self.chat_title.config(bg=t["bg_surface"], fg=t["text_primary"], font=scaled_font(9, font_scale, "bold"))
        self.node_pill.config(bg=t["thm_badge_bg"], fg=t["thm_badge_fg"], font=scaled_font(7, font_scale, "bold"))
        self.btn_toggle_min.config(bg=t["bg_elevated"], fg=t["text_primary"], font=scaled_font(9, font_scale, "bold"))
        self.status_lbl.config(bg=t["bg_surface"], fg=t["text_secondary"], font=scaled_font(8, font_scale))

        self.btn_full_chat.config(
            bg=t["accent_primary"],
            fg=t["accent_primary_fg"],
            activebackground=t["accent_primary"],
            activeforeground=t["accent_primary_fg"],
            font=scaled_font(8, font_scale, "bold"),
        )
        self._style_voice_btn()
        self.btn_stop.config(
            bg=t["bg_elevated"],
            fg=t["text_primary"],
            highlightbackground=t["border_strong"],
            font=scaled_font(8, font_scale, "bold"),
        )

        for chip in (self.btn_chip_step, self.btn_chip_why, self.btn_chip_analogy, self.btn_chip_links):
            chip.config(
                bg=t["bg_elevated"],
                fg=t["text_primary"],
                highlightbackground=t["border_strong"],
                activebackground=t["accent_primary"],
                activeforeground=t["accent_primary_fg"],
                font=scaled_font(8, font_scale, "bold"),
            )

        self.input_entry.config(
            bg=t["bg_elevated"],
            fg=t["text_muted"] if self._has_placeholder else t["text_primary"],
            insertbackground=t["text_primary"],
            highlightbackground=t["border_strong"],
            highlightcolor=t["focus_ring"],
            font=scaled_font(9, font_scale),
        )
        self.btn_send.config(
            bg=t["accent_primary"],
            fg=t["accent_primary_fg"],
            font=scaled_font(8, font_scale, "bold"),
        )
        self._render_messages()

    def _style_voice_btn(self) -> None:
        t = THEMES[self.theme_name]
        if self.voice_enabled:
            self.btn_voice_toggle.config(
                text="🔊 Voice ON",
                bg=t["cor_fill"],
                fg=t["text_primary"],
                highlightbackground=t["cor_stroke"],
                font=scaled_font(8, self.font_scale, "bold"),
            )
        else:
            self.btn_voice_toggle.config(
                text="🔇 Muted",
                bg=t["bg_elevated"],
                fg=t["text_muted"],
                highlightbackground=t["border_subtle"],
                font=scaled_font(8, self.font_scale, "bold"),
            )

    def _toggle_voice(self) -> None:
        self.voice_enabled = not self.voice_enabled
        if not self.voice_enabled:
            self.on_stop_audio()
        self._style_voice_btn()

    def toggle_minimize(self) -> None:
        self.minimized = not self.minimized
        if self.minimized:
            self.body_frame.pack_forget()
            self.btn_toggle_min.config(text="▴")
            self.place_configure(width=456)
        else:
            self.body_frame.pack(fill="both", expand=True)
            self.btn_toggle_min.config(text="▾")
            self.place_configure(width=456)

    def set_node_map(self, node_map: dict[str, dict]) -> None:
        self.node_map = node_map

    def set_node(self, node: dict) -> None:
        self.current_node = node
        self.focus_step_idx = 0
        self.node_pill.config(text=node["code"])
        self._update_step_chip()

        self._messages = []
        welcome = _make_turn(
            "Samir Patel",
            "warm",
            f"Hey! We're looking at {node['title']}. Click 'Full Proof Chat', step through one step at a time, or ask me anything below!",
            f"pchat_welcome_{node['id']}",
        )
        self._messages.append({"kind": "turn", "turn": welcome})
        self.portrait.set_speaker("Samir Patel", speaking=False)
        self.status_lbl.config(text=f"Ready to chat about {node['code']}!")
        self._render_messages()

    def _update_step_chip(self) -> None:
        total = len(self.current_node.get("proof_step_guides", [])) if self.current_node else 0
        if total <= 0:
            self.btn_chip_step.config(text="🪜 Step 1")
        else:
            self.btn_chip_step.config(text=f"🪜 Step {self.focus_step_idx + 1}/{total}")

    def play_full_proof_chat(self) -> None:
        if not self.current_node:
            return
        if self.minimized:
            self.toggle_minimize()
        self.send_user_message("Walk me through the whole proof!")

    def discuss_proof_step(self, step_idx: int) -> None:
        """Called when the user clicks 'Discuss Step X in Corner Chat' from the Proof Steps tab."""
        if not self.current_node:
            return
        if self.minimized:
            self.toggle_minimize()
        self.send_user_message(f"Explain step {step_idx + 1}")

    def _ask_next_step(self) -> None:
        if not self.current_node:
            return
        self.send_user_message(f"Explain step {self.focus_step_idx + 1}")

    def _on_input_focus_in(self, _ev: tk.Event) -> None:
        if self._has_placeholder:
            self._has_placeholder = False
            self.input_var.set("")
            self.input_entry.config(fg=THEMES[self.theme_name]["text_primary"])

    def _on_input_focus_out(self, _ev: tk.Event) -> None:
        if not self.input_var.get().strip():
            self._has_placeholder = True
            self.input_var.set(self._placeholder)
            self.input_entry.config(fg=THEMES[self.theme_name]["text_muted"])

    def _on_send_input(self) -> None:
        if self._has_placeholder:
            return
        txt = self.input_var.get().strip()
        if not txt:
            return
        self.input_var.set("")
        self.send_user_message(txt)

    def send_user_message(self, user_text: str) -> None:
        if not self.current_node:
            return
        self._messages.append({"kind": "user", "text": user_text})
        turns, next_step = build_proof_chat_reply(self.current_node, self.node_map, user_text, self.focus_step_idx)
        prev_step = self.focus_step_idx
        self.focus_step_idx = next_step
        self._update_step_chip()

        for t in turns:
            self._messages.append({"kind": "turn", "turn": t})

        # Keep chat history tidy & snappy (last 18 items)
        if len(self._messages) > 18:
            self._messages = self._messages[-18:]

        self._render_messages()
        self.on_highlight_step(prev_step)

        if self.voice_enabled and turns:
            self.on_speak_turns(self.current_node["id"], turns, 0)
        elif turns:
            self.portrait.set_speaker(turns[-1]["speaker"], speaking=False)
            self.status_lbl.config(text=f"{turns[-1]['speaker']} replied (muted)")

    def _render_messages(self) -> None:
        for w in self.chat_inner.winfo_children():
            w.destroy()
        self._msg_widgets.clear()
        t = THEMES[self.theme_name]

        for msg in self._messages:
            if msg["kind"] == "user":
                row = tk.Frame(self.chat_inner, bg=t["bg_canvas"])
                row.pack(fill="x", padx=4, pady=3)
                lbl = tk.Label(
                    row,
                    text=msg["text"],
                    bg=t["thm_fill"],
                    fg=t["text_primary"],
                    highlightthickness=1,
                    highlightbackground=t["thm_stroke"],
                    font=scaled_font(8, self.font_scale, "bold"),
                    anchor="e",
                    justify="left",
                    padx=8,
                    pady=4,
                    wraplength=290,
                )
                lbl.pack(side="right")
                self._bind_wheel(row)
                self._bind_wheel(lbl)
                self._msg_widgets.append(row)
            else:
                turn = msg["turn"]
                spk_col = t[SPEAKER_COLOR_KEY.get(turn["accent_token"], "speaker_samir")]
                card = tk.Frame(self.chat_inner, bg=t["bg_elevated"], highlightthickness=1, highlightbackground=t["border_subtle"])
                card.pack(fill="x", padx=4, pady=3)
                tk.Frame(card, width=4, bg=spk_col).pack(side="left", fill="y")

                body = tk.Frame(card, bg=t["bg_elevated"], padx=8, pady=5)
                body.pack(side="left", fill="both", expand=True)

                hdr = tk.Frame(body, bg=t["bg_elevated"])
                hdr.pack(fill="x")
                tk.Label(hdr, text=turn["speaker"], bg=t["bg_elevated"], fg=spk_col, font=scaled_font(8, self.font_scale, "bold")).pack(side="left")

                # One-click replay button on every character line!
                tk.Button(
                    hdr,
                    text="🔊",
                    relief="flat",
                    bd=0,
                    cursor="hand2",
                    bg=t["bg_surface"],
                    fg=t["text_primary"],
                    font=scaled_font(7, self.font_scale, "bold"),
                    padx=5,
                    pady=0,
                    command=lambda tr=turn: self._replay_single(tr),
                ).pack(side="right")

                txt_lbl = tk.Label(
                    body,
                    text=turn["text"],
                    bg=t["bg_elevated"],
                    fg=t["text_primary"],
                    font=scaled_font(8, self.font_scale),
                    anchor="w",
                    justify="left",
                    wraplength=340,
                )
                txt_lbl.pack(fill="x", pady=(2, 0))

                for w in (card, body, hdr, txt_lbl):
                    self._bind_wheel(w)
                self._msg_widgets.append(card)

        self.chat_inner.update_idletasks()
        self.chat_canvas.configure(scrollregion=self.chat_canvas.bbox("all"))
        self.chat_canvas.yview_moveto(1.0)

    def _replay_single(self, turn: dict) -> None:
        if not self.current_node:
            return
        self.on_speak_turns(self.current_node["id"], [turn], 0)

    def on_speaker_started(self, speaker: str, status_msg: str) -> None:
        self.portrait.set_speaker(speaker, speaking=True)
        self.status_lbl.config(text=status_msg)

    def on_lip_sync_frame(self, amp: float, variant: int) -> None:
        self.portrait.update_lip_sync(amp, variant)

    def on_speaking_finished(self, status_msg: str = "Ready to chat!") -> None:
        self.portrait.stop_speaking()
        self.status_lbl.config(text=status_msg)
