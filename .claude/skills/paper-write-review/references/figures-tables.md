# Figures and tables

## Contents
1. General rules for figures
2. Histogram and explanation figures
3. Line plots and grids
4. Subfigures and references
5. Tables
6. Heatmap colouring of result tables
7. Captions
8. Reproducibility

---

## 1. General rules for figures
- **Compact and single column** where possible. An advisor's spec for the motivating figure:
  width 3.33 in, height about 1.5 in, vector PDF, 7–8 pt fonts matching the body, panels side by
  side with a shared y-axis, one legend only, no panel titles beyond (a)/(b), light or no grid
  lines, the same blue/orange colours as the framework figure for Q1/Q2, `figure` rather than
  `figure*`.
- **Use the same colours for the same things across all figures**: Q1 blue and Q2 orange
  everywhere, and one colour per method across all plots.
- **Use one shared legend per figure**, not one per panel.
- **Save space by tightening each plot.** Don't drop content. The user once rejected a
  restructuring and asked only for "reduction in each graph of the space it takes".
- **Align y-axis labels** across stacked rows (`fig.align_ylabels`).
- **Don't change a figure the user didn't ask about.** If regenerating changes it (another
  seed, different data), say so before handing it over.

## 2. Histogram and explanation figures
- Show what the system **releases**: noisy bars, with the real values as ticks (marked as not
  released). That is what the reader would actually get.
- Legend labels for the reader: "Noisy Q1", "Noisy Q2", "real values".
- **Use equal-width bins** for numeric attributes, so histograms are readable.
- Show at most the six bins with the largest exact difference when domains are wide, and say so
  in the caption.
- Don't put the number of releases that contain an explanation in the corner of each panel. The
  advisors removed these counts. State the stability in the text, only where it supports a point
  ("Every release explains…", "only three of the ten releases").

## 3. Line plots and grids
- One parameter per column and one dataset per row. All methods appear in each panel, in
  consistent colours and markers.
- **Log scale hides growth** of the faster methods. Use a linear axis, or give the
  exponential methods their own column.
- Mark runs that hit a timeout ("stopped at 30 min") explicitly.
- Show enough points where the trend changes (the user noticed too few τ values to see a
  trend).
- A dual-axis plot shows a trade-off well: here ApproxRatio on the left and coverage on the
  right, both against τ, showing the inverse relation.
- Put representative rows in the body and the full grid in the appendix.

## 4. Subfigures and references
- Split a multi-row figure into subfigures **by rows** when the text discusses rows separately.
  Each subfigure gets a short caption and a label, and the text cites "Figure 5a".
- When a figure is one PDF with panels (a)/(b) drawn inside it, keep it whole (shared axis, one
  legend). Add empty subfigures that only carry the labels:
  ```latex
  \includegraphics[width=\linewidth]{figures/candidates.pdf}%
  \begin{subfigure}{0pt}\phantomsubcaption\label{fig:candidates-a}\end{subfigure}%
  \begin{subfigure}{0pt}\phantomsubcaption\label{fig:candidates-b}\end{subfigure}
  ```
  A bare `\phantomsubcaption` outside a box raises a caption-package warning.
- Replace "(panel a)" and "Figure 4, top row" with subfigure references.
- **Number figures in order of first reference.** A float's number follows its position in the
  source, so move the float, not the reference.

## 5. Tables
- If a table is crowded and overlaps a figure, consider replacing it with focused figures. The
  parameter table here became two figures (ApproxRatio and coverage against τ; distinct
  attributes against λ), and its remaining rows (budget split) went to the appendix.
- Keep tables whole. A table split over two parts at different font scales was rebuilt as one
  `tabular`.
- Make column headers explicit: "ApproxRatio vs. NonPrivOpt", "ApproxRatio vs. NonPrivPEEQ".
- Don't label methods with roles in brackets ("(references)"). Describe roles in the text.
- Explain empty cells in the caption. Use a dash for not applicable, and say why it isn't
  applicable.
- Keep the body table to what the argument needs, and put the full table with every method in
  the appendix. Cite it from the body.
- A table that runs off the page needs `\resizebox{\columnwidth}{!}{...}` or fewer columns.
  Check the PDF, not the source.
- **Don't put change markup (`\added`) inside tables or captions.** For a table, hand over the
  whole replacement block.

## 6. Heatmap colouring of result tables
The user tried several options, and the advisor chose the final one. The lessons:
- **Use one global scale for the whole table.** Two cells with the same value must have the
  same colour. In an early option, two 0.16 cells got different colours, which the user rejected
  at once.
- Use a continuous diverging scale: dark red (bad) → light grey (middle) → dark green (good).
  The shade varies smoothly with the value. Green replaced blue at the advisor's request; it has
  about the same lightness as the blue, so both halves of the scale read equally strong.
- **Two candidate positions were compared.** In the absolute version, position = value on
  [0, 1]. In the relative version, position = 0.5 + log2(x / x_main) / 4, which makes the main
  method's own column neutral grey. The advisor preferred the absolute 0–1 version. The relative
  one is still in the code (`relative` mode) if it's ever needed again.
- On the absolute scale, a metric whose natural range isn't [0, 1] (coverage here, at most 0.45
  in the data) shows up red throughout. Tell the author, so it's a known effect and not a
  surprise.
- Keep the main method in bold. Add a colour bar labelled 0 … 1 under each table, and explain
  the scale in one caption sentence.
- Values above 1 need an explanation (a ratio against a reference that isn't an upper bound).
- Keep the colouring code in one module so the body and appendix tables use the same scale.

## 7. Captions
- Make each caption self-contained: what is plotted, what the marks mean, the aggregation, what
  isn't released.
- Don't include sentences the user found unnecessary or unclear ("computed here once per pair",
  "for Random, its expectation"). If a caption sentence needs explaining, it needs rewriting.
- Use no change markup inside captions.
- For the conference version, captions that point to appendix material use `\ifpaper` to point
  to the full version.

## 8. Reproducibility
- Store the raw results of every run and draw figures only from them, so a figure can be
  restyled without re-running.
- Keep figure scripts in the repository, one function per figure, writing both PDF (for the
  paper) and PNG (for previews). Keep the PNGs out of the paper folder.
- The repository's README maps each paper figure and table to the command that produces it.
