# Regression tests

Run `python3 tests/run_tests.py` from the repository root. It compiles the baseline smoke, native interoperability, auto-classification, feature and edge-case tests with pdfLaTeX and LuaLaTeX (when installed). It also compiles eight representative standalone manual examples.

`tests/convergence.dat` is the same fictional 2008 data used in the manual. For a full documentation check, compile all 27 examples under `docs/examples` with `TEXINPUTS=..:` from the `docs/` directory.

Generated PDFs, `.aux` files and logs in `tests/.build/` are not part of the public release.
