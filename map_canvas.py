"""Native Tkinter Interactive Theorem, Lemma & Proof Map Canvas with Minimap & Legend."""

from __future__ import annotations

import math
import tkinter as tk
from typing import Callable

from themes import EDGE_META, KIND_META, THEMES, blend_hex, scaled_font

NODE_W = 248.0
NODE_H = 74.0


def _rounded_rect_points(x1: float, y1: float, x2: float, y2: float, r: float) -> list[float]:
    r = max(2.0, min(r, (x2 - x1) / 2.0, (y2 - y1) / 2.0))
    return [
        x1 + r, y1,
        x2 - r, y1,
        x2, y1,
        x2, y1 + r,
        x2, y2 - r,
        x2, y2,
        x2 - r, y2,
        x1 + r, y2,
        x1, y2,
        x1, y2 - r,
        x1, y1 + r,
        x1, y1,
    ]


def _cubic_bezier_points(
    sx: float, sy: float, cx1: float, cy1: float, cx2: float, cy2: float, tx: float, ty: float, steps: int = 16
) -> list[float]:
    pts: list[float] = []
    for i in range(steps + 1):
        t = i / steps
        mt = 1.0 - t
        x = mt**3 * sx + 3 * mt**2 * t * cx1 + 3 * mt * t**2 * cx2 + t**3 * tx
        y = mt**3 * sy + 3 * mt**2 * t * cy1 + 3 * mt * t**2 * cy2 + t**3 * ty
        pts.extend((x, y))
    return pts


def _wrap_lines(text: str, max_chars: int = 27) -> list[str]:
    words = str(text).split()
    lines: list[str] = []
    cur = ""
    for w in words:
        cand = f"{cur} {w}".strip()
        if len(cand) <= max_chars:
            cur = cand
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    if len(lines) > 2:
        lines[1] = lines[1][: max_chars - 1] + "…"
        return lines[:2]
    return lines


class TheoremMapCanvas(tk.Frame):
    """Interactive pan/zoom Tkinter canvas displaying 60 nodes, 91 edges, minimap, legend & tour HUD."""

    def __init__(
        self,
        parent: tk.Widget,
        graph: dict,
        on_select_node: Callable[[str, bool], None],
        on_tour_prev: Callable[[], None],
        on_tour_next: Callable[[], None],
        on_tour_close: Callable[[], None],
    ) -> None:
        super().__init__(parent)
        self.graph = graph
        self.node_map = {n["id"]: n for n in graph["nodes"]}
        self.on_select_node = on_select_node
        self.on_tour_prev = on_tour_prev
        self.on_tour_next = on_tour_next
        self.on_tour_close = on_tour_close

        self.theme_name = "dark"
        self.font_scale = 100
        self.layout_mode = "layered"
        self.selected_id = "M17-T1"
        self.dim_unrelated = True
        self.series_filter = "ALL"
        self.paper_filter = "ALL"
        self.kind_filter = {"theorem", "lemma", "corollary", "proof"}
        self.search_query = ""

        # World -> screen transform
        self.tx = 24.0
        self.ty = 24.0
        self.scale = 0.54
        self._dragging = False
        self._drag_x = 0.0
        self._drag_y = 0.0
        self._drag_tx = 0.0
        self._drag_ty = 0.0

        self.positions: dict[str, tuple[float, float]] = {}
        self._legend_open = True
        self._minimap_bounds = (0.0, 0.0, 2300.0, 1850.0)
        self._hover_node_id: str | None = None

        self._build_ui()

    def _build_ui(self) -> None:
        # Main Canvas
        self.canvas = tk.Canvas(self, highlightthickness=0, bd=0, cursor="fleur")
        self.canvas.pack(fill="both", expand=True)

        # Guided Tour Overlay Banner (hidden until tour active)
        self.tour_banner = tk.Frame(self, bd=0, highlightthickness=2)
        self.tour_left = tk.Frame(self.tour_banner)
        self.tour_left.pack(side="left", fill="x", expand=True, padx=12, pady=8)
        self.tour_head = tk.Frame(self.tour_left)
        self.tour_head.pack(fill="x")
        self.tour_title_lbl = tk.Label(self.tour_head, text="", anchor="w")
        self.tour_title_lbl.pack(side="left")
        self.tour_step_lbl = tk.Label(self.tour_head, text="", padx=8, pady=1)
        self.tour_step_lbl.pack(side="left", padx=(8, 0))
        self.tour_desc_lbl = tk.Label(self.tour_left, text="", anchor="w", justify="left", wraplength=540)
        self.tour_desc_lbl.pack(fill="x", pady=(3, 0))

        self.tour_btns = tk.Frame(self.tour_banner)
        self.tour_btns.pack(side="right", padx=10, pady=8)
        self.btn_tour_prev = tk.Button(self.tour_btns, text="← Prev", relief="flat", bd=0, cursor="hand2", padx=10, pady=4, command=self.on_tour_prev)
        self.btn_tour_prev.pack(side="left", padx=3)
        self.btn_tour_next = tk.Button(self.tour_btns, text="Next →", relief="flat", bd=0, cursor="hand2", padx=12, pady=4, command=self.on_tour_next)
        self.btn_tour_next.pack(side="left", padx=3)
        self.btn_tour_close = tk.Button(self.tour_btns, text="✕", relief="flat", bd=0, cursor="hand2", padx=8, pady=4, command=self.on_tour_close)
        self.btn_tour_close.pack(side="left", padx=(3, 0))

        # Floating Hover Tooltip inside stage
        self.tooltip_frame = tk.Frame(self, bd=0, highlightthickness=2, padx=10, pady=8)
        self.tooltip_title = tk.Label(self.tooltip_frame, text="", anchor="w", justify="left", wraplength=310)
        self.tooltip_title.pack(fill="x")
        self.tooltip_body = tk.Label(self.tooltip_frame, text="", anchor="w", justify="left", wraplength=310)
        self.tooltip_body.pack(fill="x", pady=(3, 0))

        # Upper-Right Map Navigation Controls (leaves bottom-right corner free for Cozy Proof Chat!)
        self.ctrl_frame = tk.Frame(self, bd=0)
        self.ctrl_frame.place(relx=1.0, rely=0.0, anchor="ne", x=-14, y=14)
        self.btn_zoom_in = self._make_ctrl_btn("+", self.zoom_in)
        self.btn_zoom_out = self._make_ctrl_btn("−", self.zoom_out)
        self.btn_fit = self._make_ctrl_btn("⊞", self.fit_to_view)
        self.btn_center = self._make_ctrl_btn("◎", lambda: self.center_on_node(self.selected_id, 0.90))
        self.btn_dim = self._make_ctrl_btn("◈", self.toggle_dim)

        # Bottom-Left HUD (Minimap + Legend)
        self.hud_left = tk.Frame(self, bd=0)
        self.hud_left.place(relx=0.0, rely=1.0, anchor="sw", x=14, y=-14)

        self.minimap_box = tk.Frame(self.hud_left, bd=0, highlightthickness=2, padx=4, pady=4)
        self.minimap_box.pack(side="left", anchor="s")
        self.minimap_canvas = tk.Canvas(self.minimap_box, width=164, height=118, highlightthickness=0, bd=0, cursor="hand2")
        self.minimap_canvas.pack()
        self.minimap_canvas.bind("<Button-1>", self._on_minimap_click)
        self.minimap_canvas.bind("<B1-Motion>", self._on_minimap_click)

        self.legend_card = tk.Frame(self.hud_left, bd=0, highlightthickness=2, padx=10, pady=7)
        self.legend_card.pack(side="left", anchor="s", padx=(10, 0))
        self.legend_toggle_btn = tk.Button(
            self.legend_card,
            text="▾ Legend (shapes & arrows)",
            relief="flat",
            bd=0,
            cursor="hand2",
            anchor="w",
            command=self._toggle_legend,
        )
        self.legend_toggle_btn.pack(fill="x")
        self.legend_body = tk.Frame(self.legend_card, bd=0)
        self.legend_body.pack(fill="x", pady=(4, 0))
        self.legend_canvas = tk.Canvas(self.legend_body, width=290, height=116, highlightthickness=0, bd=0)
        self.legend_canvas.pack()

        # Bind canvas interactions
        self.canvas.bind("<ButtonPress-1>", self._on_press)
        self.canvas.bind("<B1-Motion>", self._on_drag)
        self.canvas.bind("<ButtonRelease-1>", self._on_release)
        self.canvas.bind("<MouseWheel>", self._on_wheel)
        self.canvas.bind("<Button-4>", lambda e: self._zoom_at(e.x, e.y, 1.12))
        self.canvas.bind("<Button-5>", lambda e: self._zoom_at(e.x, e.y, 1 / 1.12))
        self.canvas.bind("<Configure>", lambda _e: self._update_minimap_viewport())

    def _make_ctrl_btn(self, text: str, cmd: Callable[[], None]) -> tk.Button:
        btn = tk.Button(
            self.ctrl_frame,
            text=text,
            width=3,
            relief="flat",
            bd=0,
            highlightthickness=2,
            cursor="hand2",
            command=cmd,
        )
        btn.pack(side="top", pady=3)
        return btn

    def _toggle_legend(self) -> None:
        self._legend_open = not self._legend_open
        if self._legend_open:
            self.legend_toggle_btn.config(text="▾ Legend (shapes & arrows)")
            self.legend_body.pack(fill="x", pady=(4, 0))
        else:
            self.legend_toggle_btn.config(text="▸ Legend (shapes & arrows)")
            self.legend_body.pack_forget()

    def apply_theme(self, theme_name: str, font_scale: int) -> None:
        self.theme_name = theme_name
        self.font_scale = font_scale
        t = THEMES[theme_name]

        self.config(bg=t["bg_canvas"])
        self.canvas.config(bg=t["bg_canvas"])
        self.ctrl_frame.config(bg=t["bg_canvas"])
        self.hud_left.config(bg=t["bg_canvas"])

        # Tour banner
        self.tour_banner.config(bg=t["bg_surface"], highlightbackground=t["lem_stroke"], highlightcolor=t["lem_stroke"])
        self.tour_left.config(bg=t["bg_surface"])
        self.tour_head.config(bg=t["bg_surface"])
        self.tour_btns.config(bg=t["bg_surface"])
        self.tour_title_lbl.config(bg=t["bg_surface"], fg=t["text_primary"], font=scaled_font(10, font_scale, "bold"))
        self.tour_step_lbl.config(bg=t["lem_badge_bg"], fg=t["lem_badge_fg"], font=scaled_font(8, font_scale, "bold"))
        self.tour_desc_lbl.config(bg=t["bg_surface"], fg=t["text_secondary"], font=scaled_font(9, font_scale))
        self.btn_tour_prev.config(bg=t["bg_elevated"], fg=t["text_primary"], activebackground=t["accent_primary"], activeforeground=t["accent_primary_fg"], font=scaled_font(9, font_scale, "bold"))
        self.btn_tour_next.config(bg=t["accent_primary"], fg=t["accent_primary_fg"], activebackground=t["accent_primary"], activeforeground=t["accent_primary_fg"], font=scaled_font(9, font_scale, "bold"))
        self.btn_tour_close.config(bg=t["bg_elevated"], fg=t["text_primary"], font=scaled_font(9, font_scale, "bold"))

        # Tooltip
        self.tooltip_frame.config(bg=t["bg_surface"], highlightbackground=t["accent_primary"], highlightcolor=t["accent_primary"])
        self.tooltip_title.config(bg=t["bg_surface"], fg=t["text_primary"], font=scaled_font(9, font_scale, "bold"))
        self.tooltip_body.config(bg=t["bg_surface"], fg=t["text_secondary"], font=scaled_font(9, font_scale))

        # Nav controls
        for btn in (self.btn_zoom_in, self.btn_zoom_out, self.btn_fit, self.btn_center):
            btn.config(
                bg=t["bg_surface"],
                fg=t["text_primary"],
                highlightbackground=t["border_strong"],
                activebackground=t["accent_primary"],
                activeforeground=t["accent_primary_fg"],
                font=scaled_font(11, font_scale, "bold"),
            )
        self._style_dim_btn()

        # Minimap & Legend
        self.minimap_box.config(bg=t["bg_surface"], highlightbackground=t["border_subtle"])
        self.minimap_canvas.config(bg=t["bg_canvas"])
        self.legend_card.config(bg=t["bg_surface"], highlightbackground=t["border_subtle"])
        self.legend_toggle_btn.config(bg=t["bg_surface"], fg=t["text_primary"], activebackground=t["bg_elevated"], activeforeground=t["text_primary"], font=scaled_font(9, font_scale, "bold"))
        self.legend_body.config(bg=t["bg_surface"])
        self.legend_canvas.config(bg=t["bg_surface"])
        self._draw_legend()
        self.render()

    def _style_dim_btn(self) -> None:
        t = THEMES[self.theme_name]
        if self.dim_unrelated:
            self.btn_dim.config(
                bg=t["accent_primary"],
                fg=t["accent_primary_fg"],
                highlightbackground=t["accent_primary"],
                font=scaled_font(11, self.font_scale, "bold"),
            )
        else:
            self.btn_dim.config(
                bg=t["bg_surface"],
                fg=t["text_primary"],
                highlightbackground=t["border_strong"],
                font=scaled_font(11, self.font_scale, "bold"),
            )

    def _draw_legend(self) -> None:
        c = self.legend_canvas
        c.delete("all")
        t = THEMES[self.theme_name]
        f_bold = ("Segoe UI", -11, "bold")
        f_reg = ("Segoe UI", -11)

        items = [
            ("theorem", "THM  Theorem", 10, 15),
            ("lemma", "LEM  Lemma", 150, 15),
            ("corollary", "COR  Corollary", 10, 37),
            ("proof", "PRF  Proof Pillar", 150, 37),
        ]
        for kind, lbl, x, y in items:
            col = t[f"{KIND_META[kind]['prefix']}_stroke"]
            if kind == "theorem":
                c.create_rectangle(x, y - 5, x + 12, y + 5, fill=col, outline=col)
            elif kind == "lemma":
                c.create_polygon(x + 3, y - 5, x + 9, y - 5, x + 12, y, x + 9, y + 5, x + 3, y + 5, x, y, fill=col, outline=col)
            elif kind == "corollary":
                c.create_oval(x, y - 5, x + 12, y + 5, fill=col, outline=col)
            else:
                c.create_rectangle(x, y - 5, x + 12, y + 5, fill=col, outline=t["text_primary"], width=1.5)
            c.create_text(x + 18, y, text=lbl, anchor="w", fill=t["text_secondary"], font=f_bold)

        c.create_line(6, 54, 284, 54, fill=t["border_subtle"])

        edges = [
            ("proves", 10, 70),
            ("depends_on", 150, 70),
            ("corollarizes", 10, 89),
            ("generalizes", 150, 89),
            ("contrasts", 10, 106),
        ]
        for etype, x, y in edges:
            meta = EDGE_META[etype]
            col = t[meta["color_key"]]
            kw = {"fill": col, "width": 2.4}
            if meta["dash"]:
                kw["dash"] = meta["dash"]
            c.create_line(x, y, x + 22, y, **kw)
            c.create_text(x + 28, y, text=meta["label"], anchor="w", fill=t["text_secondary"], font=f_reg)

    def set_tour_banner(self, tour: dict | None, step_idx: int = 0) -> None:
        if not tour:
            self.tour_banner.place_forget()
            self.ctrl_frame.place_configure(y=14)
            return
        total = len(tour["nodes"])
        self.tour_title_lbl.config(text=tour["title"])
        self.tour_step_lbl.config(text=f"Step {step_idx + 1} of {total}")
        self.tour_desc_lbl.config(text=tour["description"])
        self.btn_tour_prev.config(state="disabled" if step_idx == 0 else "normal")
        self.btn_tour_next.config(text="Done ✓" if step_idx == total - 1 else "Next →")
        self.tour_banner.place(relx=0.0, rely=0.0, relwidth=1.0, x=14, y=12, width=-28)
        self.tour_banner.lift()
        self.ctrl_frame.place_configure(y=96)

    def set_graph(self, graph: dict, selected_id: str) -> None:
        """Swap active domain graph (e.g., Entropy & Huffman <-> Fourier & FFT)."""
        self.graph = graph
        self.node_map = {n["id"]: n for n in graph["nodes"]}
        self.selected_id = selected_id
        self.series_filter = "ALL"
        self.paper_filter = "ALL"
        self.search_query = ""
        self.set_tour_banner(None)
        self._hide_tooltip()
        self.fit_to_view()

    def _compute_positions(self) -> None:
        pos: dict[str, tuple[float, float]] = {}
        nodes = self.graph["nodes"]

        if self.layout_mode == "layered":
            for n in nodes:
                pos[n["id"]] = (float(n["pos_layered"]["x"]), float(n["pos_layered"]["y"]))
        elif self.layout_mode == "swimlane":
            for n in nodes:
                pos[n["id"]] = (float(n["pos_swimlane"]["x"]), float(n["pos_swimlane"]["y"]))
        elif self.layout_mode == "ego":
            center = self.node_map.get(self.selected_id) or nodes[0]
            in_ids = list(dict.fromkeys(e["source"] for e in center["incoming"]))
            out_ids = list(dict.fromkeys(e["target"] for e in center["outgoing"]))
            in2_ids: list[str] = []
            seen_in = set(in_ids) | {center["id"]}
            for nid in in_ids:
                cn = self.node_map.get(nid)
                if not cn:
                    continue
                for e in cn["incoming"]:
                    if e["source"] not in seen_in and e["source"] not in in2_ids:
                        in2_ids.append(e["source"])

            cx, cy = 1050.0, 540.0
            pos[center["id"]] = (cx, cy)

            def _place_col(ids: list[str], xpos: float) -> None:
                if not ids:
                    return
                step = min(132.0, max(96.0, 860.0 / max(len(ids), 1)))
                start_y = cy - ((len(ids) - 1) * step) / 2.0
                for idx, nid in enumerate(ids):
                    pos[nid] = (xpos, start_y + idx * step)

            _place_col(in2_ids, 200.0)
            _place_col(in_ids, 610.0)
            _place_col(out_ids, 1490.0)

        self.positions = pos

    def _visible_ids(self) -> set[str]:
        if self.layout_mode == "ego":
            return set(self.positions.keys())
        vis: set[str] = set()
        for n in self.graph["nodes"]:
            if self.series_filter != "ALL" and n["series"] != self.series_filter:
                continue
            if self.paper_filter != "ALL" and n["paper"] != self.paper_filter:
                continue
            if n["kind"] not in self.kind_filter:
                continue
            vis.add(n["id"])
        return vis

    def _matches_search(self, n: dict) -> bool:
        q = self.search_query.strip().lower()
        if not q:
            return False
        hay = " ".join(
            str(n.get(k, ""))
            for k in ("id", "code", "paper", "paper_title", "title", "label_short", "plain_summary", "deep_explanation", "proof_method")
        ).lower()
        return q in hay

    def _neighbors(self, node_id: str) -> set[str]:
        n = self.node_map.get(node_id)
        out = {node_id}
        if not n:
            return out
        for e in n["incoming"]:
            out.add(e["source"])
        for e in n["outgoing"]:
            out.add(e["target"])
        return out

    def _w2s(self, wx: float, wy: float) -> tuple[float, float]:
        return wx * self.scale + self.tx, wy * self.scale + self.ty

    def render(self) -> None:
        self._compute_positions()
        c = self.canvas
        c.delete("all")
        t = THEMES[self.theme_name]
        s = self.scale

        visible = self._visible_ids()
        neighbors = self._neighbors(self.selected_id) if self.selected_id else set()
        has_search = bool(self.search_query.strip())
        search_hits = {n["id"] for n in self.graph["nodes"] if n["id"] in visible and self._matches_search(n)} if has_search else set()
        should_dim = (self.dim_unrelated and bool(self.selected_id) and self.layout_mode != "ego") or has_search

        # 1. Backdrop zones & column headers (negative Tk sizes = exact pixels, DPI-independent!)
        header_px = -max(8, int(round(14 * s)))
        zone_px = -max(8, int(round(13.5 * s)))
        sub_px = -max(7, int(round(11.5 * s)))

        if self.layout_mode == "layered":
            headers = [
                (190.0, "0 · PROOF PILLARS"),
                (630.0, "1 · FOUNDATIONS & EXISTENCE"),
                (1090.0, "2 · CORE THEOREMS"),
                (1550.0, "3 · STRUCTURE & EXTENSIONS"),
                (2010.0, "4 · ADAPTIVE & OPTIMAL"),
            ]
            for hx, htxt in headers:
                sx, sy = self._w2s(hx, 38.0)
                c.create_text(sx, sy, text=htxt, fill=t["text_secondary"], font=("Segoe UI", header_px, "bold"))

            bands = self.graph.get("layered_bands") or [
                {"x1": 470, "y1": 60, "x2": 2170, "y2": 795, "series": "Entropy", "label": "ENTROPY SERIES (7 IEEE Papers: E19, XE08, M18, XM06, XM07, V16, XH07)"},
                {"x1": 470, "y1": 812, "x2": 2170, "y2": 1782, "series": "Huffman", "label": "HUFFMAN SERIES (10 IEEE Papers: XE09, XE10, M01, M02, M03, M17, XM08, V02, V19, XH08)"},
                {"x1": 42, "y1": 60, "x2": 338, "y2": 1530, "series": "Proof", "label": ""},
            ]
            for b in bands:
                ser = b["series"].lower()
                bg_k = f"zone_{ser}_bg"
                bd_k = f"zone_{ser}_border"
                sx1, sy1 = self._w2s(b["x1"], b["y1"])
                sx2, sy2 = self._w2s(b["x2"], b["y2"])
                c.create_polygon(
                    _rounded_rect_points(sx1, sy1, sx2, sy2, 14 * s),
                    smooth=True,
                    fill=t[bg_k],
                    outline=t[bd_k],
                    width=max(1.2, 2.0 * s),
                )
                lbl = b.get("label", "")
                if lbl and abs(zone_px) >= 8:
                    lx, ly = self._w2s(b["x1"] + 22, b["y1"] + 24)
                    c.create_text(lx, ly, text=lbl, anchor="w", fill=t["text_primary"], font=("Segoe UI", zone_px, "bold"))

        elif self.layout_mode == "swimlane":
            for z in self.graph["paper_zones"]:
                if self.series_filter != "ALL" and z["series"] != self.series_filter:
                    continue
                if self.paper_filter != "ALL" and z["paper"] != self.paper_filter:
                    continue
                ser = z["series"].lower()
                bg_k = f"zone_{ser}_bg"
                bd_k = f"zone_{ser}_border"
                sx1, sy1 = self._w2s(z["x"], z["y"])
                sx2, sy2 = self._w2s(z["x"] + z["w"], z["y"] + z["h"])
                c.create_polygon(
                    _rounded_rect_points(sx1, sy1, sx2, sy2, 14 * s),
                    smooth=True,
                    fill=t[bg_k],
                    outline=t[bd_k],
                    width=max(1.2, 2.0 * s),
                )
                if abs(zone_px) >= 8:
                    max_chars = max(18, int((z["w"] * s - 95 * s) / max(4.5, abs(zone_px) * 0.56)))
                    title = z["title"] if len(z["title"]) <= max_chars else z["title"][: max_chars - 1] + "…"
                    lx, ly = self._w2s(z["x"] + 16, z["y"] + 22)
                    c.create_text(lx, ly, text=title, anchor="w", fill=t["text_primary"], font=("Segoe UI", zone_px, "bold"))
                    if s >= 0.42:
                        rx, ry = self._w2s(z["x"] + z["w"] - 16, z["y"] + 22)
                        c.create_text(rx, ry, text=f"{z['series']} · {z['difficulty']}", anchor="e", fill=t["text_muted"], font=("Segoe UI", sub_px, "bold"))

        elif self.layout_mode == "ego":
            cols = [
                (200.0, "2-HOP FOUNDATIONS"),
                (610.0, "PROOF PILLARS & PREREQUISITES"),
                (1050.0, "SELECTED RESULT"),
                (1490.0, "CONSEQUENCES & EXTENSIONS"),
            ]
            for hx, htxt in cols:
                sx, sy = self._w2s(hx, 68.0)
                c.create_text(sx, sy, text=htxt, fill=t["text_secondary"], font=("Segoe UI", header_px, "bold"))

        # 2. Edges
        ego_label_pills: list[tuple[float, float, str]] = []
        for e in self.graph["edges"]:
            src, dst = e["source"], e["target"]
            if src not in visible or dst not in visible:
                continue
            p1 = self.positions.get(src)
            p2 = self.positions.get(dst)
            if not p1 or not p2:
                continue

            is_direct = src == self.selected_id or dst == self.selected_id
            is_search_edge = has_search and (src in search_hits or dst in search_hits)
            dimmed = should_dim and not is_direct and not is_search_edge

            dx = p2[0] - p1[0]
            dy = p2[1] - p1[1]
            sx_w, sy_w = p1
            tx_w, ty_w = p2
            if abs(dx) >= abs(dy) * 0.7:
                sgn = 1.0 if dx >= 0 else -1.0
                sx_w = p1[0] + sgn * (NODE_W / 2.0)
                tx_w = p2[0] - sgn * (NODE_W / 2.0 + 4.0)
            else:
                sgn = 1.0 if dy >= 0 else -1.0
                sy_w = p1[1] + sgn * (NODE_H / 2.0)
                ty_w = p2[1] - sgn * (NODE_H / 2.0 + 4.0)

            cx1_w = sx_w + (tx_w - sx_w) * 0.45
            cx2_w = sx_w + (tx_w - sx_w) * 0.55
            sx, sy = self._w2s(sx_w, sy_w)
            cx1, cy1 = self._w2s(cx1_w, sy_w)
            cx2, cy2 = self._w2s(cx2_w, ty_w)
            tx, ty = self._w2s(tx_w, ty_w)

            pts = _cubic_bezier_points(sx, sy, cx1, cy1, cx2, cy2, tx, ty, steps=14)
            meta = EDGE_META[e["type"]]
            base_col = t[meta["color_key"]]
            color = blend_hex(base_col, t["bg_canvas"], 0.14) if dimmed else (base_col if is_direct else blend_hex(base_col, t["bg_canvas"], 0.65))
            width = max(1.0, (3.4 if is_direct else 1.8) * s)
            kw: dict = {
                "fill": color,
                "width": width,
                "arrow": tk.LAST,
                "arrowshape": (max(5, 8 * s), max(6, 10 * s), max(3, 4 * s)),
            }
            if meta["dash"]:
                kw["dash"] = tuple(max(2, int(round(d * s))) for d in meta["dash"])
            c.create_line(*pts, **kw)

            if is_direct and self.layout_mode == "ego":
                ego_label_pills.append(((sx + tx) / 2.0, (sy + ty) / 2.0, meta["label"]))

        # Edge relationship pills in Proof Focus mode (pixel-exact fonts)
        pill_px = max(8, int(round(11 * s)))
        for mx, my, lbl in ego_label_pills:
            bw = max(52, len(lbl) * pill_px * 0.56 + 14)
            bh = max(16, pill_px + 8)
            c.create_rectangle(mx - bw / 2, my - bh / 2, mx + bw / 2, my + bh / 2, fill=t["bg_surface"], outline=t["border_strong"], width=1.2)
            c.create_text(mx, my, text=lbl, fill=t["text_primary"], font=("Segoe UI", -pill_px, "bold"))

        # 3. Nodes (draw dimmed first, active/selected on top)
        ordered_nodes = []
        for n in self.graph["nodes"]:
            nid = n["id"]
            if nid not in visible or nid not in self.positions:
                continue
            is_sel = nid == self.selected_id
            is_hit = nid in search_hits
            is_nb = nid in neighbors
            dimmed = (has_search and not is_hit and not is_sel) or (not has_search and should_dim and not is_nb)
            prio = 2 if is_sel else (1 if not dimmed else 0)
            ordered_nodes.append((prio, n, is_sel, is_hit, dimmed))
        ordered_nodes.sort(key=lambda item: item[0])

        badge_px = -max(6, int(round(10 * s)))
        code_px = -max(6, int(round(10.5 * s)))
        title_px = -max(6, int(round(12 * s)))

        for _prio, n, is_sel, is_hit, dimmed in ordered_nodes:
            nid = n["id"]
            wx, wy = self.positions[nid]
            cx, cy = self._w2s(wx, wy)
            hw = (NODE_W * s) / 2.0
            hh = (NODE_H * s) / 2.0
            x1, y1, x2, y2 = cx - hw, cy - hh, cx + hw, cy + hh

            kind = n["kind"]
            pref = KIND_META[kind]["prefix"]
            alpha = 0.22 if dimmed else 1.0
            fill_c = blend_hex(t[f"{pref}_fill"], t["bg_canvas"], alpha)
            stroke_c = t["focus_ring"] if (is_sel or is_hit) else blend_hex(t[f"{pref}_stroke"], t["bg_canvas"], alpha)
            border_w = (4.2 if is_sel else (3.6 if is_hit else (2.8 if self.theme_name == "aaa" else 2.1))) * max(0.75, s)

            tag = f"node::{nid}"
            tags = ("node", tag)

            # Distinct geometric silhouette per result kind
            if kind == "lemma":
                ch = 16.0 * s
                pts = [x1 + ch, y1, x2 - ch, y1, x2, cy, x2 - ch, y2, x1 + ch, y2, x1, cy]
                c.create_polygon(*pts, fill=fill_c, outline=stroke_c, width=border_w, tags=tags)
            elif kind == "corollary":
                pts = _rounded_rect_points(x1, y1, x2, y2, 28.0 * s)
                c.create_polygon(*pts, smooth=True, fill=fill_c, outline=stroke_c, width=border_w, tags=tags)
            elif kind == "proof":
                c.create_rectangle(x1, y1, x2, y2, fill=fill_c, outline=stroke_c, width=border_w, tags=tags)
                pad = 5.0 * s
                c.create_rectangle(
                    x1 + pad, y1 + pad, x2 - pad, y2 - pad,
                    fill="",
                    outline=blend_hex(t["prf_stroke"], t["bg_canvas"], 0.45 if not dimmed else 0.14),
                    dash=(4, 3),
                    width=max(1.0, 1.2 * s),
                    tags=tags,
                )
            else:
                pts = _rounded_rect_points(x1, y1, x2, y2, 12.0 * s)
                c.create_polygon(*pts, smooth=True, fill=fill_c, outline=stroke_c, width=border_w, tags=tags)

            # Render internal labels strictly inside the node card using exact pixel fonts
            if s >= 0.28:
                badge_txt = KIND_META[kind]["badge"]
                bx1 = x1 + 15 * s
                by1 = y1 + 8 * s
                bw = (len(badge_txt) * 7.4 + 12) * s
                bh = 18 * s
                b_bg = blend_hex(t[f"{pref}_badge_bg"], t["bg_canvas"], alpha)
                b_fg = blend_hex(t[f"{pref}_badge_fg"], t["bg_canvas"], alpha)
                c.create_rectangle(bx1, by1, bx1 + bw, by1 + bh, fill=b_bg, outline="", tags=tags)
                c.create_text(bx1 + bw / 2, by1 + bh / 2, text=badge_txt, fill=b_fg, font=("Segoe UI", badge_px, "bold"), tags=tags)

                code_fg = blend_hex(t["text_secondary"], t["bg_canvas"], alpha)
                c.create_text(bx1 + bw + 6 * s, by1 + bh / 2, text=n["code"], anchor="w", fill=code_fg, font=("Segoe UI", code_px, "bold"), tags=tags)

                if s >= 0.48:
                    c.create_text(x2 - 15 * s, by1 + bh / 2, text="🔊", anchor="e", fill=code_fg, font=("Segoe UI", code_px), tags=tags)

                title_fg = blend_hex(t["text_primary"], t["bg_canvas"], alpha)
                lines = _wrap_lines(n["label_short"], 29)
                for idx_l, line in enumerate(lines):
                    c.create_text(
                        x1 + 15 * s,
                        y1 + (42 + idx_l * 15.5) * s,
                        text=line,
                        anchor="w",
                        fill=title_fg,
                        font=("Segoe UI", title_px, "bold"),
                        tags=tags,
                    )

            c.tag_bind(tag, "<ButtonPress-1>", lambda _ev, node_id=nid: self._on_node_click(node_id))
            c.tag_bind(tag, "<Enter>", lambda ev, node_id=nid: self._show_tooltip(node_id, ev))
            c.tag_bind(tag, "<Motion>", lambda ev, node_id=nid: self._move_tooltip(ev))
            c.tag_bind(tag, "<Leave>", lambda _ev: self._hide_tooltip())

        self._render_minimap()

    def _on_node_click(self, node_id: str) -> None:
        self._dragging = False
        self.on_select_node(node_id, False)

    def _show_tooltip(self, node_id: str, ev: tk.Event) -> None:
        n = self.node_map.get(node_id)
        if not n:
            return
        self._hover_node_id = node_id
        self.tooltip_title.config(text=f"{n['code']} · {n['title']}")
        self.tooltip_body.config(text=n["plain_summary"])
        self._move_tooltip(ev)
        self.tooltip_frame.lift()

    def _move_tooltip(self, ev: tk.Event) -> None:
        if not self._hover_node_id:
            return
        w = max(self.winfo_width(), 400)
        h = max(self.winfo_height(), 300)
        x = ev.x + 18
        y = ev.y + 18
        if x + 340 > w:
            x = max(8, ev.x - 345)
        if y + 125 > h:
            y = max(8, ev.y - 120)
        self.tooltip_frame.place(x=x, y=y)

    def _hide_tooltip(self) -> None:
        self._hover_node_id = None
        self.tooltip_frame.place_forget()

    def _render_minimap(self) -> None:
        mc = self.minimap_canvas
        mc.delete("all")
        t = THEMES[self.theme_name]
        if not self.positions:
            return

        xs = [p[0] for p in self.positions.values()]
        ys = [p[1] for p in self.positions.values()]
        min_x = min(xs) - 200
        max_x = max(xs) + 220
        min_y = min(ys) - 120
        max_y = max(ys) + 140
        span_x = max(100.0, max_x - min_x)
        span_y = max(100.0, max_y - min_y)
        self._minimap_bounds = (min_x, min_y, span_x, span_y)

        mw = 164.0
        mh = 118.0
        sc = min((mw - 8) / span_x, (mh - 8) / span_y)
        ox = (mw - span_x * sc) / 2.0
        oy = (mh - span_y * sc) / 2.0
        self._mini_transform = (min_x, min_y, sc, ox, oy)

        for nid, (wx, wy) in self.positions.items():
            n = self.node_map.get(nid)
            if not n:
                continue
            pref = KIND_META[n["kind"]]["prefix"]
            col = t["focus_ring"] if nid == self.selected_id else t[f"{pref}_stroke"]
            mx = ox + (wx - min_x) * sc
            my = oy + (wy - min_y) * sc
            rw = max(4.0, (NODE_W * sc) / 2.0)
            rh = max(2.2, (NODE_H * sc) / 2.0)
            mc.create_rectangle(mx - rw, my - rh, mx + rw, my + rh, fill=col, outline="")

        self._update_minimap_viewport()

    def _update_minimap_viewport(self) -> None:
        if not hasattr(self, "_mini_transform"):
            return
        mc = self.minimap_canvas
        mc.delete("viewport_rect")
        t = THEMES[self.theme_name]
        min_x, min_y, sc, ox, oy = self._mini_transform
        cw = max(self.canvas.winfo_width(), 200)
        ch = max(self.canvas.winfo_height(), 200)
        wx1 = -self.tx / self.scale
        wy1 = -self.ty / self.scale
        wx2 = (cw - self.tx) / self.scale
        wy2 = (ch - self.ty) / self.scale

        mx1 = ox + (wx1 - min_x) * sc
        my1 = oy + (wy1 - min_y) * sc
        mx2 = ox + (wx2 - min_x) * sc
        my2 = oy + (wy2 - min_y) * sc
        mc.create_rectangle(mx1, my1, mx2, my2, outline=t["accent_primary"], width=2, tags="viewport_rect")

    def _on_minimap_click(self, ev: tk.Event) -> None:
        if not hasattr(self, "_mini_transform"):
            return
        min_x, min_y, sc, ox, oy = self._mini_transform
        wx = min_x + (ev.x - ox) / sc
        wy = min_y + (ev.y - oy) / sc
        cw = max(self.canvas.winfo_width(), 200)
        ch = max(self.canvas.winfo_height(), 200)
        self.tx = cw / 2.0 - wx * self.scale
        self.ty = ch / 2.0 - wy * self.scale
        self.render()

    def _on_press(self, ev: tk.Event) -> None:
        hit = self.canvas.find_withtag("current")
        if hit and "node" in self.canvas.gettags(hit[0]):
            return
        self._dragging = True
        self._drag_x = ev.x
        self._drag_y = ev.y
        self._drag_tx = self.tx
        self._drag_ty = self.ty

    def _on_drag(self, ev: tk.Event) -> None:
        if not self._dragging:
            return
        self.tx = self._drag_tx + (ev.x - self._drag_x)
        self.ty = self._drag_ty + (ev.y - self._drag_y)
        self.render()

    def _on_release(self, _ev: tk.Event) -> None:
        self._dragging = False

    def _on_wheel(self, ev: tk.Event) -> None:
        factor = 1.12 if ev.delta > 0 else 1.0 / 1.12
        self._zoom_at(ev.x, ev.y, factor)

    def _zoom_at(self, mx: float, my: float, factor: float) -> None:
        next_s = max(0.20, min(2.0, self.scale * factor))
        self.tx = mx - ((mx - self.tx) / self.scale) * next_s
        self.ty = my - ((my - self.ty) / self.scale) * next_s
        self.scale = next_s
        self.render()

    def zoom_in(self) -> None:
        cw = max(self.canvas.winfo_width(), 300)
        ch = max(self.canvas.winfo_height(), 300)
        self._zoom_at(cw / 2.0, ch / 2.0, 1.2)

    def zoom_out(self) -> None:
        cw = max(self.canvas.winfo_width(), 300)
        ch = max(self.canvas.winfo_height(), 300)
        self._zoom_at(cw / 2.0, ch / 2.0, 1.0 / 1.2)

    def toggle_dim(self) -> None:
        self.dim_unrelated = not self.dim_unrelated
        self._style_dim_btn()
        self.render()

    def fit_to_view(self) -> None:
        self._compute_positions()
        visible = self._visible_ids()
        pts = [self.positions[nid] for nid in visible if nid in self.positions]
        if not pts:
            return
        min_x = min(p[0] for p in pts) - NODE_W / 2.0 - 55.0
        max_x = max(p[0] for p in pts) + NODE_W / 2.0 + 55.0
        min_y = min(p[1] for p in pts) - NODE_H / 2.0 - 75.0
        max_y = max(p[1] for p in pts) + NODE_H / 2.0 + 75.0

        cw = max(self.canvas.winfo_width(), 640)
        ch = max(self.canvas.winfo_height(), 480)
        sx = cw / max(100.0, max_x - min_x)
        sy = ch / max(100.0, max_y - min_y)
        self.scale = min(1.06, max(0.24, min(sx, sy) * 0.93))
        self.tx = (cw - (max_x + min_x) * self.scale) / 2.0
        self.ty = (ch - (max_y + min_y) * self.scale) / 2.0
        self.render()

    def center_on_node(self, node_id: str, target_scale: float | None = None) -> None:
        self._compute_positions()
        p = self.positions.get(node_id)
        if not p:
            return
        cw = max(self.canvas.winfo_width(), 640)
        ch = max(self.canvas.winfo_height(), 480)
        if target_scale is not None:
            self.scale = target_scale
        else:
            self.scale = max(self.scale, 0.78)
        self.tx = cw / 2.0 - p[0] * self.scale
        self.ty = ch / 2.0 - p[1] * self.scale
        self.render()
