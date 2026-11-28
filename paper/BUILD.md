# Manuscript build

Run from this directory with AMS-LaTeX and BibTeX available.

    latexmk -pdf -halt-on-error main.tex

For a local offline Tectonic build, use the already available TeX bundle.

    tectonic -X compile --only-cached --bundle "$TEX_BUNDLE" main.tex

The checked-in PDF was built with the latter method. Its build receipt is in ../receipts/pdf-build.txt.
