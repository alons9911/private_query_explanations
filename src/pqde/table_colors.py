"""Cell colours for the quality tables (user, 2026-11-29): one smooth diverging scale, red (0) - light grey (0.5) - green
(1), the colour depending on the position alone, so that equal positions get equal colours. Green replaced blue at the
advisor's request (2026-11-30), with about the same lightness as the blue it replaced.

* value mode: the position is the value itself, clipped to [0, 1];
* relative mode: the position is the ratio to PEEQ in the same row and metric on a log scale, 1/4 -> 0, equal -> 0.5,
  4x -> 1, so that twice as high and half as high are equally far from grey.
"""
import math

RED, MID, GREEN = (0xEC, 0x46, 0x47), (0xF2, 0xF2, 0xF2), (0x4C, 0xAF, 0x50)


def color(t: float) -> str:
    """Hex colour (no '#') of the position t in [0, 1] on the red-grey-green scale, linear in each half."""
    t = min(max(t, 0.0), 1.0)
    a, b, u = (RED, MID, t / 0.5) if t <= 0.5 else (MID, GREEN, (t - 0.5) / 0.5)
    return "".join(f"{round(p + (q - p) * u):02X}" for p, q in zip(a, b))


def value_pos(x: float) -> float:
    """The position of a cell is its value as printed (two decimals), so that equal printed values get equal colours."""
    return round(x, 2)


def relative_pos(x: float, ref: float) -> float:
    x, ref = round(x, 2), round(ref, 2)  # as printed, for the same reason
    if ref <= 0:
        return 0.5
    r = max(x / ref, 1e-9)
    return 0.5 + math.log2(r) / 4


def cell(s: str, t: float) -> str:
    return r"\cellcolor[HTML]{" + color(t) + "}" + s


def colour_bar(mode: str, macro_sys: str = r"\sys{}") -> str:
    """A 21-swatch bar under a table: 0 ... 1, or 1/4x ... 4x of PEEQ."""
    sw = r"\cellcolor[HTML]{%s}\rule{0pt}{1.6ex}\hspace{0.9em}"
    cells = " & ".join(sw % color(i / 20) for i in range(21))
    if mode == "value":
        return (r"{\scriptsize\setlength{\tabcolsep}{0pt}\begin{tabular}{l" + "c" * 21 + r"l}$0$\,~ & " + cells
                + r" & ~\,$1$\end{tabular}}")
    labels = {0: r"$\frac14\times$", 5: r"$\frac12\times$", 10: r"$=$\," + macro_sys, 15: r"$2\times$", 20: r"$4\times$"}
    row2 = " & ".join((r"\multicolumn{1}{c}{" + labels[k] + "}") if k in labels else "" for k in range(21))
    return r"{\scriptsize\setlength{\tabcolsep}{0pt}\begin{tabular}{" + "c" * 21 + "}" + cells + r"\\" + row2 + r"\end{tabular}}"
