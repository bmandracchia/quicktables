# Changelog

## 0.4.0 — 2026-12-12

- Removed `align`, `valign`, and `column align`; native LaTeX/PGFPlotsTable column formatting remains available.
- Added `calc/<column>` as a shorthand for `create on use/<column>` with `create col/expr`.
- Added `preproc/<column>` as a shorthand for native `preproc/expr`.
- Added `format if/<column>={<comparison>}{<style>}` for numeric cell background, text color, bold, and italic emphasis.
- Added `bar/<column>` with column-maximum normalization and optional values before or after the bar. Numeric labels have a fixed width, with the column title centered over the combined area. No overlay mode.
- Fixed automatic column classification for headers containing commas and other punctuation; native `columns={...}` lists still require braces around a comma-containing name.
- Replaced documentation presentation with the user-supplied QuickPlots editorial template, with muted teal accents. Rewrote explanatory text and introduced the fictional 2008 convergence dataset as the main advanced worked example.
- Corrected the `grid` theme demonstration to rely on `theme=grid` rather than manually inserting vertical rules.
- Added 27 canonical compiled documentation examples with downloadable LaTeX source, a static Lwarp HTML edition, and additional compilation tests.

## 0.3.0 — 2026-12-11

- Renamed `booktabs-striped` to `classic` and made `classic` the default; used nine themes and improved documentation styling.

## 0.2.0–0.2.1 — 2026-12-11

- Added automatic numeric/string classification, appearance settings and a striped booktabs variant.

## 0.1.0 — 2026-12-11

- Initial table, data-loader, settings and theme interface.
