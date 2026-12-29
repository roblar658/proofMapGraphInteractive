"""Publication-grade LaTeX Math Renderer for Tkinter using matplotlib STIX mathtext + Pillow.

Renders $...$ and $$...$$ LaTeX spans directly via MathTextParser('agg') into crisp,
theme-colored, anti-aliased PhotoImage sprites (~3ms/expr, LRU-cached), with clean
Unicode fallback via math_format.latex_to_unicode.
"""

from __future__ import annotations

import re
import tkinter as tk
from functools import lru_cache

import matplotlib

matplotlib.use("Agg")

import numpy as np
from matplotlib import rcParams
from matplotlib.font_manager import FontProperties
from matplotlib.mathtext import MathTextParser
from PIL import Image, ImageTk

from math_format import _extract_brace_arg, _replace_cmd_1arg, latex_to_unicode

rcParams["mathtext.fontset"] = "stix"
rcParams["mathtext.default"] = "it"

_PARSER = MathTextParser("agg")


def _hex_to_rgb_tuple(hex_color: str) -> tuple[int, int, int]:
    h = hex_color.strip().lstrip("#")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def normalize_for_mathtext(expr: str) -> str:
    """Normalize standard LaTeX macros into matplotlib STIX mathtext syntax."""
    s = expr.strip()

    # Balanced-brace structural replacements
    for _ in range(3):
        s = _replace_cmd_1arg(s, r"\text", lambda a: rf"\mathrm{{{a}}}")
        s = _replace_cmd_1arg(s, r"\pmod", lambda a: rf"\;(\mathrm{{mod}}\;{a})")
        s = _replace_cmd_1arg(s, r"\xrightarrow", lambda a: rf"\;\longrightarrow^{{{a}}}\;")
        s = _replace_cmd_1arg(s, r"\mathbin", lambda a: rf"\,\mathrm{{{a.replace(chr(92) + '&', '&')}}}\,")

    # Shorthand \frac12 -> \frac{1}{2}
    s = re.sub(r"\\frac([0-9])([0-9])", r"\\frac{\1}{\2}", s)

    # Standard macro aliases expected by matplotlib mathtext
    s = re.sub(r"\\not\\preceq(?![A-Za-z])", lambda _m: r"\;\mathrm{⋠}\;", s)
    s = re.sub(r"\\not<", r"\\nless", s)
    s = re.sub(r"\\not>", r"\\ngtr", s)
    s = re.sub(r"\\le(?![A-Za-z])", r"\\leq", s)
    s = re.sub(r"\\ge(?![A-Za-z])", r"\\geq", s)
    s = re.sub(r"\\to(?![A-Za-z])", r"\\rightarrow", s)
    s = re.sub(r"\\dots(?![A-Za-z])", r"\\ldots", s)
    s = re.sub(r"\\implies(?![A-Za-z])", r"\\Rightarrow", s)
    s = re.sub(r"\\iff(?![A-Za-z])", r"\\Leftrightarrow", s)
    s = re.sub(r"\\bmod(?![A-Za-z])", r"\\,\\mathrm{mod}\\,", s)
    return s


@lru_cache(maxsize=2048)
def _render_pil_rgba(expr: str, fg_hex: str, bg_hex: str, fontsize: float, dpi: int, max_width: int) -> Image.Image | None:
    """Render normalized LaTeX string to an anti-aliased RGB PIL Image composited on bg_hex."""
    norm = normalize_for_mathtext(expr)
    try:
        prop = FontProperties(size=fontsize)
        parsed = _PARSER.parse(f"${norm}$", dpi=dpi, prop=prop)
        alpha = np.asarray(parsed.image, dtype=np.uint8)
    except Exception:
        return None

    h, w = alpha.shape
    if h == 0 or w == 0:
        return None

    # Trim excess blank margins while keeping comfortable 2px padding
    nz_y, nz_x = np.nonzero(alpha > 4)
    if len(nz_y) == 0:
        return None
    y0, y1 = max(0, int(nz_y.min()) - 2), min(h, int(nz_y.max()) + 3)
    x0, x1 = max(0, int(nz_x.min()) - 2), min(w, int(nz_x.max()) + 3)
    alpha = alpha[y0:y1, x0:x1]
    ah, aw = alpha.shape

    fr, fg_c, fb = _hex_to_rgb_tuple(fg_hex)
    br, bg_c, bb = _hex_to_rgb_tuple(bg_hex)
    a_f = (alpha.astype(np.float32) / 255.0)[..., None]

    fg_arr = np.array([fr, fg_c, fb], dtype=np.float32)
    bg_arr = np.array([br, bg_c, bb], dtype=np.float32)
    comp = np.clip(fg_arr * a_f + bg_arr * (1.0 - a_f), 0, 255).astype(np.uint8)

    img = Image.fromarray(comp, mode="RGB")
    if max_width > 60 and aw > max_width:
        ratio = max_width / float(aw)
        new_h = max(12, int(round(ah * ratio)))
        img = img.resize((max_width, new_h), Image.Resampling.LANCZOS)
    return img


class MathImageBank:
    """Keeps PhotoImage references alive per rendered container and caches across redraws."""

    def __init__(self) -> None:
        self._photo_cache: dict[tuple, ImageTk.PhotoImage] = {}

    def clear_if_large(self) -> None:
        if len(self._photo_cache) > 1800:
            self._photo_cache.clear()

    def get_photo(
        self,
        expr: str,
        fg_hex: str,
        bg_hex: str,
        fontsize: float,
        dpi: int = 118,
        max_width: int = 440,
    ) -> ImageTk.PhotoImage | None:
        # Bucket max_width to nearest 24px for high cache hit rate during resizing
        mw_bucket = max(120, (max_width // 24) * 24)
        key = (expr, fg_hex, bg_hex, round(fontsize, 1), dpi, mw_bucket)
        if key in self._photo_cache:
            return self._photo_cache[key]
        pil_img = _render_pil_rgba(expr, fg_hex, bg_hex, round(fontsize, 1), dpi, mw_bucket)
        if pil_img is None:
            return None
        photo = ImageTk.PhotoImage(pil_img)
        self._photo_cache[key] = photo
        return photo


_TOKEN_RE = re.compile(
    r"(\$\$.+?\$\$|\$[^$\n]+?\$|`[^`]+`|\*\*[^*]+\*\*|\*[^*\n]+\*)",
    re.DOTALL,
)


def insert_rich_math_text(
    txt: tk.Text,
    source: str,
    bank: MathImageBank,
    fg_hex: str,
    bg_hex: str,
    base_pt: int,
    font_scale: int,
    max_width: int,
) -> list[ImageTk.PhotoImage]:
    """Insert prose + bold/italic/code + crisp STIX TeX math sprites into a tk.Text widget."""
    kept_refs: list[ImageTk.PhotoImage] = []
    inline_fs = max(9.0, base_pt * (font_scale / 100.0) * 1.10)
    display_fs = max(10.5, base_pt * (font_scale / 100.0) * 1.24)
    pos = 0
    s = str(source or "")

    for m in _TOKEN_RE.finditer(s):
        if m.start() > pos:
            txt.insert("end", s[pos : m.start()], "normal")
        tok = m.group(0)
        if tok.startswith("$$") and tok.endswith("$$"):
            expr = tok[2:-2].strip()
            photo = bank.get_photo(expr, fg_hex, bg_hex, display_fs, dpi=124, max_width=max(200, max_width - 24))
            txt.insert("end", "\n  ", "normal")
            if photo is not None:
                txt.image_create("end", image=photo, align="center", padx=2, pady=4)
                kept_refs.append(photo)
            else:
                txt.insert("end", latex_to_unicode(tok), "bold")
            txt.insert("end", "\n", "normal")
        elif tok.startswith("$") and tok.endswith("$"):
            expr = tok[1:-1].strip()
            photo = bank.get_photo(expr, fg_hex, bg_hex, inline_fs, dpi=118, max_width=max(180, max_width - 18))
            if photo is not None:
                txt.image_create("end", image=photo, align="center", padx=1, pady=1)
                kept_refs.append(photo)
            else:
                txt.insert("end", latex_to_unicode(tok), "normal")
        elif tok.startswith("`"):
            txt.insert("end", tok[1:-1], "code")
        elif tok.startswith("**"):
            txt.insert("end", tok[2:-2], "bold")
        elif tok.startswith("*"):
            txt.insert("end", tok[1:-1], "italic")
        pos = m.end()

    if pos < len(s):
        txt.insert("end", s[pos:], "normal")

    return kept_refs
