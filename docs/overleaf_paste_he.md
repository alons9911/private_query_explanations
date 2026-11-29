# שינויים נקודתיים להדבקה ב-Overleaf (על גרסה 8, 2026-11-29)

כל השינויים ב-`sections/experiments.tex`. בכל שינוי: לחפש (Ctrl+F) את הטקסט שב"לחפש" ולהחליף בטקסט שב"להחליף ב".

1. סעיף Running Time:
   - לחפש: `under half a second on five of the seven datasets`
   - להחליף ב: `at most $0.6$\,s on five of the seven datasets`
2. אותה פסקה:
   - לחפש: `about eight times faster`
   - להחליף ב: `about seven times faster`
3. סוף פסקת Default setting, למחוק את כל השורה:
   `\alon{The running times below come from a preview run: three runs per point, and \ExhTopK{} also stops after its first block when it says it would need more than twice the time left. The full run (ten runs per point) replaces them.}`
4. כיתוב איור 7 (attrs), למחוק:
   `\alon{Top row from the preview run: three orders.}`
5. כיתוב איור 8 (runtime_grid):
   - לחפש: `\alon{Preview run (three runs per point). Decide which methods to show:`
   - להחליף ב: `\alon{Decide which methods to show:`

קבצים להעלות (רק איורים, לא נוגעים בטקסט): `figures/exp/runtime_grid.pdf`, `figures/exp/attrs.pdf` (docs/overleaf_update.zip).
