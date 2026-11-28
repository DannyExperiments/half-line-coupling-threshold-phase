# Reproducibility

From this directory with Python 3 and the standard library, run

    python3 -IB verification/phase_diagnostic.py > actual.txt
    diff -u receipts/phase-diagnostic.txt actual.txt
    shasum -a 256 -c SHA256SUMS.txt

The diagnostic reproduces 15 numerical errors for explicitly soluble Bessel-root models. It is a sanity check on the indexing and phase correction in those families. The general theorem follows from the analytic proof in proof/PROOF.md. See paper/BUILD.md for manuscript typesetting. The optional GIF rebuild uses Pillow and a TrueType font as documented in figures/README.md.
