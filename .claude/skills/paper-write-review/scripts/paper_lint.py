#!/usr/bin/env python3
"""Mechanical checks for a LaTeX paper, as leads for a reviewer (never as final findings).

Usage:
    python paper_lint.py path/to/main.tex [--pdf path/to/main.pdf] [--comment-macros ag,yuval,alon]
                         [--long-sentence 45] [--numbers-per-paragraph 8]

Reports, in Markdown:
  * references to undefined labels, and labels that are never referenced;
  * figures and tables whose first reference comes out of numbering order, or that are never cited;
  * change markup (\\added, \\deleted, \\replaced) inside captions or tables;
  * co-author comment macros that are active (would print), and commented-out ones without "addressed";
  * "panel (a)"-style references that could be subfigure references;
  * style leads: overstatement words, "X, not Y" constructions, change-log wording,
    long sentences, paragraphs dense with numbers;
  * the abstract's word count;
  * with --pdf: page count and the page on which the references start (needs pdftotext).

It follows \\input and \\include, ignores comments for everything except the comment-macro check,
and reads both branches of \\if...\\else...\\fi, so a reference in either branch counts.
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
from collections import OrderedDict

REF_CMDS = r"(?:ref|cref|Cref|autoref|eqref|subref|pageref|nameref|vref|labelcref)"
OVERSTATEMENT = [
    "always", "never", "clearly", "obviously", "significantly", "dramatically", "drastically",
    "indispensable", "completely", "entirely", "perfectly", "vastly", "huge", "massive",
    "tremendous", "remarkably", "extremely", "undoubtedly", "fundamentally", "groundbreaking",
    "revolutionary", "state-of-the-art", "nothing", "far better", "by far",
]
CHANGELOG = [r"\bnow\b", r"\bpreviously\b", r"\bearlier (?:version|draft)s?\b", r"\bno longer\b",
             r"\bnew version\b", r"\bwe changed\b", r"\bupdated\b"]
FLOAT_ENVS = ("figure", "figure*", "table", "table*", "algorithm", "algorithm*")


def strip_comment(line):
    """Remove a LaTeX comment (an unescaped %) from one line."""
    out = []
    i = 0
    while i < len(line):
        c = line[i]
        if c == "\\" and i + 1 < len(line):
            out.append(line[i:i + 2])
            i += 2
            continue
        if c == "%":
            break
        out.append(c)
        i += 1
    return "".join(out)


def switch_values(path):
    """Truth values of \\newif switches set in the main file (\\Xtrue / \\Xfalse, last one wins)."""
    vals = {}
    with open(path, encoding="utf-8", errors="replace") as f:
        for raw in f:
            code = strip_comment(raw)
            for m in re.finditer(r"\\newif\s*\\if([A-Za-z]+)", code):
                vals.setdefault(m.group(1), False)  # a new switch starts false
            for m in re.finditer(r"\\([A-Za-z]+)(true|false)\b", code):
                vals[m.group(1)] = m.group(2) == "true"
    return vals


def load(path, seen=None):
    """Return a list of (file, lineno, raw_line), following \\input/\\include (uncommented only).

    An \\input inside the inactive branch of a switch set in the main file (for instance
    \\ifrevisionletter with \\revisionletterfalse) is not followed; the text of both branches is kept.
    """
    seen = seen or set()
    path = os.path.normpath(path)
    if path in seen or not os.path.exists(path):
        return []
    seen.add(path)
    root = os.path.dirname(os.path.abspath(load.main)) if hasattr(load, "main") else os.path.dirname(path)
    switches = getattr(load, "switches", {})
    stack = []  # one entry per open \\if: True if the current branch is active
    lines = []
    with open(path, encoding="utf-8", errors="replace") as f:
        for no, raw in enumerate(f, 1):
            raw = raw.rstrip("\n")
            lines.append((path, no, raw))
            code = strip_comment(raw)
            for tok in re.finditer(r"(?<!\\newif)\\(if([A-Za-z]+)|else|fi)\b", code):
                if tok.group(2) in ("thenelse",):
                    continue
                if tok.group(2) is not None:
                    if tok.group(2) in ("x", "num", "dim", "case", "cat", "vmode", "hmode", "mmode", "inner", "void", "eof", "defined", "csname"):
                        stack.append(True)
                    else:
                        stack.append(switches.get(tok.group(2), True))
                elif tok.group(1) == "else" and stack:
                    stack[-1] = not stack[-1]
                elif tok.group(1) == "fi" and stack:
                    stack.pop()
            if not all(stack):
                continue
            for m in re.finditer(r"\\(?:input|include|subfile)\{([^}]+)\}", code):
                name = m.group(1).strip()
                cand = os.path.join(root, name)
                if not cand.endswith(".tex"):
                    cand += ".tex"
                lines.extend(load(cand, seen))
    return lines


def brace_span(text, start):
    """Given text[start] == '{', return the index just past the matching '}'."""
    depth = 0
    for j in range(start, len(text)):
        if text[j] == "{" and (j == 0 or text[j - 1] != "\\"):
            depth += 1
        elif text[j] == "}" and (j == 0 or text[j - 1] != "\\"):
            depth -= 1
            if depth == 0:
                return j + 1
    return len(text)


def plain_words(s):
    s = re.sub(r"\$[^$]*\$", " X ", s)
    s = re.sub(r"\\(?:cite|ref|cref|Cref|label|eqref|autoref)\*?(\[[^]]*\])?\{[^}]*\}", " ", s)
    s = re.sub(r"\\[a-zA-Z@]+\*?", " ", s)
    s = re.sub(r"[{}~\\]", " ", s)
    return [w for w in s.split() if re.search(r"[A-Za-z0-9]", w)]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("main")
    ap.add_argument("--pdf")
    ap.add_argument("--comment-macros", default="ag,yuval,alon,julia,todo,TODO")
    ap.add_argument("--long-sentence", type=int, default=45)
    ap.add_argument("--numbers-per-paragraph", type=int, default=8)
    a = ap.parse_args()
    load.main = a.main
    load.switches = switch_values(a.main)
    lines = load(a.main)
    if not lines:
        sys.exit(f"cannot read {a.main}")

    # A single uncommented text with a map from character offset to (file, line).
    text_parts, offsets, pos = [], [], 0
    for f, no, raw in lines:
        s = strip_comment(raw) + "\n"
        text_parts.append(s)
        offsets.append((pos, f, no))
        pos += len(s)
    text = "".join(text_parts)
    starts = [o[0] for o in offsets]

    def where(i):
        import bisect
        k = bisect.bisect_right(starts, i) - 1
        f, no = offsets[k][1], offsets[k][2]
        return f"{os.path.relpath(f)}:{no}"

    out = []
    p = out.append
    p(f"# Paper lint: {a.main}\n")
    p("Leads for a reviewer. Verify each one before reporting it.\n")

    # Appendix boundary.
    m = re.search(r"\\appendix\b", text)
    appendix_at = m.start() if m else len(text)

    # Floats: spans, kind, labels, numbering order.
    floats = []
    for env in FLOAT_ENVS:
        for m in re.finditer(r"\\begin\{" + re.escape(env) + r"\}", text):
            end = text.find(r"\end{" + env + "}", m.end())
            end = len(text) if end < 0 else end
            body = text[m.start():end]
            labels = re.findall(r"\\label\{([^}]+)\}", body)
            kind = env.rstrip("*")
            floats.append({"kind": kind, "start": m.start(), "end": end, "labels": labels,
                           "appendix": m.start() >= appendix_at})
    floats.sort(key=lambda d: d["start"])
    in_float = lambda i: any(fl["start"] <= i < fl["end"] for fl in floats)

    labels = OrderedDict()
    for m in re.finditer(r"\\label\{([^}]+)\}", text):
        labels.setdefault(m.group(1), m.start())
    refs = []
    for m in re.finditer(r"\\" + REF_CMDS + r"\*?\{([^}]+)\}", text):
        for key in m.group(1).split(","):
            refs.append((key.strip(), m.start()))
    referenced = {k for k, _ in refs}

    undefined = sorted({k for k, _ in refs if k not in labels})
    p("## Labels and references\n")
    if undefined:
        p("- **References to undefined labels:** " + ", ".join(f"`{k}`" for k in undefined))
    float_cited = {lab for fl in floats if any(l in referenced for l in fl["labels"]) for lab in fl["labels"]}
    unused = [k for k in labels if k not in referenced and k not in float_cited
              and not k.startswith(("sec:", "subsec:", "app:", "eq:", "line:", "alg-line"))]
    if unused:
        p("- **Labels never referenced** (figures, tables, theorems...): " + ", ".join(f"`{k}` ({where(labels[k])})" for k in unused))
    if not undefined and not unused:
        p("- No undefined references; every float or theorem label is referenced.")
    p("")

    # First-reference order per float kind (body and appendix separately).
    p("## Floats: order of first reference\n")
    any_issue = False
    for kind in ("figure", "table", "algorithm"):
        for part in (False, True):
            fl = [d for d in floats if d["kind"] == kind and d["appendix"] == part]
            if not fl:
                continue
            firsts = []
            for d in fl:
                cites = [i for k, i in refs if k in d["labels"] and not (d["start"] <= i < d["end"])]
                firsts.append(min(cites) if cites else None)
            name = f"{kind}s ({'appendix' if part else 'body'})"
            never = [d for d, f in zip(fl, firsts) if f is None and d["labels"]]
            for d in never:
                any_issue = True
                p(f"- {name}: `{d['labels'][-1]}` ({where(d['start'])}) is never cited outside itself.")
            seq = [(f, d) for f, d in zip(firsts, fl) if f is not None]
            for (f1, d1), (f2, d2) in zip(seq, seq[1:]):
                if f2 < f1:
                    any_issue = True
                    p(f"- {name}: `{d2['labels'][-1]}` is numbered after `{d1['labels'][-1]}` but first cited before it "
                      f"({where(f2)} vs {where(f1)}). Move the float, not the reference.")
    if not any_issue:
        p("- Every float is cited, in numbering order.")
    p("")

    # Change markup inside captions and tables.
    p("## Change markup in captions or tables\n")
    found = False
    for m in re.finditer(r"\\caption\*?\{", text):
        end = brace_span(text, m.end() - 1)
        if re.search(r"\\(?:added|deleted|replaced)\{", text[m.start():end]):
            found = True
            p(f"- `\\added`/`\\deleted` inside a caption at {where(m.start())}.")
    for m in re.finditer(r"\\begin\{(tabular\*?|tabularx|longtable)\}", text):
        end = text.find(r"\end{" + m.group(1) + "}", m.end())
        if end > 0 and re.search(r"\\(?:added|deleted|replaced)\{", text[m.start():end]):
            found = True
            p(f"- `\\added`/`\\deleted` inside a table at {where(m.start())}.")
    if not found:
        p("- None.")
    p("")

    # Co-author comment macros.
    p("## Co-author comments\n")
    macros = [x for x in a.comment_macros.split(",") if x]
    mac_re = re.compile(r"\\(" + "|".join(map(re.escape, macros)) + r")\{")
    active, silent = [], []
    for f, no, raw in lines:
        code = strip_comment(raw)
        for mm in mac_re.finditer(code):
            if re.search(r"\\(?:re)?newcommand\{?\\" + mm.group(1), code):
                continue
            active.append((f, no, raw.strip()))
        comment = raw[len(code):]
        if comment and mac_re.search(comment) and "addressed" not in comment.lower() and "newcommand" not in comment:
            silent.append((f, no, raw.strip()))
    if active:
        p("- **Active (print in the PDF unless disabled):**")
        for f, no, s in active:
            p(f"  - {os.path.relpath(f)}:{no}: {s[:220]}")
    if silent:
        p("- **Commented out without an 'addressed' note** (confirm they were resolved, not dropped):")
        for f, no, s in silent:
            p(f"  - {os.path.relpath(f)}:{no}: {s[:220]}")
    if not active and not silent:
        p("- None.")
    p("")

    # Paragraph-level style leads, body text only (skip floats and math environments).
    p("## Style leads\n")
    body_end = text.find(r"\end{document}")
    body_end = len(text) if body_end < 0 else body_end
    doc_start = text.find(r"\begin{document}")
    doc_start = 0 if doc_start < 0 else doc_start
    paras = []
    cur, cur_start = [], None
    idx = doc_start
    for chunk in re.split(r"(\n\s*\n)", text[doc_start:body_end]):
        if re.fullmatch(r"\n\s*\n", chunk or ""):
            if cur:
                paras.append((cur_start, "".join(cur)))
            cur, cur_start = [], None
        else:
            if cur_start is None:
                cur_start = idx
            cur.append(chunk)
        idx += len(chunk)
    if cur:
        paras.append((cur_start, "".join(cur)))

    over, notyl, chlog, longs, dense, panels = [], [], [], [], [], []
    for start, ptxt in paras:
        if in_float(start) or re.match(r"\s*\\(begin\{(equation|align|algorithmic)|section|subsection|label)", ptxt):
            continue
        flat = re.sub(r"\s+", " ", ptxt)
        low = flat.lower()
        for w in OVERSTATEMENT:
            if re.search(r"\b" + re.escape(w) + r"\b", low):
                over.append((where(start), w, flat))
        for mm in re.finditer(r",\s+not\s+(?:the\s+|a\s+|an\s+|by\s+|in\s+)?[A-Za-z\\]+", flat):
            notyl.append((where(start), flat[max(0, mm.start() - 60):mm.end() + 20]))
        for pat in CHANGELOG:
            for mm in re.finditer(pat, low):
                chlog.append((where(start), flat[max(0, mm.start() - 50):mm.end() + 30]))
        for mm in re.finditer(r"\bpanels?[~ ]\(?[a-d]\)?|\b(?:top|bottom|left|right) (?:row|panel)\b", low):
            panels.append((where(start), flat[max(0, mm.start() - 50):mm.end() + 20]))
        for sent in re.split(r"(?<=[.!?])\s+(?=[A-Z\\])", flat):
            n = len(plain_words(sent))
            if n > a.long_sentence:
                longs.append((where(start), n, sent[:160]))
        nums = re.findall(r"(?<![A-Za-z{\\])\$?\d[\d{},.]*\$?(?:\\%|%)?", re.sub(r"\\(?:ref|cite|cref|Cref|label)\{[^}]*\}", "", flat))
        if len(nums) > a.numbers_per_paragraph:
            dense.append((where(start), len(nums), flat[:120]))

    def section(title, rows, fmt, limit=40):
        if not rows:
            return
        p(f"- **{title}** ({len(rows)}):")
        for r in rows[:limit]:
            p("  - " + fmt(r))
        if len(rows) > limit:
            p(f"  - ... {len(rows) - limit} more")

    section("Overstatement words", over, lambda r: f"{r[0]}: '{r[1]}' in \"{r[2][:140]}...\"")
    section("'X, not Y' constructions", notyl, lambda r: f"{r[0]}: \"...{r[1]}...\"")
    section("Change-log wording", chlog, lambda r: f"{r[0]}: \"...{r[1]}...\"")
    section("Panel references that could cite subfigures", panels, lambda r: f"{r[0]}: \"...{r[1]}...\"")
    section(f"Sentences over {a.long_sentence} words", longs, lambda r: f"{r[0]}: {r[1]} words: \"{r[2]}...\"")
    section(f"Paragraphs with more than {a.numbers_per_paragraph} numbers", dense, lambda r: f"{r[0]}: {r[1]} numbers: \"{r[2]}...\"")
    if not any([over, notyl, chlog, panels, longs, dense]):
        p("- None.")
    p("")

    # Abstract length.
    m = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", text, re.S)
    if m:
        p(f"## Abstract\n\n- {len(plain_words(m.group(1)))} words (macros and math count as one word each).\n")

    # PDF: page count and where the references start.
    if a.pdf:
        p("## PDF\n")
        if not shutil.which("pdftotext"):
            p("- pdftotext not found; skipped.")
        else:
            info = subprocess.run(["pdfinfo", a.pdf], capture_output=True, text=True).stdout
            mm = re.search(r"Pages:\s+(\d+)", info)
            pages = int(mm.group(1)) if mm else 0
            ref_page = None
            for n in range(1, pages + 1):
                t = subprocess.run(["pdftotext", "-q", "-f", str(n), "-l", str(n), a.pdf, "-"],
                                   capture_output=True, text=True).stdout
                if re.search(r"^\s*REFERENCES\s*$", t, re.M | re.I):
                    ref_page = n
                    break
            p(f"- {pages} pages; references start on page {ref_page if ref_page else '?'}"
              + (f", so the body takes {ref_page - 1} pages." if ref_page else "."))
            p("- Compare with the venue's limit using the conference build with co-author comments disabled.")
        p("")

    print("\n".join(out))


if __name__ == "__main__":
    main()
