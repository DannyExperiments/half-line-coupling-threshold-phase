# Q3090 independent proof and prior-work check

**Verdict.** High confidence in the proof and exact source match. The closest published predecessor already establishes the one-sided phase under the same potential assumptions. Moderate confidence that the explicit full-index threshold theorem has no earlier publication, based on the targeted search. Priority remains open.

## Exact question

August Bjerg's 2024 University of Copenhagen thesis, Conjecture 5.5, printed p. 109 (PDF page 117), asks for the asymptotics of the increasing coupling thresholds κₙ(V) = inf{κ > 0 ∶ the Dirichlet operator −d²/dx²−κV has at least n strictly negative eigenvalues}. For S = ∫₀∞√V, the conjecture states

    √κₙ S/π = n + 1/(4+2α) − 1/(4+2β) − 1/2 + o(1).

The radial profile assumptions are strict positivity, C² smoothness on (0,∞), positive asymptotic coefficients in V(x) ∼ C₀x^α at zero and V(x) ∼ C∞x^β at infinity, with finite α > −2 > β, and the corresponding big-O bounds on x|V′| and x²|V″|. These are printed p. 25 (PDF page 33). The distinct rapid-decay extension, Conjecture 5.9, is outside this packet. [Exact conjecture](https://www.math.ku.dk/bibliotek/arkivet/phd-theses/phd24ab.pdf#page=117) · [Exact assumptions](https://www.math.ku.dk/bibliotek/arkivet/phd-theses/phd24ab.pdf#page=33) · [Remark 5.8 and adjacent conjecture](https://www.math.ku.dk/bibliotek/arkivet/phd-theses/phd24ab.pdf#page=122)

## Checked phase diagram

    0                         x_*                        ∞   physical coordinate
    u_L ~ x  ─── inward ─────► │ ◄───── inward ─── u_R ~ 1
    0                         t_*                        S   action coordinate
    ν_L = 1/(α+2)             │                  ν_R = −1/(β+2)
    Θ_L = kt_* − πν_L/2 + π/4 │ Θ_R = k(S−t_*) − πν_R/2 + π/4
    At κ = κₙ, Θ_L + Θ_R = nπ exactly before taking the phase asymptotics.

I checked the threshold correspondence using the Hilbert–Schmidt operator with kernel √V(x)1_{s<x}, density of compactly supported Dirichlet derivatives, and the fact that the normalized bounded branch at infinity lies in the derivative energy space. The other branch grows linearly and violates the O(√x) energy bound. Negative index counts eigenvalues strictly below zero, while equality at a simple reciprocal eigenvalue makes a threshold. The κ derivative of each inward angle has positive sign, and their sum at κ=0 lies strictly between 0 and π. This fixes the first crossing and all subsequent crossings, including matching at a zero.

I checked the Liouville potential sign, scale k=√κ, Kelvin inversion α̃=−4−β, action reversal, and both Bessel orders. Uniform local convergence of the first scaled derivative follows from the second derivative bound and locally uniform convergence of the profile. The proof requires only an O(t⁻²) estimate on the transformed potential for free propagation beyond R/k, so its error is O(1/R) in the successive limits k→∞ and R→∞. Anchoring the model phase at the m-th positive zero of Jν fixes the integer in the phase. A direct sign and index check is V(x)=(1+x)⁻⁴, where t=x/(1+x), S=1 and Q=0. The two selected branches correspond to Dirichlet endpoints in action coordinates, giving κₙ=(nπ)² and predicted phase correction zero. [NIST DLMF Bessel-zero expansion](https://dlmf.nist.gov/10.21.E19)

## Closest sources and attribution

- Bjerg and Solovej, *Periodicity of Atomic Structure in a Thomas-Fermi Mean-Field Model*, CMP 406 (2025), article 258. Proposition 3.15, Eq. (39), the displayed phase immediately before Theorem 3.19, and Theorem 3.19 cover the one-sided Bessel/Liouville–Green profile under the same Assumptions 2.1, also allowing nonzero angular momentum. For ℓ=0 the phase shown there is cos(kt−πν_L/2−π/4), equivalent to the sine phase in the packet. Kelvin inversion supplies the analogous right-hand profile. The published scalar profile is expressed up to proportionality. Conjecture 5.5 still requires the absolute angle lift and identification of its nπ crossing with the n-th strictly negative eigenvalue threshold. This publication should be added as the principal predecessor. [Published article](https://doi.org/10.1007/s00220-025-05418-y)
- Bjerg's thesis §5.2 already derives the conjectured constant modulo an integer in a restricted scattering-length regime, treats an explicit piecewise-power example with full indexing, and anticipates right Jost matching through Wronskians and fixing the integer by the Bessel zero count. The contribution of the packet is to execute the full argument across the stated range, including −3 ≤ β < −2. [Thesis §5.2](https://www.math.ku.dk/bibliotek/arkivet/phd-theses/phd24ab.pdf#page=120)
- Bjerg's 2024 short Weyl-law paper treats the same threshold indexing on a bounded interval with V positive and bounded away from zero. It gives an O(1/n) error there. [Author preprint](https://arxiv.org/abs/2403.05137)
- Guliyev's two-ended inverse-square analysis applies to a restricted family of inverse-square coefficients and an L² regular remainder. Kostenko–Sakhnovich–Teschl provide precise eigenvalue information for a single perturbed Bessel endpoint with xq ∈ L¹, and Kostenko–Teschl's Weyl-function paper also assumes xq ∈ L¹. The derivative bounds here allow order t⁻² oscillations in the Liouville potential and do not supply these remainder hypotheses. For example a factor 1+(log x)⁻² sin((log x)²) on an exact power, for sufficiently small x, preserves the assumptions while the normalized second derivative retains order-one oscillations. [Guliyev](https://doi.org/10.1093/qmath/haad004) · [Kostenko–Sakhnovich–Teschl](https://arxiv.org/abs/1004.4175) · [Kostenko–Teschl](https://arxiv.org/abs/1008.1526)

Targeted searches by author, thesis and conjecture title, coupling-threshold variants, and singular weighted Sturm–Liouville asymptotics did not locate a prior statement of the exact full-index result. The report assesses the written proof. Numerical checks are unnecessary for the stated deductions.
