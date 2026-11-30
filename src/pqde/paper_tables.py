"""LaTeX tables for the experiments section, generated from the configs and the results.

``python -m pqde.paper_tables`` writes ``paper/sections/pairs_table.tex``: every
query pair of the experiments with its two queries, its constraint, its output
sizes and, per dataset, where the pairs come from.  ACS codes are shown by name.
"""

from __future__ import annotations

import re
from pathlib import Path

import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "paper" / "sections" / "pairs_table.tex"

# pairs that duplicate another pair: shown once, counted once
DUPLICATES = {"C4": "H1", "R6": "T2"}
CASE_STUDIES = {"A2", "ACS_Q1C1", "CO1"}

GROUPS = [
    ("adult", r"Adult~\cite{adult-uci}: refinements under representation constraints (ours); A1 is the running example of Section~\ref{sec:introduction}."),
    ("acsincome", r"ACSIncome~\cite{DingHMS21}: queries, constraints and refinements of Erica~\cite{LMSJ23}, namely the ten of its twelve query--constraint combinations whose refinement satisfies the constraints and, where Erica returns several refinements, the one that most changes the attributes the query and the constraints do not mention."),
    ("tax", r"Tax~\cite{BohannonFGJK07,MahdaviAFMOST19}: refinements under representation constraints (ours)."),
    ("compas", r"COMPAS~\cite{compas-propublica}: refinements under representation constraints on the attributes and groups of the Erica experiments~\cite{ERICA} (ours)."),
    ("law", r"Law Students~\cite{lsac-wightman98}: the dataset of~\cite{CSSM24}, refinements under representation constraints (ours)."),
    ("meps", r"MEPS~\cite{meps-hc181}: refinements under representation constraints (ours)."),
]
# The aggregate that every query of a dataset computes (user and advisors, 2026-11-30: a DP paper presents aggregate
# queries; the explanations use only the selections). One per dataset, the same as its contrasts in pairs.yaml.
AGGREGATES = {
    "adult": r"\texttt{AVG(income)}, the fraction of high earners",
    "acsincome": r"\texttt{AVG(PINCP)}, the average income",
    "tax": r"\texttt{AVG(Rate)}, the average tax rate",
    "compas": r"\texttt{AVG(decile\_score)}, the average risk score",
    "law": r"\texttt{AVG(first\_pf)}, the first-year pass rate",
    "meps": r"\texttt{AVG(UTILIZATION)}, the average use of health care",
}
# Healthcare is out of the experiments (user, 2026-11-29); it was the last group, running time only:
# ("healthcare_erica", r"Healthcare~\cite{ERICA}: the queries and constraints of the Erica experiments and the stored refinement closest to $Q_1$; running time only."),
# Erica's copies of Adult (EA1, EA2, EA4) and COMPAS (EC1-EC3) are out of the paper (user, 2026-11-28): the
# datasets are ours. Healthcare: running time only (its smaller outputs hold at most 89 tuples)
RUNTIME_ONLY: list[str] = []  # was ["EH1", "EH2", "EH3", "EH5"] (Healthcare, out since 2026-11-29)
# The contrasts between groups (user, 2026-11-30): a second table, one group per dataset, no constraint column
CONTRAST_GROUPS = [
    ("adult", r"Adult: contrasts between groups in the style of DPXPlain~\cite{TaoGMR22} (ours)."),
    ("acsincome", r"ACSIncome: the group comparisons of DPXPlain~\cite{TaoGMR22} posed on ACSIncome; SX1 is the case study of Section~\ref{sec:usecase-results}."),
    ("tax", r"Tax: contrasts between groups in the style of DPXPlain (ours)."),
    ("compas", r"COMPAS: contrasts between groups in the style of DPXPlain (ours); CX1 is the question of ProPublica~\cite{compas-propublica}."),
    ("law", r"Law Students: contrasts between groups in the style of DPXPlain (ours)."),
    ("meps", r"MEPS: contrasts between groups in the style of DPXPlain (ours)."),
]
# CQA and contrast pairs, out of the experiments for now: written to the tables as comments
COMMENTED_GROUPS = [
    ("tax_dirty", r"Tax-dirty~\cite{MahdaviAFMOST19}: consistent answers under the Tax rules of~\cite{NiMZWLY24} (ours)."),
    ("hospital", r"Hospital~\cite{rekatsinas2017}: consistent answers under $\texttt{HospitalName}\to\texttt{ZipCode}$, $\texttt{HospitalName}\to\texttt{PhoneNumber}$, $\texttt{ZipCode}\to\texttt{City}$ (ours)."),
    ("ipums", r"IPUMS-CPS~\cite{TaoGMR22}: the questions of DPXPlain~\cite{TaoGMR22}; the attribute that defines the groups is excluded from views and explanation attributes."),
]
COMMENTED_PAIRS = ["H1", "H2", "H3", "C1", "C2", "C3", "I1", "I2", "I3", "I4", "I5", "I6", "I7", "I8", "I9", "I10",
                   "I11", "I12", "I13", "I14", "I15", "I16", "I17"]

# paper IDs: one letter per dataset, numbered in table order (internal pair ids stay as in configs/pairs.yaml)
PREFIX = {"adult": "A", "acsincome": "S", "tax": "T", "compas": "C", "law": "L", "meps": "M",
          "adult_erica": "EA", "compas_erica": "EC", "healthcare_erica": "HC",
          "tax_dirty": "D", "hospital": "H", "ipums": "I"}


def _case_first(pids: list[str]) -> list[str]:
    """The case studies first, so that each is number 1 of its dataset (A1, S1, C1; user, 2026-11-29)."""
    return sorted(pids, key=lambda p: p not in CASE_STUDIES)


def display_ids() -> dict[str, str]:
    cfg = yaml.safe_load((ROOT / "configs" / "experiments.yaml").read_text())
    P = yaml.safe_load((ROOT / "configs" / "pairs.yaml").read_text())
    count: dict[str, int] = {}
    out = {}
    for pid in _case_first(list(cfg["pairs"]) + RUNTIME_ONLY + [p for p in COMMENTED_PAIRS if p not in cfg["pairs"]]):
        if pid in DUPLICATES:
            continue
        ds = P[pid]["dataset"]
        count[ds] = count.get(ds, 0) + 1
        out[pid] = f"{PREFIX[ds]}{count[ds]}"
    # contrasts between groups (user, 2026-11-30): dataset letter, X, number (internal XS1 = SX1, XA1 = AX1, ...)
    for pid, spec in P.items():
        if spec.get("kind") == "contrast" and spec.get("dataset") in PREFIX and pid.startswith("X"):
            out[pid] = f"{PREFIX[spec['dataset']]}X{pid[2:]}"
    return out


def _labels() -> dict:
    ds = yaml.safe_load((ROOT / "configs" / "datasets.yaml").read_text())
    return ds["acsincome"].get("value_labels", {})


def _sql(s: str, labels: dict) -> str:
    s = str(s)
    if s.startswith("Q_Sigma("):
        return r"$Q_\Sigma$"

    def lab(m):  # ACS codes -> names, e.g. COW IN ('3', '4') -> COW IN (local-gov, state-gov)
        attr, rest = m.group(1), m.group(2)
        table = labels.get(attr, {})
        return attr + re.sub(r"'?(\d+)'?", lambda x: table.get(x.group(1), x.group(1)), rest)

    if labels:
        s = re.sub(r"\b(COW|MAR|RAC1P|RELP)(\s*(?:=\s*'?\d+'?|IN\s*\([^)]*\)))", lab, s)
    s = s.replace("''", "\x00").replace("'", "").replace("\x00", "'")
    s = s.replace("Rate <= 3.2016153", "Rate <= 3.2")
    s = s.replace("\\", r"\textbackslash{}").replace("_", r"\_").replace("&", r"\&").replace("%", r"\%")
    s = s.replace("$", r"\$").replace("#", r"\#")
    s = s.replace(" >= ", r"$\,\ge\,$").replace(" <= ", r"$\,\le\,$").replace(" > ", r"$\,>\,$").replace(" < ", r"$\,<\,$")
    s = s.replace("<20K", r"$<$20K").replace(">60K", r"$>$60K")
    s = s.replace(" AND ", r" $\wedge$ ")
    return r"\texttt{" + s + "}"


def _constraint(cs, labels: dict) -> str:
    if not cs:
        return "--"
    out = []
    for c in cs:
        if "min_share" in c or "max_share" in c:
            sh = c.get("min_share", c.get("max_share"))
            op = r"$\ge$" if "min_share" in c else r"$\le$"
            if "where" in c:
                what = _sql(c["where"], labels)
            elif "values" in c:
                what = _sql(f"{c['attr']} IN (" + ", ".join(c["values"]) + ")", labels)
            else:
                what = _sql(f"{c['attr']} = {c['value']}", labels)
            out.append(f"{op}{sh * 100:.0f}\\% {what}")
        else:
            n = c.get("min_count", c.get("max_count"))
            op = r"$\ge$" if "min_count" in c else r"$\le$"
            out.append(f"{op}{n:,} {_sql(c['where'], labels)}".replace(",", "{,}"))
    return "; ".join(out)


def _id(pid: str) -> str:
    t = display_ids()[pid]
    return r"\textbf{" + t + "}" if pid in CASE_STUDIES else t


def pairs_table() -> Path:
    from .pairs import resolve_pair

    cfg = yaml.safe_load((ROOT / "configs" / "experiments.yaml").read_text())
    P = yaml.safe_load((ROOT / "configs" / "pairs.yaml").read_text())
    labels = _labels()
    pids = _case_first([p for p in list(cfg["pairs"]) + RUNTIME_ONLY + COMMENTED_PAIRS if p not in DUPLICATES])
    rows = {g: [] for g, _ in GROUPS + COMMENTED_GROUPS}
    for pid in pids:
        ds = P[pid]["dataset"]
        if P[pid]["kind"] == "refinement":
            pr = resolve_pair(pid)
            q1, q2 = pr.q1_sql, pr.q2_sql
        else:  # CQA and contrasts (commented out): no evaluation needed
            q1 = P[pid]["q1"] if isinstance(P[pid]["q1"], str) else str(P[pid]["q1"])
            q2 = f"Q_Sigma({q1})" if P[pid]["kind"] == "cqa" else P[pid]["q2"]
        lab = labels if ds == "acsincome" else {}
        rows[ds].append((_id(pid), _sql(q1, lab), _sql(q2, lab), _constraint(P[pid].get("constraints"), lab)))
    total = sum(len(rows[g]) for g, _ in GROUPS)
    # the contrasts between groups (user, 2026-11-30), numbered as in display_ids (XA1 -> AX1, XS1 -> SX1, ...)
    crows = {g: [] for g, _ in CONTRAST_GROUPS}
    ids = display_ids()
    cpids = [pid for pid, sp in P.items() if sp.get("kind") == "contrast" and pid.startswith("X") and sp.get("dataset") in crows]
    for pid in sorted(cpids, key=lambda q: (P[q]["dataset"], int(q[2:]))):
        ds = P[pid]["dataset"]
        lab = labels if ds == "acsincome" else {}
        name = r"\textbf{" + ids[pid] + "}" if pid == "XS1" else ids[pid]
        crows[ds].append((name, _sql(P[pid]["q1"], lab), _sql(P[pid]["q2"], lab), "--"))
    n_contrasts = sum(len(v) for v in crows.values())

    def part(groups, first: bool, contrasts: bool = False) -> list[str]:
        """The first part (refinement pairs) has a constraint column; the contrasts and the commented CQA part have none."""
        R = crows if contrasts else rows
        with_constraint = any(row[3] != "--" for g, _ in groups for row in R[g])
        if contrasts:
            cap = (rf"The {n_contrasts} contrasts between groups of the experiments, by dataset, with the selection "
                   r"predicates of the two queries, whose outputs are disjoint. Every query of a dataset computes the "
                   r"aggregate of Table~\ref{tab:pairs}. The attribute of the two predicates is excluded from the views "
                   r"and the explanation attributes, together with the attributes that the schema derives from it or "
                   r"that determine it: \texttt{relationship} for \texttt{gender} and \texttt{maritalStatus} in Adult, "
                   r"\texttt{RELP} and \texttt{MAR} for each other in ACSIncome, and the exemptions in Tax. "
                   r"Bold: the case study of Section~\ref{sec:usecase-results}. \texttt{SCHL} codes as in "
                   r"Table~\ref{tab:pairs}, and 17 = GED.")
        elif first:
            cap = (rf"The {total} refinements of the experiments, by dataset, with the aggregate that every query of a "
                   r"dataset computes and the selection predicates of the two queries of each pair. "
                   r"Bold: the case studies of Section~\ref{sec:usecase-results}. "
                   r"ACS codes are shown by name; "
                   r"\texttt{SCHL} 16 = high-school diploma, 19 = some college, 21 = bachelor's, 22 = master's, 23 = professional degree.")
        else:
            cap = r"The query pairs of the experiments (continued)."
        L = [r"\begin{table*}[t]", r"\centering", r"\scriptsize"]
        if not first and not contrasts:
            L.append(r"\ContinuedFloat")
        L += [rf"\caption{{{cap}}}"]
        if first:
            L.append(r"\label{tab:pairs}")
        if contrasts:
            L.append(r"\label{tab:pairs-contrasts}")
        L += [r"\setlength{\tabcolsep}{3pt}", r"\renewcommand{\arraystretch}{1.08}",
              (r"\begin{tabularx}{\textwidth}{@{}l>{\raggedright\arraybackslash}X>{\raggedright\arraybackslash}X>{\raggedright\arraybackslash}p{4.4cm}@{}}"
               if with_constraint else
               r"\begin{tabularx}{\textwidth}{@{}l>{\raggedright\arraybackslash}X>{\raggedright\arraybackslash}X@{}}"),
              r"\toprule", (r"ID & Selection predicate of $Q_1$ & Selection predicate of $Q_2$ & Constraint\\"
                             if with_constraint else r"ID & Selection predicate of $Q_1$ & Selection predicate of $Q_2$\\")]
        ncol = 4 if with_constraint else 3
        for g, head in groups:
            if not R[g]:
                continue
            if g in AGGREGATES and not contrasts:
                head = head + rf" Every query computes {AGGREGATES[g]}."
            L += [r"\midrule", rf"\multicolumn{{{ncol}}}{{@{{}}p{{\textwidth}}@{{}}}}{{\emph{{{head}}}}}\\[1pt]"]
            L += [" & ".join(row[:ncol]) + r" \\" for row in R[g]]
        L += [r"\bottomrule", r"\end{tabularx}", r"\end{table*}"]
        return L

    lines = ["% generated by `python -m pqde.paper_tables` from configs/ and results/e1/summary.csv -- do not edit"]
    # the 36 pairs fit on one page as one table (user, 2026-11-29; with Healthcare, 40 pairs took two floats)
    lines += part(GROUPS, True)
    lines += [""] + part(CONTRAST_GROUPS, False, contrasts=True)
    lines += ["", "% CQA and contrast pairs, out of the experiments for now:"] + ["% " + x for x in part(COMMENTED_GROUPS, False)]
    OUT.write_text("\n".join(lines) + "\n")
    return OUT


ATTR_OUT = ROOT / "paper" / "sections" / "attributes_table.tex"
DS_NAMES = {"adult": "Adult", "acsincome": "ACSIncome", "tax": "Tax", "compas": "COMPAS", "law": "Law Students",
            "meps": "MEPS"}  # Healthcare (healthcare_erica) is out of the experiments since 2026-11-29
COMMENTED_DS = {"tax_dirty": "Tax-dirty", "hospital": "Hospital", "ipums": "IPUMS-CPS"}  # out of the experiments for now


def attributes_table() -> Path:
    """Appendix table: per dataset, the view attributes and the explanation (= reference) attributes
    with their number of bins; the attributes added only in the |Attrs| experiment in italics."""
    from .data import load_dataset

    cfg = yaml.safe_load((ROOT / "configs" / "datasets.yaml").read_text())
    tt = lambda a: r"\texttt{" + a.replace("_", r"\_") + "}"
    rows = []
    for ds, name in list(DS_NAMES.items()) + list(COMMENTED_DS.items()):
        c = cfg[ds]
        data = load_dataset(ds)
        expl = list(c["explain_attrs"])
        extra = [a for a in (c.get("extra_explain_attrs") or []) if a not in expl]
        items = [f"{tt(a)} ({len(data.domains[a])})" for a in expl]
        items += [r"\emph{" + f"{tt(a)} ({len(data.domains[a])})" + "}" for a in extra if a in data.domains]
        row = f"{name} & " + ", ".join(tt(a) for a in c["view_attrs"]) + " & " + ", ".join(items) + r" \\"
        rows.append(("% " + row) if ds in COMMENTED_DS else row)
    L = ["% generated by `python -m pqde.paper_tables` from configs/datasets.yaml -- do not edit",
         r"\begin{table*}[t]", r"\centering", r"\scriptsize",
         r"\caption{Attributes of the experiments. Views are conjunctions of at most two conditions on the view "
         r"attributes; the explanation and the reference attributes coincide (number of bins in parentheses). "
         r"In italics: the attributes added only in the experiment on $|\Attrs|$ (Section~\ref{subsec:attrs}).}",
         r"\label{tab:attributes}", r"\setlength{\tabcolsep}{3pt}",
         r"\begin{tabularx}{\textwidth}{@{}l>{\raggedright\arraybackslash}p{4.6cm}>{\raggedright\arraybackslash}X@{}}",
         r"\toprule", r"Dataset & View attributes & Explanation and reference attributes (bins)\\", r"\midrule",
         *rows, r"\bottomrule", r"\end{tabularx}", r"\end{table*}"]
    ATTR_OUT.write_text("\n".join(L) + "\n")
    return ATTR_OUT


if __name__ == "__main__":
    print(pairs_table())
    print(attributes_table())
