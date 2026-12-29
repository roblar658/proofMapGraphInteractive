"""Clean LaTeX-to-Unicode mathematical formatter and inline rich-text parser for Tkinter."""

from __future__ import annotations

import re

_SUPERSCRIPTS = str.maketrans(
    "0123456789+-=()nijkmt",
    "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁼⁽⁾ⁿⁱʲᵏᵐᵗ",
)
_SUBSCRIPTS = str.maketrans(
    "0123456789+-=()aeoxhklmnpstij",
    "₀₁₂₃₄₅₆₇₈₉₊₋₌₍₎ₐₑₒₓₕₖₗₘₙₚₛₜᵢⱼ",
)

_SUP_CHARS = set("0123456789+-=()nijkmt")
_SUB_CHARS = set("0123456789+-=()aeoxhklmnpstij")

_BLACKBOARD = {
    "R": "ℝ",
    "Z": "ℤ",
    "N": "ℕ",
    "Q": "ℚ",
    "C": "ℂ",
    "E": "𝔼",
    "P": "ℙ",
    "F": "𝔽",
}

_VULGAR_FRACS = {
    ("1", "2"): "½",
    ("1", "3"): "⅓",
    ("2", "3"): "⅔",
    ("1", "4"): "¼",
    ("3", "4"): "¾",
    ("1", "8"): "⅛",
    ("3", "8"): "⅜",
    ("5", "8"): "⅝",
    ("7", "8"): "⅞",
}

_SYMBOLS: list[tuple[str, str]] = [
    (r"\not\preceq", "⋠"),
    (r"\not\subseteq", "⊈"),
    (r"\not\prec", "⊀"),
    (r"\not\le", "≰"),
    (r"\not\ge", "≱"),
    (r"\not\in", "∉"),
    (r"\not=", "≠"),
    (r"\not<", "≮"),
    (r"\not>", "≯"),
    (r"\leftrightarrow", "↔"),
    (r"\leftarrow", "←"),
    (r"\subseteq", "⊆"),
    (r"\setminus", "∖"),
    (r"\emptyset", "∅"),
    (r"\varepsilon", "ε"),
    (r"\implies", "⟹"),
    (r"\parallel", "∥"),
    (r"\preceq", "≼"),
    (r"\bigcup", "⋃"),
    (r"\approx", "≈"),
    (r"\mapsto", "↦"),
    (r"\subset", "⊂"),
    (r"\Lambda", "Λ"),
    (r"\rfloor", "⌋"),
    (r"\lfloor", "⌊"),
    (r"\lambda", "λ"),
    (r"\rceil", "⌉"),
    (r"\lceil", "⌈"),
    (r"\cdots", "⋯"),
    (r"\equiv", "≡"),
    (r"\infty", "∞"),
    (r"\notin", "∉"),
    (r"\sqcup", "⊔"),
    (r"\times", "×"),
    (r"\Delta", "Δ"),
    (r"\Gamma", "Γ"),
    (r"\Omega", "Ω"),
    (r"\Sigma", "Σ"),
    (r"\Theta", "Θ"),
    (r"\alpha", "α"),
    (r"\delta", "δ"),
    (r"\omega", "ω"),
    (r"\sigma", "σ"),
    (r"\theta", "θ"),
    (r"\right", ""),
    (r"\left", ""),
    (r"\beta", "β"),
    (r"\bmod", " mod "),
    (r"\cdot", "·"),
    (r"\dots", "…"),
    (r"\perp", "⊥"),
    (r"\prec", "≺"),
    (r"\prod", "∏"),
    (r"\cap", "∩"),
    (r"\cup", "∪"),
    (r"\ell", "ℓ"),
    (r"\iff", "⟺"),
    (r"\lim", "lim"),
    (r"\log", "log"),
    (r"\max", "max"),
    (r"\mid", "∣"),
    (r"\min", "min"),
    (r"\neq", "≠"),
    (r"\phi", "φ"),
    (r"\sim", "∼"),
    (r"\sum", "∑"),
    (r"\ge", "≥"),
    (r"\gg", "≫"),
    (r"\in", "∈"),
    (r"\le", "≤"),
    (r"\ll", "≪"),
    (r"\ln", "ln "),
    (r"\mu", "μ"),
    (r"\pi", "π"),
    (r"\to", "→"),
]


def _extract_brace_arg(s: str, start: int) -> tuple[str, int]:
    if start >= len(s) or s[start] != "{":
        return "", start
    depth = 0
    for i in range(start, len(s)):
        if s[i] == "{":
            depth += 1
        elif s[i] == "}":
            depth -= 1
            if depth == 0:
                return s[start + 1 : i], i + 1
    return s[start + 1 :], len(s)


def _replace_cmd_1arg(s: str, cmd: str, fn) -> str:
    idx = 0
    out = []
    n = len(cmd)
    while idx < len(s):
        pos = s.find(cmd, idx)
        if pos == -1:
            out.append(s[idx:])
            break
        after = pos + n
        if after < len(s) and s[after] == "{":
            out.append(s[idx:pos])
            arg, end_pos = _extract_brace_arg(s, after)
            out.append(fn(arg))
            idx = end_pos
        else:
            out.append(s[idx:after])
            idx = after
    return "".join(out)


def _replace_frac(s: str) -> str:
    # Handle shorthand \frac12 first
    s = re.sub(
        r"\\frac([0-9])([0-9])",
        lambda m: _VULGAR_FRACS.get((m.group(1), m.group(2)), f"{m.group(1)}/{m.group(2)}"),
        s,
    )
    idx = 0
    out = []
    cmd = r"\frac"
    while idx < len(s):
        pos = s.find(cmd, idx)
        if pos == -1:
            out.append(s[idx:])
            break
        after = pos + len(cmd)
        if after < len(s) and s[after] == "{":
            num, p2 = _extract_brace_arg(s, after)
            if p2 < len(s) and s[p2] == "{":
                den, p3 = _extract_brace_arg(s, p2)
                out.append(s[idx:pos])
                num_c = _format_math_inner(num).strip()
                den_c = _format_math_inner(den).strip()
                vulgar = _VULGAR_FRACS.get((num_c, den_c))
                if vulgar:
                    out.append(vulgar)
                else:
                    simple_num = len(num_c) <= 4 and not any(ch in num_c for ch in " +-")
                    simple_den = len(den_c) <= 4 and not any(ch in den_c for ch in " +-")
                    left = num_c if simple_num else f"({num_c})"
                    right = den_c if simple_den else f"({den_c})"
                    out.append(f" {left}/{right}")
                idx = p3
                continue
        out.append(s[idx:after])
        idx = after
    return "".join(out)


def _format_script(val: str, is_sup: bool) -> str:
    val = _format_math_inner(val).strip()
    if not val:
        return ""
    charset = _SUP_CHARS if is_sup else _SUB_CHARS
    table = _SUPERSCRIPTS if is_sup else _SUBSCRIPTS
    if all(ch in charset for ch in val):
        return val.translate(table)
    marker = "^" if is_sup else "_"
    if len(val) == 1:
        return f"{marker}{val}"
    return f"{marker}({val})"


def _replace_scripts(s: str) -> str:
    out = []
    i = 0
    n = len(s)
    while i < n:
        ch = s[i]
        if ch in ("^", "_") and i + 1 < n:
            is_sup = ch == "^"
            if s[i + 1] == "{":
                arg, end_pos = _extract_brace_arg(s, i + 1)
                out.append(_format_script(arg, is_sup))
                i = end_pos
                continue
            else:
                out.append(_format_script(s[i + 1], is_sup))
                i += 2
                continue
        out.append(ch)
        i += 1
    return "".join(out)


def _format_math_inner(expr: str) -> str:
    # Preserve literal braces \{ and \} across stripping
    s = expr.replace(r"\{", "\x01").replace(r"\}", "\x02")
    for _ in range(3):
        if r"\frac" in s:
            s = _replace_frac(s)
        s = _replace_cmd_1arg(s, r"\text", lambda a: a)
        s = _replace_cmd_1arg(s, r"\mathrm", lambda a: a)
        s = _replace_cmd_1arg(s, r"\mathbf", lambda a: a)
        s = _replace_cmd_1arg(s, r"\mathcal", lambda a: a)
        s = _replace_cmd_1arg(s, r"\mathbin", lambda a: f" {a} ")
        s = _replace_cmd_1arg(s, r"\mathbb", lambda a: _BLACKBOARD.get(a.strip(), a))
        s = _replace_cmd_1arg(s, r"\pmod", lambda a: f" (mod {_format_math_inner(a)})")
        s = _replace_cmd_1arg(s, r"\xrightarrow", lambda a: f" —[{_format_math_inner(a)}]→ ")
        s = _replace_cmd_1arg(s, r"\hat", lambda a: f"{a}\u0302" if len(a) == 1 else f"hat({a})")
        s = _replace_cmd_1arg(s, r"\bar", lambda a: f"{a}\u0304" if len(a) == 1 else f"bar({a})")
        s = _replace_cmd_1arg(
            s,
            r"\sqrt",
            lambda a: f"√{_format_math_inner(a)}" if len(a.strip()) <= 2 else f"√({_format_math_inner(a)})",
        )

    for cmd, repl in _SYMBOLS:
        s = re.sub(re.escape(cmd) + r"(?![A-Za-z])", repl, s)

    s = s.replace(r"\|", "‖").replace(r"\,", " ").replace(r"\;", " ").replace(r"\!", "")
    s = _replace_scripts(s)
    s = s.replace("{", "").replace("}", "")
    s = s.replace("\x01", "{").replace("\x02", "}")
    s = re.sub(r"ln\s+\(", "ln(", s)
    s = re.sub(r"\s+", " ", s)
    return s.strip()


def latex_to_unicode(text: str) -> str:
    """Convert inline $...$ and display $$...$$ LaTeX inside prose into crisp Unicode math."""
    if not text:
        return ""

    def _disp(m: re.Match) -> str:
        return f"\n  {_format_math_inner(m.group(1))}\n"

    s = re.sub(r"\$\$(.+?)\$\$", _disp, str(text), flags=re.DOTALL)

    def _inl(m: re.Match) -> str:
        return _format_math_inner(m.group(1))

    s = re.sub(r"\$([^$\n]+?)\$", _inl, s)
    return s.strip()


def parse_rich_segments(text: str) -> list[tuple[str, str]]:
    """Convert LaTeX to Unicode and split into [(tag, substring)] for tk.Text insertion."""
    clean = latex_to_unicode(text)
    pattern = re.compile(r"(`[^`]+`|\*\*[^*]+\*\*|\*[^*\n]+\*)")
    segments: list[tuple[str, str]] = []
    pos = 0
    for m in pattern.finditer(clean):
        if m.start() > pos:
            segments.append(("normal", clean[pos : m.start()]))
        tok = m.group(0)
        if tok.startswith("`"):
            segments.append(("code", tok[1:-1]))
        elif tok.startswith("**"):
            segments.append(("bold", tok[2:-2]))
        elif tok.startswith("*"):
            segments.append(("italic", tok[1:-1]))
        pos = m.end()
    if pos < len(clean):
        segments.append(("normal", clean[pos:]))
    return segments
