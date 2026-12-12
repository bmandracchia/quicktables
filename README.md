# quicktables v0.4.0

**Scientific tables with a short LaTeX interface, built directly on PGFPlotsTable.**

QuickTables delegates data parsing, numeric formatting, sorting, column creation, and typesetting to PGFPlotsTable. It adds themes, automatic numeric/string classification, and a few small presentation shortcuts. The default **classic** theme is booktabs with light-gray alternating body rows and an uncolored header. Document fonts are inherited.

## Install

Copy `quicktables.sty` and `quicktables-themes.code.tex` beside your `.tex` file (or into a local TEXMF tree):

```latex
\documentclass{article}
\usepackage{quicktables}
\begin{document}
\quicktab[col sep=comma]{materials.csv}
\end{document}
```

Requires PGFPlotsTable, booktabs, colortbl, xcolor (loaded by dependencies), and LaTeX 2020-10-01 or later. pdfLaTeX and LuaLaTeX are supported. No shell escape, external processing, or separate parser is required.

## Four commands

```latex
\quicktab[options]{data}               % nonfloating table
\quicktable[placement][options]{data}  % floating table; default htbp
\qtread[read-options]{data}\mydata    % exact alias of \pgfplotstableread
\qtset{options}                        % set defaults for future QuickTables commands
```

`mode=auto` distinguishes numeric and text columns. Numeric-looking identifiers may lose leading zeros: mark those columns `string type`. `mode=native` bypasses classification. **There are no QuickTables alignment keys.** For explicit column alignment, use native PGFPlotsTable keys such as `columns/Material/.style={string type,column type=l}`. For table placement use the surrounding LaTeX environment.

## Examples

```latex
% New calculated column (native create col/expr)
\quicktab[columns={level,dof,per_dof},
  calc/per_dof={\thisrow{error1}/\thisrow{dof}},
  columns/per_dof/.style={column name={Error / DOF},sci,precision=2}
]{convergence.dat}

% Preprocess the displayed value of an existing column
\quicktab[columns={level,error1},
  preproc/error1={1e6*##1}
]{convergence.dat}

% Numeric conditional formatting
\quicktab[columns={level,error1},
  format if/error1={<0.001}{bg=green!16,text=green!45!black,bold}
]{convergence.dat}

% Maximum-normalized data bars with numbers to the left
\quicktab[columns={level,info},
  bar/info={color=teal!55,width=30mm,height=1.5ex,
    show value=true,value position=left,value width=12mm}
]{convergence.dat}
```

The `bar/<column>` key also supports value position `right` (default), or bar-only output with `show value=false` (default). The column title is centered across the full width of the graphic cell. Nonnegative values are normalized to the largest column value; zero/negative inputs produce an empty bar in this release.

`format if/<column>={<comparison>}{<format>}` supports numeric `<`, `<=`, `>`, `>=`, `==`, `!=` comparisons and `bg`, `text`, `bold`, `italic` formatting. Conditions operate on preprocessed values, before final numeric printing. `calc` operates on source values, *not* on another column's displayed preprocessing.

### Themes

`classic` (default), `booktabs`, `plain`, `none`, `striped`, `lined`, `grid`, `textbook`, `modern`. Adjust header colors, stripe colors, rule visibility, line colors/widths, row stretch and padding with QuickTables appearance keys. Native PGFPlotsTable keys are passed through as usual.

A column header containing commas is valid in a data file, but protect its name when using the native comma-separated `columns` option, e.g. `columns={level,{grad(log(dof),log(error2))}}`.

## Documentation

- **PDF:** `docs/manual.pdf`
- **HTML:** `docs/index.html` / `docs/quicktables-manual.html`
- **Editable source:** `docs/manual.tex`
- **Editorial appearance:** `docs/editorial.sty`, `docs/editorial.css`, `docs/editorial.js`
- **27 compilable examples:** `docs/examples/`
- **Data:** `docs/convergence.dat`, `docs/materials.csv`

The PDF and Lwarp HTML editions share the same example definitions and use the provided QuickPlots editorial template, replacing its red accent with muted teal (`#426E6B`). The original 2008 convergence dataset is explicitly identified as fictional.

From `docs/`, build the manual without any custom conversion code:

```sh
export TEXINPUTS=..:
pdflatex manual.tex
pdflatex manual.tex
lwarpmk html
lwarpmk limages
```

On Windows PowerShell, use `$env:TEXINPUTS = '..;'`. Lwarp and its usual Poppler utilities are needed to regenerate HTML SVGs. Precompiled PDF/HTML/SVG files are included so **GitHub Pages** can publish directly from **main → /docs**, without GitHub Actions. If you rebuild after changing examples, use `lwarpmk cleanlimages` before `lwarpmk limages` to refresh SVGs.

## Testing

Run `python3 tests/run_tests.py` from the repository root. Tests compile on pdfLaTeX and LuaLaTeX when both engines are installed; the script also compiles stand-alone documentation examples. A complete visual compatibility audit of all native PGFPlotsTable keys has not been performed.

## Licensing

MIT was discussed as a possible license but has not yet been approved. No license grant is included in this development archive. Confirm a license before publishing.
