# D9 Boolean Functions

[Awesome Math 3.0](../README.md) / [Discrete mathematics](../shelves/D-discrete-mathematics.md) / D9

Graduate. Status: planned. Size: 350 pages.

## Before and after

Read first: [D4 Probabilistic Method](../volumes/D4-probabilistic-method.md).

Read next: [D24 Circuit and Proof Complexity](../volumes/D24-circuit-and-proof-complexity.md), [D25 Probabilistically Checkable Proofs](../volumes/D25-probabilistically-checkable-proofs.md).

## Why read it

A Boolean function on n bits has a Fourier expansion, and its coefficients tell you how stable the function is to noise, which bits matter, and how hard the function is to compute or to learn. This volume teaches that analysis and its uses in voting theory, random graphs and complexity.

**Milestone.** The majority is stablest theorem (Mossel, O'Donnell and Oleszkiewicz, 2010), proved by the invariance principle: among functions with small influences, majority is the most stable to noise.

## Chapters in the plan

1 The Fourier expansion on the cube; 2 Linearity testing; 3 Influences and the Poincaré inequality; 4 Degree, sensitivity and Huang's theorem; 5 Noise stability and Arrow's theorem; 6 Spectral concentration and learning; 7 Hypercontractivity; 8 The Kahn-Kalai-Linial theorem; 9 Friedgut's junta theorem; 10 Sharp thresholds: Russo-Margulis and Friedgut-Kalai; 11 Gaussian space and the invariance principle; 12 Majority is stablest.

## Sources in the plan

O'Donnell, Analysis of Boolean Functions (2014); Garban and Steif, Noise Sensitivity of Boolean Functions and Percolation (2014).

### Recent research in the plan

Huang (2019) proved the sensitivity conjecture with a two-page argument on signed adjacency matrices of the cube. Eldan and Gross (2022) proved Talagrand's conjecture on the sum of square roots of influences by stochastic analysis. The Kahn-Kalai conjecture was proved by Park and Pham (2022). Khot, Minzer and Safra (2018) used the analysis of functions on the Grassmann graph to prove the 2-to-2 games theorem. The Fourier entropy-influence conjecture and the Aaronson-Ambainis conjecture are open.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/Fourier/FiniteAbelian`; Boolean Fourier analysis and hypercontractivity have little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
