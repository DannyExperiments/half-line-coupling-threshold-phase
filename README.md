# The two-term half-line coupling-threshold law

[![Repository verification](https://github.com/DannyExperiments/half-line-coupling-threshold-phase/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/half-line-coupling-threshold-phase/actions/workflows/verify.yml)
[![Bessel model diagnostic](https://github.com/DannyExperiments/half-line-coupling-threshold-phase/actions/workflows/diagnostics.yml/badge.svg)](https://github.com/DannyExperiments/half-line-coupling-threshold-phase/actions/workflows/diagnostics.yml)
[![Partial Lean check · phase index](https://github.com/DannyExperiments/half-line-coupling-threshold-phase/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/half-line-coupling-threshold-phase/actions/workflows/lean.yml)
[![PDF build](https://github.com/DannyExperiments/half-line-coupling-threshold-phase/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/half-line-coupling-threshold-phase/actions/workflows/pdf.yml)
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24636595-blue)](https://doi.org/10.5281/zenodo.24636595)

Proof for catalog Q3090. Let κₙ be the coupling at which the n-th negative eigenvalue of the Dirichlet half-line operator −d²/dx²−κV first appears. For a positive C² potential with the power laws and derivative bounds of Bjerg's Assumptions 2.1, the theorem gives

**√κₙ S/π = n + 1/(4+2α) − 1/(4+2β) − 1/2 + o(1)**,

where S = ∫₀∞√V, α > −2 is the exponent at the origin, and β < −2 is the exponent at infinity. The compact energy form identifies the thresholds. The continuous inward angles sum to nπ at the n-th threshold. Scaled Bessel models give the two order-one phase contributions.

![Guide showing the two inward phases and their matching point](figures/guide.gif)

- [Full proof](proof/PROOF.md)
- [Paper PDF](paper/main.pdf) and [source](paper/main.tex)
- [Independent proof and priority audit](audits/PRIORITY_AND_MATHEMATICS.md)
- [Replay](REPRODUCIBILITY.md) and [partial Lean check of the phase strip index](formalization/README.md)
- [Scope and status](STATUS.md)

The exact target is Conjecture 5.5 on printed p. 109. Bjerg–Solovej's Theorem 3.19 and preceding phase formula give the one-sided oscillatory profile under the same assumptions. The threshold argument fixes the absolute index and covers the endpoint exponents in the conjecture. [Original conjecture](https://www.math.ku.dk/bibliotek/arkivet/phd-theses/phd24ab.pdf#page=117) · [Closest published predecessor](https://doi.org/10.1007/s00220-025-05418-y)

Internally reviewed, not peer reviewed.
