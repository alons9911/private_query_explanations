r"""Unwrap \added{X} -> X in LaTeX files, outside comments only. Nothing else changes.
Usage: python -I unadd.py ROOT  (ROOT holds main.tex; follows \input from main.tex, skips macros.tex)."""
import re, sys
from pathlib import Path

root = Path(sys.argv[1])

def strip_comment_mask(s):
    """Per character: True if inside a comment (from an unescaped % to the end of the line)."""
    mask = [False] * len(s); i = 0; inc = False
    while i < len(s):
        c = s[i]
        if inc:
            mask[i] = True
            if c == "\n": inc = False; mask[i] = False
        elif c == "\\":
            i += 2; continue
        elif c == "%":
            inc = True; mask[i] = True
        i += 1
    return mask

def inputs(path, seen):
    s = path.read_text(); m = strip_comment_mask(s)
    for mo in re.finditer(r"\\input\{([^}]+)\}", s):
        if m[mo.start()]: continue
        name = mo.group(1); q = root / (name if name.endswith(".tex") else name + ".tex")
        if q.exists() and q not in seen:
            seen.append(q); inputs(q, seen)
    return seen

def unwrap(s):
    out, i, n = [], 0, 0
    m = strip_comment_mask(s)
    while True:
        mo = re.compile(r"\\added\s*\{").search(s, i)
        while mo and m[mo.start()]:
            mo = re.compile(r"\\added\s*\{").search(s, mo.end())
        if not mo:
            out.append(s[i:]); break
        # find the matching close brace, skipping comments and escaped braces
        depth, j = 1, mo.end()
        while depth:
            c = s[j]
            if m[j]: j += 1; continue
            if c == "\\": j += 2; continue
            if c == "{": depth += 1
            elif c == "}": depth -= 1
            j += 1
        close = j - 1
        out.append(s[i:mo.start()]); out.append(unwrap(s[mo.end():close])); i = close + 1; n += 1
    return "".join(out) if isinstance(out, list) else out

files = inputs(root / "main.tex", [])
total = 0
for f in files:
    if f.name == "macros.tex": continue
    s = f.read_text(); t = unwrap(s)
    k = len(re.findall(r"\\added\s*\{", s)) - len(re.findall(r"\\added\s*\{", t))
    if t != s:
        f.write_text(t); total += k
        left = sum(1 for mo in re.finditer(r"\\added", t) if not strip_comment_mask(t)[mo.start()])
        print(f"{f.relative_to(root)}: {k} removed, {left} left outside comments")
print("total removed:", total)
