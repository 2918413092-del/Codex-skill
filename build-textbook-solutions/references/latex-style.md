# LaTeX Style Standard

## Runtime and fonts

- Prefer LuaLaTeX or XeLaTeX for Chinese and multilingual books.
- Inspect the installed runtime and fonts before selecting a font.
- Prefer TeX Live bundled Fandol fonts for a portable Chinese default.
- Use `ctexbook`, UTF-8, A4, one-sided layout unless the user requests otherwise.
- Make the release build fail when invoked with an unsupported engine.
- Never assume a commercial or system font is installed.

## Page design

- Use a white page with black, dark gray, and at most one muted accent color.
- Use approximately 2.2 to 2.5 cm margins and a readable five-size or small-four-size body.
- Use approximately 1.25 to 1.35 line spacing.
- Keep paragraph spacing compact and formula spacing moderate.
- Put only the chapter name in the header and the page number in the footer.
- Keep chapter titles restrained. Avoid oversized bars, dashboards, cards, gradients, or report-like panels.
- Allow proofs and solutions to break naturally across pages.
- Use boxes only for errata, warnings, or exceptional notes.

## Problem layout

Use this visible structure:

```text
习题 1. 题目正文.

解. 证明正文.
```

- Make `习题 1.` bold or dark, without a full-width background.
- Make `解.` bold and continue the solution naturally.
- Separate problems using vertical space and optionally a thin gray rule.
- Do not force ordinary short exercises onto new pages.
- Use `needspace` only to prevent orphan headings, not to keep a whole proof together.
- Do not wrap ordinary problems or solutions in `tcolorbox`, `minipage`, or `parbox`.

## Links and identifiers

- Use stable labels such as `ex:c03-e017` and `sol:c03-e017`.
- Use `hyperref`, `bookmark`, and `cleveref`.
- Keep the main contents list at chapter and section level.
- Add a separate clickable exercise index.
- Link the exercise heading to its solution and `解.` back to the exercise.
- Use low-saturation link color and no colored border.
- Do not display “查看解答”, “返回题目”, or button-like navigation.

## Chapter openings

- Show the chapter title.
- Add a short scope statement.
- List textbook sections as ordinary text when useful.
- Do not use a gray dashboard card or colored title bar.

## Pagination

- Prefer natural pagination first.
- Fix isolated tails using local display spacing, `Needspace`, or a small scoped `\enlargethispage`.
- Never allow content to overlap the footer.
- Re-render both affected pages after every pagination adjustment.
- Do not alter formulas or proof logic merely to fit a page.

## Required output structure

Keep global formatting in `config/`, metadata in one file, front matter in `frontmatter/`, chapters in `chapters/`, and exercise content in `exercises/`. Keep generated PDF and source archives under `output/`.
