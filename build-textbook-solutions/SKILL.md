---
name: build-textbook-solutions
description: Build a complete, editable, rigorously reviewed LaTeX textbook answer-key project from one or more supplied textbook PDFs. Use when the user provides a textbook, exercise scan, or PDF and asks for reference answers, worked solutions, an answer manual, LaTeX typesetting, proof verification, publication repair, or release QA. A single invocation must continue autonomously through the entire book to the final full PDF and compilable source package without asking the user to reply "continue". Covers edition identification, exercise extraction, stable numbering, academic layout, per-problem mathematical review, English full-stop normalization, full PDF compilation, font/link/text-layer inspection, and source packaging.
---

# Build Textbook Solutions

Turn the supplied textbook PDF into a release-ready answer-key project. Treat the PDF as the source of truth. The PDF alone is normally sufficient input.

## Single-run completion contract

- Treat one invocation as authorization to complete every phase for every supplied textbook PDF in one continuous run.
- When a persistent goal or automatic-continuation mechanism is available, activate it at the start with the objective of delivering the complete release-ready answer key. Keep it active until the terminal conditions below are satisfied. Do not set a budget unless the user explicitly requests one.
- Do not stop after inventory, scaffolding, a structural PDF, one chapter, one exercise group, a review batch, or any other partial milestone. Do not ask the user to reply "continue", "go on", or an equivalent prompt.
- Treat phase and chapter gates as internal checkpoints. After a gate passes, immediately proceed to the next unfinished target.
- Send progress updates as non-blocking commentary while continuing work. If the user asks for status, answer and then keep working toward the same active objective.
- Ask the user only when completion requires unreadable or missing source evidence, new external authority, credentials, or a choice that materially changes the deliverable. If a problem affects only some exercises, mark those entries `blocked` and continue every unaffected exercise.
- Use context compaction, resumable state, automatic continuation, and independent review agents as needed. Context length, elapsed time, or the size of the book is not a reason to end with a partial answer.
- Never present a checkpoint PDF or partial chapter as the requested final deliverable. A checkpoint may be saved for recovery, but the user-facing final response waits for the complete release.

The run reaches a valid terminal state only when:

1. every printed exercise is inventoried and solved, with zero remaining `blocked` entries;
2. every non-blocked exercise has a complete solution and a closed mathematical-review verdict of `verified` or `broken`, with every `broken` printed claim paired with a traceable repaired statement or interpretation whose solution itself passed both review rounds;
3. the full-book PDF passes Phase 5 release QA;
4. the editable source ZIP compiles after fresh extraction; and
5. final hashes, counts, QA records, and unresolved manual checks are written.

If unavailable evidence leaves any entry `blocked`, this is not a successful terminal state. Finish all unaffected work, preserve a resumable project, and then issue one precise blocker handoff naming the missing evidence or authority. Do not ask for a generic continuation reply.

## Load supporting instructions

- Read `references/latex-style.md` before scaffolding or changing layout.
- Read `references/math-review.md` before writing or auditing solutions.
- Read `references/release-qa.md` before declaring a chapter or book complete.
- Use the available PDF inspection skill for extraction and rendered-page checks.
- Use the available LaTeX doctor and compile skills for runtime detection and builds.
- Use the available mathematical proof-review skill for semantic proof audits.

## Operating contract

- Infer title, authors, edition, publisher, table of contents, chapter structure, and exercise locations from the PDF.
- Infer the solution language from an explicit request first, otherwise from the user's current language, otherwise from the textbook's dominant language. Do not ask merely because the user omitted a separate language setting.
- Ask the user only when the PDF is encrypted, incomplete, genuinely ambiguous, or unreadable. Continue unaffected chapters when possible.
- Never guess a blurred formula, missing page, exercise number, hypothesis, or symbol. Record it as blocked with the PDF page number.
- Preserve printed numbering. Give every exercise a stable internal ID such as `c03-e017`.
- Keep an auditable distinction between printed text, explicit errata, and original solution content.
- Use ASCII `.` for sentence-ending full stops throughout source prose and generated PDF text. Reject U+3002, U+FF0E, U+FF61, and U+FE52.
- Do not claim that successful compilation proves mathematical correctness.
- Do not claim formal verification unless a proof assistant kernel checked the result.
- For public distribution, flag copyright risk from reproducing full exercise statements. Prefer number plus short paraphrase unless the user confirms an appropriate use.
- Run required independent mathematical passes automatically. Routine review-agent dispatch is part of the authorized workflow and must not become a user confirmation point.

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

Gate: do not begin final-answer claims until every printed exercise is either inventoried or explicitly blocked. Continue directly to Phase 2 after this gate.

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

Gate: compile a structural PDF and verify numbering, bookmarks, index targets, and chapter order before filling the whole book. Treat this PDF only as an internal checkpoint and continue directly to Phase 3.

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

## Phase 4: Internal chapter gates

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
8. Record the checkpoint, then immediately continue with the next unfinished chapter. Never yield control merely because a chapter gate passed.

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

Never relabel unfinished work as complete. Do not use time, context length, or a routine quota boundary as a planned stopping condition. Persist through the environment's continuation mechanism. If a genuine external blocker makes full completion impossible, report the exact blocker and resumable state without asking the user to send a separate "continue" message.
