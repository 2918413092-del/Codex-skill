---
name: build-textbook-solutions
description: Build a complete, editable, rigorously reviewed LaTeX textbook answer-key project from one or more supplied textbook PDFs. Use when the user provides a textbook, exercise scan, or PDF and asks for reference answers, worked solutions, an answer manual, LaTeX typesetting, proof verification, publication repair, or release QA. Covers edition identification, exercise extraction, stable numbering, academic layout, per-problem mathematical review, English full-stop normalization, full PDF compilation, font/link/text-layer inspection, and source packaging.
---

# Build Textbook Solutions

Turn the supplied textbook PDF into a release-ready answer-key project. Treat the PDF as the source of truth. The user should normally need to provide only the PDF and the desired language.

## Load supporting instructions

- Read `references/latex-style.md` before scaffolding or changing layout.
- Read `references/math-review.md` before writing or auditing solutions.
- Read `references/release-qa.md` before declaring a chapter or book complete.
- Use the available PDF inspection skill for extraction and rendered-page checks.
- Use the available LaTeX doctor and compile skills for runtime detection and builds.
- Use the available mathematical proof-review skill for semantic proof audits.

## Operating contract

- Infer title, authors, edition, publisher, table of contents, chapter structure, and exercise locations from the PDF.
- Ask the user only when the PDF is encrypted, incomplete, genuinely ambiguous, or unreadable. Continue unaffected chapters when possible.
- Never guess a blurred formula, missing page, exercise number, hypothesis, or symbol. Record it as blocked with the PDF page number.
- Preserve printed numbering. Give every exercise a stable internal ID such as `c03-e017`.
- Keep an auditable distinction between printed text, explicit errata, and original solution content.
- Use ASCII `.` for sentence-ending full stops throughout source prose and generated PDF text. Reject U+3002, U+FF0E, U+FF61, and U+FE52.
- Do not claim that successful compilation proves mathematical correctness.
- Do not claim formal verification unless a proof assistant kernel checked the result.
- For public distribution, flag copyright risk from reproducing full exercise statements. Prefer number plus short paraphrase unless the user confirms an appropriate use.

## Phase 1: Inspect and inventory

1. Locate all supplied PDFs and inspect metadata, page count, text layer, scan quality, edition page, contents pages, and exercise pages.
2. Determine whether OCR is needed. Use OCR only as a draft, then compare every number, symbol, formula, quantifier, subscript, and superscript against the rendered page.
3. Create `qa/exercise-manifest.json` with one row per exercise. Record:
   - stable ID, chapter, printed number, title or short descriptor;
   - PDF source page or page range;
   - transcription status;
   - solution status;
   - mathematical review status;
   - dependencies and errata.
4. Reconcile manifest counts against the PDF before solving. Record missing, duplicated, or ambiguous numbering explicitly.
5. Save rendered source-page evidence for any disputed transcription.

Gate: do not begin final-answer claims until every printed exercise is either inventoried or explicitly blocked.

## Phase 2: Scaffold the LaTeX project

1. Copy `assets/latex-template/` into a new project directory.
2. Replace generic metadata and generate chapter files from the manifest.
3. Keep this structure:

```text
main.tex
config/
frontmatter/
chapters/
exercises/
appendices/
backmatter/
qa/
docs/proof-review/
tools/
output/pdf/
output/source/
```

4. Put each chapter's exercises in a separate source file.
5. Define each problem with `exercise` and immediately follow it with the matching `solution`.
6. Retain a clickable main contents list and a separate clickable exercise index.
7. Keep visible navigation unobtrusive. Make the exercise heading and `解.` itself clickable; do not print repeated web-style buttons.

Gate: compile a structural PDF and verify numbering, bookmarks, index targets, and chapter order before filling the whole book.

## Phase 3: Transcribe and solve

For each manifest entry:

1. Transcribe the statement and compare it with the rendered PDF page.
2. State any necessary interpretation explicitly. Put a suspected printed error in an `erratum` note; never silently rewrite it.
3. Produce an original solution with definitions, assumptions, derivation, and conclusion.
4. Avoid unexplained appeals such as “obvious”, “similarly”, or “standard” when they hide a material step.
5. Register every dependency on another exercise or external theorem.
6. Run the complete process in `references/math-review.md`.
7. Mark the exercise `verified` only after all review gates close.

Work in dependency order, not merely printed order, when one solution relies on another.

## Phase 4: Chapter gates

After each chapter:

1. Reconcile exercise and solution counts with the manifest.
2. Confirm every exercise has exactly one solution and a unique stable ID.
3. Run the English full-stop checker:

```powershell
python -X utf8 path\to\skill\scripts\normalize_full_stops.py PROJECT_ROOT --check
```

4. Compile the entire book, not only the chapter.
5. Scan the log for font, encoding, missing-character, undefined-reference, duplicate-destination, bibliography, and overfull/underfull warnings.
6. Render and inspect the chapter opening, middle, ending, long proofs, long formulas, and any errata.
7. Reopen mathematical review for every proof changed after its verdict.

## Phase 5: Release

Follow `references/release-qa.md` without skipping checks. Deliver:

- complete editable LaTeX source;
- full PDF with contents, bookmarks, index, and internal links;
- `CHANGELOG.md` listing changed files, reasons, and key changes;
- `QA.md` containing commands, counts, warnings, PDF metrics, visual sample pages, and proof-review totals;
- `MANUAL_CHECKLIST.md` listing only genuinely unresolved human checks;
- a source ZIP that excludes build caches and can compile after extraction.

Create hashes for the final PDF and ZIP. Test the ZIP by extracting it into a fresh directory and compiling from that copy.

## Completion language

Use precise status language:

- `verified`: both mathematical passes and dependency gates closed.
- `broken`: a concrete counterexample, false claim, missing hypothesis, circular dependency, or material gap remains.
- `blocked`: the source page or required evidence is unavailable or unreadable.
- `not reviewed`: semantic review is incomplete.

If time or quota ends, deliver the partial project with exact counts and statuses. Never relabel unfinished work as complete.
