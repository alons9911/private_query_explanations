# Co-editing workflow (Overleaf with advisors)

The paper lived in Overleaf, and two advisors edited it at the same time as the student. The
code, the data and a mirror of the paper lived in a git repository. These rules kept the two in
sync without overwriting anyone.

## Syncing a new version
1. The user sends a zip of the Overleaf project (and usually the compiled PDF). Unzip it into a
   new empty scratch folder. Never unzip over the repository.
2. Compare every file in the zip with the repository's `paper/`. Report:
   - files that differ, which are the co-authors' changes, and summarise what changed;
   - files only in the zip;
   - files only in the repository.
3. Take the co-authors' changes into the repository before your next edit.
4. If their version was based on an older version of yours, re-apply your earlier changes that
   they lost, or flag them.
5. When the user asks "is this the version you have?", answer with that comparison:
   byte-identical or not, and exactly which files differ.

## Handing back changes
- The user first wanted exact paste instructions (find this text, replace it with that). Later
  they wanted **a folder with only the files changed in this step**. Here that was
  `docs/overleaf_update/`, mirroring the Overleaf paths, plus a zip.
- Compare against what the user **already has** in Overleaf (their latest zip plus the steps
  they confirmed uploading), not against your last commit. When the user says "I already updated
  everything", the next folder holds only the new step.
- For a table, hand over the whole replacement block, not a diff inside it.
- Don't include files from earlier steps unless the user asks. If an earlier step's files may
  not have been uploaded, say so in one line.

## Change markup
- New body text: `\added{...}` (blue in the draft, black in the clean build).
- Don't put `\added` in captions or inside tables, and don't put it on line numbers you merely
  renumbered.
- Removed material: comment it out with a one-line reason and the date. Don't delete it. Whole
  datasets or experiments removed from the paper stay commented in place.
- Addressed comments: `% (addressed) \ag{...}`, or `% \alon{addressed} \ag{...}`.
- Your own notes to the author: `\alon{...}` (the student's macro), never silent TODOs.

## Building
- The full version (`\paperfalse`) includes the appendix. The conference version (`\papertrue`)
  cites the full version instead.
- **Page-budget check**: compile a copy with `\papertrue` and the comment macros disabled
  (`\renewcommand{\ag}[1]{}` and so on). Find the page where the references start. The user may
  waive the limit temporarily ("fine for now, we'll shorten later"). Report the overflow anyway.
- **Clean full version** for the public link: comments off and `\long\def\added#1{#1}`. Rebuild
  it before each submission and after every paper change that should be public.
- **Template**: check against the venue's official template repository (for PVLDB Vol. 20:
  github.com/vldbproceedings/VLDB-Template, linked from the venue's formatting page). Compare the
  class, style and bibliography-style files byte for byte. Replacing an old `acmart.cls` with the
  pinned one changed only page 1's spacing here, but it's required.

## Repository hygiene
- Keep `paper/` identical to the Overleaf project. Delete old section versions and drafts that
  Overleaf no longer has, but only after the user agrees.
- Keep build products out of git (`main.pdf`, `*.aux`, PNG previews).
- Keep a dated decisions log (`docs/STATUS.md`), one line per decision, so a later session knows
  why something is the way it is.
- When the user asks to push, push to the working branch and, if asked, to `main`.

## Talking to the user
- Answer in the user's language. When the user asks "in Hebrew", the whole reply is in Hebrew,
  with paper quotes left in English.
- Keep status updates short: what is done, what is running, what needs their decision.
- After each delivered step, say what changed, which files to upload, and what is open.
