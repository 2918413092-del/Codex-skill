# Release QA Standard

## Source and structure

- Reconcile manifest count, exercise environments, solution environments, index entries, and review notes.
- Require exactly one solution for every exercise.
- Reject duplicate IDs, missing numbers, chapter mismatches, empty statements, empty solutions, active placeholders, replacement characters, and unresolved LaTeX commands.
- Flag unusually short solutions for manual mathematical review.
- Require every final manifest verdict to be `verified` or `broken`; reject `blocked`, `not reviewed`, `needs second pass`, and open dependency states in a successful release.
- Allow `broken` only for a defect in the printed claim that is preserved and documented in the errata. Require the repaired statement or explicit interpretation and its solution to pass both mathematical-review rounds.
- Require zero non-ASCII full stops in text sources.

## Full build

Run a clean whole-book build with `latexmk`, LuaLaTeX or XeLaTeX, nonstop interaction, and halt on error. Run enough passes for bibliography, contents, bookmarks, and references.

Scan the final log. Require zero:

- undefined references or citations;
- missing characters;
- font and fontspec warnings;
- invalid UTF-8 errors;
- duplicate labels or PDF destinations;
- unresolved control sequences;
- unhandled overfull and underfull boxes.

Do not treat the first-run messages about missing generated `.toc`, `.aux`, or `.bbl` files as final-log failures when later passes resolve them.

## PDF text and fonts

- Use `pdftotext` or an equivalent extractor.
- Count extracted characters and CJK characters.
- Reject pages that should contain prose but have no extractable CJK.
- Inspect the originally reported failure page and adjacent pages.
- Use `pdffonts` or equivalent. Require all fonts to be embedded.
- Require Unicode mapping for Chinese prose fonts.
- Document traditional mathematical Type 1 fonts that lack ToUnicode without confusing them with missing Chinese mappings.
- Reject replacement characters, placeholders, visible LaTeX commands, and non-ASCII full stops in extracted text.

## Links and navigation

- Count bookmarks.
- Count link annotations and internal destinations.
- Validate every bookmark and internal link against the page tree.
- Count named exercise and solution targets and reconcile them with the manifest.
- Click-test the main contents list, exercise index, exercise-to-solution links, solution-to-exercise links, and representative cross-references.

## Visual inspection

Render PDF pages to images. Inspect at least:

- cover and contents;
- opening, middle, and ending of every chapter;
- at least 10 pages overall;
- every page involved in a reported rendering defect;
- long formulas and proofs;
- page breaks adjusted manually;
- exercise index, errata, and references.

Check Chinese text, formulas, numbering, white space, footer clearance, clipping, overlap, orphan headings, and excessive density. A PDF that merely opens does not pass.

## Release documents

Write `QA.md` with exact commands, counts, page samples, warnings, hashes, and results. Write `CHANGELOG.md` with file-level reasons and key changes. Write `MANUAL_CHECKLIST.md` for remaining scan comparison, reader-specific reproduction, print testing, formalization, accessibility, and copyright checks.

## Source archive

- Include all editable sources, scripts, references, proof notes, and QA records.
- Exclude `build/`, `work/`, `output/`, caches, and repository metadata.
- Compare archived sources against the release tree.
- Extract the final ZIP to a fresh directory.
- Compile from the extracted copy.
- Audit the extracted PDF again.
- Report SHA-256 hashes for the final PDF and ZIP.
