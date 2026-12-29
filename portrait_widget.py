"""Warcraft 3–style Animated Talking Character Portrait Widget for Tkinter.

Renders crisp 3x supersampled cozy illustrated character portraits with Pillow:
- 4 distinct everyday characters (Claire Bennett, Samir Patel, Hannah Brooks, Owen Morales)
- 5 unmistakable Warcraft 3 lip-sync mouth shapes driven live by real audio amplitude
- Natural eye blinking, subtle speaking head-bob, raised eyebrows, ornate portrait frame,
  and live audio-level indicator bars along the bottom bevel.
"""

from __future__ import annotations

import math
import random
import tkinter as tk

from PIL import Image, ImageDraw, ImageTk

from themes import THEMES, scaled_font

# Character visual designs (warm, cozy, friendly everyday portraits)
CHARACTER_STYLES: dict[str, dict] = {
    "Claire Bennett": {
        "short": "Claire",
        "skin": "#f4c7a5",
        "skin_shadow": "#d89f7b",
        "cheek": "#ec8c82",
        "hair": "#5c3422",
        "hair_hi": "#7c4b34",
        "hair_style": "shoulder",
        "sweater": "#1f7a8c",
        "sweater_collar": "#e8f1f5",
        "glasses": True,
        "beard": False,
        "bg_top": "#1b334b",
        "bg_bot": "#0e1d2d",
        "accent_key": "speaker_claire",
    },
    "Samir Patel": {
        "short": "Samir",
        "skin": "#c98b5b",
        "skin_shadow": "#a5693d",
        "cheek": "#b86b52",
        "hair": "#201a18",
        "hair_hi": "#3b312d",
        "hair_style": "wavy_short",
        "sweater": "#c27818",
        "sweater_collar": "#f6ecd8",
        "glasses": False,
        "beard": False,
        "bg_top": "#3a2a14",
        "bg_bot": "#1c150a",
        "accent_key": "speaker_samir",
    },
    "Hannah Brooks": {
        "short": "Hannah",
        "skin": "#f8d3b8",
        "skin_shadow": "#dba988",
        "cheek": "#ef968d",
        "hair": "#8b3622",
        "hair_hi": "#b24c33",
        "hair_style": "bob",
        "sweater": "#1e7c5a",
        "sweater_collar": "#d9f5e9",
        "glasses": False,
        "beard": False,
        "bg_top": "#13382b",
        "bg_bot": "#0a1f18",
        "accent_key": "speaker_hannah",
    },
    "Owen Morales": {
        "short": "Owen",
        "skin": "#dfb08b",
        "skin_shadow": "#bc8964",
        "cheek": "#cf8674",
        "hair": "#4b4a52",
        "hair_hi": "#7f808c",
        "hair_style": "tousled",
        "sweater": "#8c3563",
        "sweater_collar": "#f5dce9",
        "glasses": False,
        "beard": True,
        "bg_top": "#38182a",
        "bg_bot": "#1d0c16",
        "accent_key": "speaker_owen",
    },
}

MOUTH_STATES = ("closed", "smile", "small", "wide", "round")


def _hex_rgb(h: str) -> tuple[int, int, int]:
    h = h.lstrip("#")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def _lerp_rgb(c1: tuple[int, int, int], c2: tuple[int, int, int], t: float) -> tuple[int, int, int]:
    return (
        int(c1[0] + (c2[0] - c1[0]) * t),
        int(c1[1] + (c2[1] - c1[1]) * t),
        int(c1[2] + (c2[2] - c1[2]) * t),
    )


def render_character_frame(
    speaker: str,
    mouth: str,
    blink: bool,
    bob_px: int,
    speaking: bool,
    size: int = 112,
    border_hex: str = "#38bdf8",
    frame_bg: str = "#0f172a",
) -> Image.Image:
    """Draw a 3x supersampled cozy Warcraft 3–inspired bust portrait and downsample cleanly."""
    spec = CHARACTER_STYLES.get(speaker, CHARACTER_STYLES["Samir Patel"])
    scale = 3
    S = size * scale
    img = Image.new("RGBA", (S, S), (0, 0, 0, 255))
    draw = ImageDraw.Draw(img)

    # 1. Warm radial/vertical cozy backdrop gradient
    bg_t = _hex_rgb(spec["bg_top"])
    bg_b = _hex_rgb(spec["bg_bot"])
    for y in range(S):
        col = _lerp_rgb(bg_t, bg_b, y / max(1, S - 1))
        draw.line([(0, y), (S, y)], fill=col)

    # Subtle warm studio backlight halo behind head
    halo_col = _lerp_rgb(bg_t, (255, 240, 210), 0.24 if speaking else 0.14)
    draw.ellipse([S * 0.16, S * 0.12, S * 0.84, S * 0.78], fill=halo_col)

    dy = bob_px * scale
    cx = S * 0.50

    # 2. Back hair layer (for longer hairstyles)
    if spec["hair_style"] == "shoulder":
        draw.rounded_rectangle([S * 0.20, S * 0.22 + dy, S * 0.80, S * 0.84 + dy], radius=S * 0.22, fill=spec["hair"])
    elif spec["hair_style"] == "bob":
        draw.rounded_rectangle([S * 0.21, S * 0.20 + dy, S * 0.79, S * 0.68 + dy], radius=S * 0.22, fill=spec["hair"])

    # 3. Cozy sweater shoulders & collar
    draw.ellipse([S * 0.10, S * 0.72 + dy * 0.4, S * 0.90, S * 1.18 + dy * 0.4], fill=spec["sweater"])
    # Sweater knit V-collar accent
    draw.polygon(
        [
            (cx - S * 0.13, S * 0.74 + dy * 0.4),
            (cx + S * 0.13, S * 0.74 + dy * 0.4),
            (cx, S * 0.91 + dy * 0.4),
        ],
        fill=spec["sweater_collar"],
    )

    # Neck
    draw.rounded_rectangle(
        [cx - S * 0.085, S * 0.62 + dy * 0.7, cx + S * 0.085, S * 0.80 + dy * 0.5],
        radius=S * 0.04,
        fill=spec["skin_shadow"],
    )

    # 4. Ears
    ear_y1, ear_y2 = S * 0.41 + dy, S * 0.54 + dy
    draw.ellipse([S * 0.22, ear_y1, S * 0.30, ear_y2], fill=spec["skin_shadow"])
    draw.ellipse([S * 0.70, ear_y1, S * 0.78, ear_y2], fill=spec["skin_shadow"])

    # 5. Face / Head oval
    hx1, hy1, hx2, hy2 = S * 0.255, S * 0.185 + dy, S * 0.745, S * 0.725 + dy
    draw.ellipse([hx1, hy1, hx2, hy2], fill=spec["skin"])

    # Soft warm rosy cheeks
    cheek_r = S * 0.055
    for side in (-1, 1):
        ch_x = cx + side * S * 0.145
        ch_y = S * 0.525 + dy
        draw.ellipse([ch_x - cheek_r, ch_y - cheek_r * 0.7, ch_x + cheek_r, ch_y + cheek_r * 0.7], fill=spec["cheek"])

    # Cozy beard for Owen
    if spec["beard"]:
        draw.pieslice([hx1 + S * 0.01, S * 0.42 + dy, hx2 - S * 0.01, hy2 + S * 0.015], start=12, end=168, fill=spec["hair"])
        # Keep clear skin patch around mouth so mouth animation pops super clearly!
        draw.ellipse([cx - S * 0.115, S * 0.535 + dy, cx + S * 0.115, S * 0.685 + dy], fill=spec["skin"])

    # 6. Hair top / bangs
    if spec["hair_style"] == "shoulder":
        draw.pieslice([S * 0.22, S * 0.11 + dy, S * 0.78, S * 0.48 + dy], start=175, end=365, fill=spec["hair"])
        draw.pieslice([S * 0.24, S * 0.15 + dy, S * 0.62, S * 0.36 + dy], start=185, end=345, fill=spec["hair_hi"])
    elif spec["hair_style"] == "bob":
        draw.pieslice([S * 0.22, S * 0.11 + dy, S * 0.78, S * 0.47 + dy], start=175, end=365, fill=spec["hair"])
        draw.chord([S * 0.24, S * 0.14 + dy, S * 0.74, S * 0.33 + dy], start=180, end=360, fill=spec["hair_hi"])
    elif spec["hair_style"] == "wavy_short":
        draw.pieslice([S * 0.23, S * 0.11 + dy, S * 0.77, S * 0.46 + dy], start=180, end=360, fill=spec["hair"])
        draw.ellipse([S * 0.27, S * 0.12 + dy, S * 0.54, S * 0.28 + dy], fill=spec["hair"])
        draw.ellipse([S * 0.45, S * 0.11 + dy, S * 0.73, S * 0.27 + dy], fill=spec["hair_hi"])
    else:  # tousled
        draw.pieslice([S * 0.23, S * 0.11 + dy, S * 0.77, S * 0.46 + dy], start=180, end=360, fill=spec["hair"])
        draw.ellipse([S * 0.29, S * 0.12 + dy, S * 0.66, S * 0.26 + dy], fill=spec["hair_hi"])

    # 7. Expressive Eyebrows (lift slightly on wide/round talking frames!)
    brow_lift = -S * 0.014 if mouth in ("wide", "round") else 0
    brow_y = S * 0.375 + dy + brow_lift
    brow_w = max(2, int(S * 0.020))
    for side in (-1, 1):
        bx1 = cx + side * S * 0.055
        bx2 = cx + side * S * 0.155
        lx, rx = min(bx1, bx2), max(bx1, bx2)
        draw.arc([lx, brow_y - S * 0.02, rx, brow_y + S * 0.04], start=200, end=340, fill=spec["hair"], width=brow_w)

    # 8. Eyes (open with sparkle OR cozy curved blink)
    eye_y = S * 0.44 + dy
    for side in (-1, 1):
        ex = cx + side * S * 0.105
        if blink:
            draw.arc(
                [ex - S * 0.042, eye_y - S * 0.015, ex + S * 0.042, eye_y + S * 0.032],
                start=15,
                end=165,
                fill="#1f1a18",
                width=max(2, int(S * 0.018)),
            )
        else:
            # Sclera
            draw.ellipse([ex - S * 0.044, eye_y - S * 0.032, ex + S * 0.044, eye_y + S * 0.032], fill="#ffffff")
            # Warm dark iris + pupil
            draw.ellipse([ex - S * 0.025, eye_y - S * 0.025, ex + S * 0.025, eye_y + S * 0.025], fill="#241c19")
            # Crisp catchlight sparkle
            draw.ellipse([ex - S * 0.014, eye_y - S * 0.016, ex - S * 0.002, eye_y - S * 0.004], fill="#ffffff")

    # Cozy round glasses for Claire
    if spec["glasses"]:
        gw = max(2, int(S * 0.014))
        for side in (-1, 1):
            ex = cx + side * S * 0.105
            draw.ellipse([ex - S * 0.064, eye_y - S * 0.052, ex + S * 0.064, eye_y + S * 0.052], outline="#2c2520", width=gw)
        draw.line([(cx - S * 0.041, eye_y), (cx + S * 0.041, eye_y)], fill="#2c2520", width=gw)

    # 9. Gentle Nose
    draw.arc(
        [cx - S * 0.026, S * 0.475 + dy, cx + S * 0.026, S * 0.545 + dy],
        start=25,
        end=155,
        fill=spec["skin_shadow"],
        width=max(2, int(S * 0.014)),
    )

    # 10. UNMISTAKABLE WARCRAFT 3–STYLE ANIMATED MOUTH (5 distinct shapes!)
    my = S * 0.605 + dy
    lip_col = "#7e2d32"
    mouth_dark = "#3b1116"
    tongue_col = "#d6646a"
    teeth_col = "#fffaf4"
    lw = max(2, int(S * 0.018))

    if mouth == "closed":
        # Warm relaxed smile line
        draw.arc([cx - S * 0.075, my - S * 0.032, cx + S * 0.075, my + S * 0.028], start=18, end=162, fill=lip_col, width=lw)
    elif mouth == "smile":
        # Bright toothy friendly grin
        draw.chord([cx - S * 0.088, my - S * 0.035, cx + S * 0.088, my + S * 0.052], start=5, end=175, fill=teeth_col, outline=lip_col, width=lw)
    elif mouth == "small":
        # Half-open conversational syllable
        draw.ellipse([cx - S * 0.068, my - S * 0.024, cx + S * 0.068, my + S * 0.038], fill=mouth_dark, outline=lip_col, width=lw)
        draw.rectangle([cx - S * 0.044, my - S * 0.018, cx + S * 0.044, my - S * 0.002], fill=teeth_col)
    elif mouth == "wide":
        # Big clear open vowel (Warcraft 3 talking peak!)
        draw.ellipse([cx - S * 0.090, my - S * 0.032, cx + S * 0.090, my + S * 0.068], fill=mouth_dark, outline=lip_col, width=lw)
        # Upper teeth bar
        draw.chord([cx - S * 0.074, my - S * 0.036, cx + S * 0.074, my + S * 0.008], start=180, end=360, fill=teeth_col)
        # Visible cozy tongue
        draw.ellipse([cx - S * 0.050, my + S * 0.022, cx + S * 0.050, my + S * 0.062], fill=tongue_col)
    else:  # "round" ("O" / "oo" vowel shape!)
        draw.ellipse([cx - S * 0.056, my - S * 0.028, cx + S * 0.056, my + S * 0.058], fill=mouth_dark, outline=lip_col, width=lw)
        draw.ellipse([cx - S * 0.030, my + S * 0.018, cx + S * 0.030, my + S * 0.050], fill=tongue_col)

    # 11. Warcraft 3–inspired Portrait Bevel Frame (inner shadow + bright border + corner rivets)
    bw = max(6, int(S * 0.034))
    draw.rectangle([0, 0, S - 1, S - 1], outline=frame_bg, width=bw)
    glow_w = max(5, int(S * (0.030 if speaking else 0.018)))
    draw.rectangle([bw // 2, bw // 2, S - 1 - bw // 2, S - 1 - bw // 2], outline=border_hex, width=glow_w)
    # Four cozy brass/accent corner studs
    r_stud = S * 0.026
    for sx in (bw * 1.15, S - bw * 1.15):
        for sy in (bw * 1.15, S - bw * 1.15):
            draw.ellipse([sx - r_stud, sy - r_stud, sx + r_stud, sy + r_stud], fill=border_hex, outline=frame_bg, width=2)

    return img.resize((size, size), Image.Resampling.LANCZOS)


class WarcraftPortraitWidget(tk.Frame):
    """Animated Warcraft 3–style talking character portrait driven by live audio amplitude."""

    def __init__(self, parent: tk.Widget, size: int = 112) -> None:
        super().__init__(parent, bd=0)
        self.size = size
        self.theme_name = "dark"
        self.font_scale = 100
        self.speaker = "Samir Patel"
        self._speaking = False
        self._mouth = "closed"
        self._blink = False
        self._bob = 0
        self._amp = 0.0
        self._tick = 0
        self._next_blink_tick = random.randint(45, 90)
        self._frame_cache: dict[tuple, ImageTk.PhotoImage] = {}
        self._current_photo: ImageTk.PhotoImage | None = None

        self.canvas = tk.Canvas(self, width=size, height=size, highlightthickness=0, bd=0)
        self.canvas.pack()
        self._img_item = self.canvas.create_image(0, 0, anchor="nw")

        # 5-bar tiny audio meter along bottom edge of portrait
        self._meter_bars: list[int] = []
        bar_w = 8
        gap = 4
        total_w = 5 * bar_w + 4 * gap
        start_x = (size - total_w) / 2.0
        for i in range(5):
            x1 = start_x + i * (bar_w + gap)
            bar_id = self.canvas.create_rectangle(x1, size - 8, x1 + bar_w, size - 8, fill="#38bdf8", outline="")
            self._meter_bars.append(bar_id)

        self.name_lbl = tk.Label(self, text="Samir", anchor="center", pady=2)
        self.name_lbl.pack(fill="x")

        self._render_current()
        self._animate_loop()

    def apply_theme(self, theme_name: str, font_scale: int) -> None:
        self.theme_name = theme_name
        self.font_scale = font_scale
        self._frame_cache.clear()
        t = THEMES[theme_name]
        self.config(bg=t["bg_surface"])
        self.canvas.config(bg=t["bg_surface"])
        self.name_lbl.config(
            bg=t["bg_elevated"],
            fg=t["text_primary"],
            font=scaled_font(8, font_scale, "bold"),
        )
        self._render_current()

    def set_speaker(self, speaker: str, speaking: bool = False) -> None:
        if speaker not in CHARACTER_STYLES:
            speaker = "Samir Patel"
        self.speaker = speaker
        self._speaking = speaking
        if not speaking:
            self._mouth = "closed"
            self._amp = 0.0
            self._bob = 0
        self.name_lbl.config(text=CHARACTER_STYLES[speaker]["short"])
        self._render_current()

    def update_lip_sync(self, amp: float, variant: int = 0) -> None:
        """Receive live 28-30 FPS amplitude from NativeAudioPlayer to drive Warcraft 3 mouth."""
        self._speaking = True
        self._amp = max(0.0, min(1.0, float(amp)))
        if self._amp < 0.07:
            self._mouth = "closed"
        elif self._amp < 0.22:
            self._mouth = "smile" if (variant % 4 == 0) else "small"
        elif self._amp < 0.50:
            self._mouth = "round" if (variant % 3 == 0) else "small"
        else:
            self._mouth = "round" if (variant % 4 == 1) else "wide"
        self._bob = -2 if self._amp > 0.28 else (1 if self._amp > 0.12 else 0)
        self._render_current()

    def stop_speaking(self) -> None:
        self._speaking = False
        self._mouth = "closed"
        self._amp = 0.0
        self._bob = 0
        self._render_current()

    def _get_border_color(self) -> str:
        t = THEMES[self.theme_name]
        if self._speaking:
            return t["focus_ring"]
        acc_key = CHARACTER_STYLES[self.speaker]["accent_key"]
        return t[acc_key]

    def _render_current(self) -> None:
        t = THEMES[self.theme_name]
        border_hex = self._get_border_color()
        key = (self.speaker, self._mouth, self._blink, self._bob, self._speaking, self.theme_name)
        photo = self._frame_cache.get(key)
        if photo is None:
            if len(self._frame_cache) > 220:
                self._frame_cache.clear()
            pil = render_character_frame(
                speaker=self.speaker,
                mouth=self._mouth,
                blink=self._blink,
                bob_px=self._bob,
                speaking=self._speaking,
                size=self.size,
                border_hex=border_hex,
                frame_bg=t["bg_surface"],
            )
            photo = ImageTk.PhotoImage(pil)
            self._frame_cache[key] = photo
        self._current_photo = photo
        self.canvas.itemconfigure(self._img_item, image=photo)

        # Update tiny equalizer bars at bottom edge
        base_y = self.size - 7
        bar_col = t["focus_ring"] if self._speaking else t["border_subtle"]
        weights = (0.55, 0.90, 1.0, 0.85, 0.50)
        for i, bar_id in enumerate(self._meter_bars):
            coords = self.canvas.coords(bar_id)
            if not coords:
                continue
            x1, _, x2, _ = coords
            if self._speaking and self._amp > 0.05:
                wiggle = 0.72 + 0.28 * math.sin(self._tick * 0.65 + i * 1.3)
                h = max(3.0, min(14.0, self._amp * 15.0 * weights[i] * wiggle))
                self.canvas.coords(bar_id, x1, base_y - h, x2, base_y)
                self.canvas.itemconfigure(bar_id, fill=bar_col)
            else:
                self.canvas.coords(bar_id, x1, base_y, x2, base_y)

    def _animate_loop(self) -> None:
        if not self.winfo_exists():
            return
        self._tick += 1
        dirty = False
        if self._tick == self._next_blink_tick:
            self._blink = True
            dirty = True
        elif self._tick == self._next_blink_tick + 3:
            self._blink = False
            self._next_blink_tick = self._tick + random.randint(55, 110)
            dirty = True
        elif not self._speaking and self._tick % 24 == 0:
            # Gentle idle breathing bob
            self._bob = 1 if self._bob == 0 else 0
            dirty = True

        if dirty:
            self._render_current()

        self.after(55, self._animate_loop)
