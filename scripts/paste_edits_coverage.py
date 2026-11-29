"""Paste edits: the coverage of NonPrivPEEQ as a fourth coverage column of Table 2, and the two coverage
sentences of Section 6 (view stage: 0.20 against 0.10 without noise, 0.18 with it).
New text is wrapped in \\added{...}. Applied to a copy of the paper to check them.

Usage: python scripts/paste_edits_coverage.py PAPER_COPY_DIR
"""
import sys

root = sys.argv[1]


def edit(path, pairs):
    s = open(path).read()
    for o, n in pairs:
        assert s.count(o) == 1, (path, o[:70])
        s = s.replace(o, n)
    open(path, "w").write(s)


edit(f"{root}/sections/experiments.tex", [
    # Summary of findings
    (r"which keeps $72\%$ of the non-private optimum ut explains views that hold twice as much of both outputs.",
     r"which keeps $72\%$ of the non-private optimum \added{but explains views with twice the coverage ($0.20$ against $0.10$)}."),
    # Table 2: structure
    (r"\resizebox{\columnwidth}{!}{\begin{tabular}{@{}lccccccccc@{}}",
     r"\resizebox{\columnwidth}{!}{\begin{tabular}{@{}lcccccccccc@{}}"),
    (r"Attribute@k & \multicolumn{3}{c}{Coverage} \\", r"Attribute@k & \multicolumn{4}{c}{Coverage} \\"),
    (r"\cmidrule(l){8-10}", r"\cmidrule(l){8-11}"),
    (r"\sys{} & \sys{} & \rotatebox{90}{\sys{}}", r"\sys{} & \sys{} & \added{\rotatebox{90}{\NonPrivPEEQ{}}} & \rotatebox{90}{\sys{}}"),
    # Table 2: the NonPrivPEEQ coverage of every row
    (r"0.87 (0.35) & 0.20 &", r"0.87 (0.35) & \added{0.21} & 0.20 &"),
    (r"0.68 (0.34) & 0.10 &", r"0.68 (0.34) & \added{0.10} & 0.10 &"),
    (r"0.74 (0.28) & 0.22 &", r"0.74 (0.28) & \added{0.24} & 0.22 &"),
    (r"0.74 (0.35) & 0.34 &", r"0.74 (0.35) & \added{0.45} & 0.34 &"),
    (r"0.81 (0.43) & 0.21 &", r"0.81 (0.43) & \added{0.21} & 0.21 &"),
    (r"0.70 (0.40) & 0.10 &", r"0.70 (0.40) & \added{0.11} & 0.10 &"),
    (r"0.75 (0.36) & 0.18 &", r"0.75 (0.36) & \added{0.20} & 0.18 &"),
    # The view stage paragraph
    (r"keeps $0.72$ of the score of \NonPrivOpt{} but doubles the coverage of the explained views.",
     r"keeps $0.72$ of the score of \NonPrivOpt{} but doubles the coverage of the explained views "
     r"\added{(from $0.10$ to $0.20$ without noise and $0.18$ with it)}."),
])
print("edits ok")
