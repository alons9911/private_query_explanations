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

# שינוי 2: איור ה-case studies (הערת AG), 2026-11-29

קבצים להעלות ל-figures/exp/: `cases_top2.pdf` (חדש, איור 4 הקומפקטי) ו-`cases.pdf` (האיור המלא, לנספח; רק סדר המקרא השתנה).
השינויים בטקסט (מאומתים על עותק של גרסה 8, ראו scripts/paste_edits_cases.py):
1. experiments.tex: המשפט "Figure~\ref{fig:cases} shows the explanations of the first release of each." מוחלף.
2. experiments.tex: בלוק ה-figure* של cases.pdf וההערה של AG מוחלפים בבלוק figure של cases_top2.pdf.
3. appendix.tex: אחרי בלוק האיור של view_stage נוספים פסקה קצרה ובלוק figure* של cases.pdf (label fig:cases-all, fig:case-acs).
4. introduction.tex: "shows the five explanations of one release" -> "shows two explanations of one release".

עדכון: כל טקסט חדש עטוף ב-\added{...} (כחול, macros.tex), כולל הכיתובים; סביבות ה-figure עצמן לא עטופות, כי הצבע לא עובר לתוך ה-float. הנוסח המדויק: scripts/paste_edits_cases.py.

# שינוי 3: ה-bullet של התרומות במבוא (הערת AG), 2026-11-29

introduction.tex: שתי השורות "\item \textcolor{blue}{We evaluate \sys{} on seven datasets ..." ו-"\ag{Alon: align this item ..." מוחלפות ב-\item \added{...} חדש וב-% (addressed) של ההערה (נוסח מלא בצ'אט ובהיסטוריה).
הערה: המספר 86% הוא יחס הממוצעים (0.62/0.72). ממוצע היחסים לכל זוג, שהערת AG על Table 2 מבקשת, הוא 0.88 (חציון 0.94).

# שינוי 4: מחיר הפרטיות כממוצע של היחסים לכל זוג (הערות AG), 0.86 -> 0.88, 2026-11-29
הנוסח המדויק ובדיקה על עותק: scripts/paste_edits_privacy.py (אחרי scripts/paste_edits_cases.py).
experiments.tex: Summary, כיתוב Table 2, ארבעה ערכים בעמודה (ACSIncome 0.78, Tax 0.96, MEPS 0.74, All 0.88), ההערה של AG,
פסקת "Privacy costs little". introduction.tex: ה-bullet החדש עם 88%. abstract.tex: משפט התוצאות.

# שינוי 5: עמודת coverage של NonPrivPEEQ ב-Table 2, ושני משפטי ה-coverage, 2026-11-29
הנוסח המדויק ובדיקה על עותק: scripts/paste_edits_coverage.py (מול v9; ההבדל היחיד מהרפו הוא 0.86 -> 0.88 של שינוי 4).
experiments.tex: Summary ("ut explains views that hold twice as much of both outputs" -> "\added{but explains views with twice the coverage ($0.20$ against $0.10$)}"),
מבנה Table 2 (lcccccccccc, \multicolumn{4}{c}{Coverage}, \cmidrule(l){8-11}, כותרת \rotatebox{90}{\NonPrivPEEQ{}}; בתוך הטבלה בלי \added),
ערך חדש לפני ה-coverage של PEEQ בכל שורה (Adult 0.21, ACSIncome 0.10, Tax 0.24, COMPAS 0.45, Law 0.21, MEPS 0.11, All 0.20),
ופסקת ה-view stage ("\added{(from $0.10$ to $0.20$ without noise and $0.18$ with it)}").
מקור הערכים: results/rescored/quality_all.csv.

# שינוי 6: איור ה-case studies לפי הציון (top-2 לפי HD_gamma ולא לפי מספר ה-releases), 2026-11-29
להעלות את paper/figures/exp/cases_top2.pdf החדש במקום הקיים ב-figures/exp/ (ב-A2: workclass במקום relationship; C1 לא השתנה).
experiments.tex, בכיתוב של Figure 4: "the two that recur in the most releases." -> "the two with the largest $\HD_\gamma$."

# שינוי 7: Healthcare יוצא מהניסויים (פגישה עם המנחים), על גרסה 10, 2026-11-29
הנוסח המדויק ובדיקה על עותק של v10: scripts/paste_edits_healthcare.py (כולל גם את הכיתוב של שינוי 6, שחסר ב-v10).
experiments.tex: פתיחה (six / 36 / 10), שורת Healthcare ב-Table 1 בהערה, Datasets (six, 11,757), Query pairs (Ten, \cite{LMSJ23}; משפט ה-Healthcare בהערה), Running Time (four of the six).
introduction.tex: ה-bullet (six datasets, 36, בלי "averaged over the 36 pairs on which we measure quality").
appendix.tex: תיאור Healthcare בהערה, "and the four on Healthcare" נמחק, שני משפטי הסף של 1,000 בהערה.
קבצים שלמים: sections/pairs_table.tex, sections/attributes_table.tex; איורים: figures/exp/runtime_grid.pdf (בלי שורת Healthcare), figures/exp/cases_top2.pdf.
מספרי זמן הריצה על 36 הזוגות: NonPrivPEEQ עד 0.9% מ-PEEQ; BatchPEEQ פי 5.3-11.2 (חציון 7.6, היה 7.3 עם Healthcare); ExhAll מעל הגבול מ-k=3 בכל הזוגות.

# מעכשיו (2026-11-29): בלי הוראות הדבקה
כל שינוי מגיע כתיקייה docs/overleaf_update (וגם docs/overleaf_update.zip) עם הקבצים ששונו מול הגרסה האחרונה
של Overleaf שהמשתמש שלח, בנתיבים של Overleaf, להעלאה במקום הקיימים: scripts/make_overleaf_update.sh BASE.
שינוי 8 (מול v10): "about seven times faster" -> "about \added{eight} times faster" (חציון 7.6 על 36 הזוגות).
שינוי 6 בוטל (2026-11-29, לבקשת המשתמש): cases_top2.pdf והכיתוב חזרו לגרסה של v10 (שני ההסברים שחוזרים בהכי הרבה releases).
