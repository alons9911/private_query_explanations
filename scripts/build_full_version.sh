#!/bin/sh
# Builds full_version.pdf at the repository root: the paper with its appendix (\paperfalse), without the authors'
# comments (\ag, \alon, \yuval) and with the text of \added in black, as linked from the paper's bibliography
# (fullversion) and from its PVLDB Artifact Availability. Rerun after every change to paper/ before a submission.
set -e
cd "$(dirname "$0")/.."
TMP=$(mktemp -d)
cp -r paper/. "$TMP/"
cd "$TMP"
sed -i 's/^ *\\papertrue/% \\papertrue/; s/^% *\\paperfalse/\\paperfalse/' main.tex
grep -q '^\\paperfalse' main.tex || { echo "could not switch to the full version" >&2; exit 1; }
printf '%s\n' '\renewcommand{\ag}[1]{}' '\renewcommand{\alon}[1]{}' '\renewcommand{\yuval}[1]{}' \
  '\long\def\added#1{#1}' > full_version_switches.tex
sed -i 's/^\\begin{document}/\\input{full_version_switches}\n\\begin{document}/' main.tex
latexmk -pdf -interaction=nonstopmode -silent main.tex >/dev/null 2>&1 || { grep -n '^!' main.log | head >&2; exit 1; }
cd - >/dev/null
cp "$TMP/main.pdf" full_version.pdf
rm -rf "$TMP"
echo "full_version.pdf: $(pdfinfo full_version.pdf | grep Pages)"
