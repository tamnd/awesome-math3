# D9 Boolean Functions

This page in Vietnamese: [Tiếng Việt](../vi/volumes/D9-boolean-functions.md).

[Awesome Math 3.0](../README.md) / [Discrete mathematics](../shelves/D-discrete-mathematics.md) / D9

Graduate. Status: planned. Size: 350 pages.

## Before and after

Read first: [D4 Probabilistic Method](../volumes/D4-probabilistic-method.md).

Read next: [D24 Circuit and Proof Complexity](../volumes/D24-circuit-and-proof-complexity.md), [D25 Probabilistically Checkable Proofs](../volumes/D25-probabilistically-checkable-proofs.md).

## Why read it

A Boolean function on n bits has a Fourier expansion, and its coefficients tell you how stable the function is to noise, which bits matter, and how hard the function is to compute or to learn. This volume teaches that analysis and its uses in voting theory, random graphs and complexity.

**Milestone.** The majority is stablest theorem (Mossel, O'Donnell and Oleszkiewicz, 2010), proved by the invariance principle: among functions with small influences, majority is the most stable to noise.

## Start here

The books that most chapters of this volume cite.

- [Analysis of Boolean Functions](https://arxiv.org/abs/2105.10386) - Ryan O'Donnell, 2014, book (free), Cambridge University Press. [doi](https://doi.org/10.1017/CBO9781139814782). The main text of the volume, from Fourier expansion, influences and noise stability to hypercontractivity, the invariance principle and majority is stablest, with exercises.
- [Noise Sensitivity of Boolean Functions and Percolation](https://doi.org/10.1017/cbo9781139924160) - Christophe Garban and Jeffrey E. Steif, 2014, book, Cambridge University Press. Uses Fourier analysis of Boolean functions to prove noise sensitivity of crossing events in planar percolation, with hypercontractivity, randomized algorithms and the spectral sample.

## Chapters in the plan

1 The Fourier expansion on the cube; 2 Linearity testing; 3 Influences and the Poincaré inequality; 4 Degree, sensitivity and Huang's theorem; 5 Noise stability and Arrow's theorem; 6 Spectral concentration and learning; 7 Hypercontractivity; 8 The Kahn-Kalai-Linial theorem; 9 Friedgut's junta theorem; 10 Sharp thresholds: Russo-Margulis and Friedgut-Kalai; 11 Gaussian space and the invariance principle; 12 Majority is stablest.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Analysis of Boolean Functions](https://arxiv.org/abs/2105.10386) - Ryan O'Donnell, 2014, book (free), Cambridge University Press. [doi](https://doi.org/10.1017/CBO9781139814782). The main text of the volume, from Fourier expansion, influences and noise stability to hypercontractivity, the invariance principle and majority is stablest, with exercises.
- [Noise Sensitivity of Boolean Functions and Percolation](https://doi.org/10.1017/cbo9781139924160) - Christophe Garban and Jeffrey E. Steif, 2014, book, Cambridge University Press. Uses Fourier analysis of Boolean functions to prove noise sensitivity of crossing events in planar percolation, with hypercontractivity, randomized algorithms and the spectral sample.
- [Noise stability of functions with low influences: Invariance and optimality](https://doi.org/10.4007/annals.2010.171.295) - Elchanan Mossel, Ryan O'Donnell and others, 2010, article, Annals of Mathematics. Proves the invariance principle for low-degree polynomials and from it the majority is stablest theorem, the milestone of the volume.
- [Concentration on the Boolean hypercube via pathwise stochastic analysis](https://doi.org/10.1007/s00222-022-01135-8) - Ronen Eldan and Renan Gross, 2022, article, Inventiones Mathematicae. Proves a conjecture of Talagrand, a lower bound on the sum of square roots of the influences of a Boolean function in terms of its variance, by stochastic analysis on the cube.
- [Pseudorandom sets in Grassmann graph have near-perfect expansion](https://doi.org/10.4007/annals.2023.198.1.1) - Subhash Khot, Dor Minzer and others, 2023, article, Annals of Mathematics. Proves that sets in the Grassmann graph with no local structure expand almost fully, which completes the proof of the 2-to-2 games theorem.

## Sources in the plan

O'Donnell, Analysis of Boolean Functions (2014); Garban and Steif, Noise Sensitivity of Boolean Functions and Percolation (2014).

## People

The people whose works this volume cites most, and the people chosen for it.

- **Ryan O'Donnell** - Volumes: [D9](../volumes/D9-boolean-functions.md). Cited works: 2.

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [Pseudorandom sets in Grassmann graph have near-perfect expansion](https://doi.org/10.4007/annals.2023.198.1.1) - Subhash Khot, Dor Minzer and others, 2023, article, Annals of Mathematics. Proves that sets in the Grassmann graph with no local structure expand almost fully, which completes the proof of the 2-to-2 games theorem.
- [Concentration on the Boolean hypercube via pathwise stochastic analysis](https://doi.org/10.1007/s00222-022-01135-8) - Ronen Eldan and Renan Gross, 2022, article, Inventiones Mathematicae. Proves a conjecture of Talagrand, a lower bound on the sum of square roots of the influences of a Boolean function in terms of its variance, by stochastic analysis on the cube.

### Recent research in the plan

Huang (2019) proved the sensitivity conjecture with a two-page argument on signed adjacency matrices of the cube. Eldan and Gross (2022) proved Talagrand's conjecture on the sum of square roots of influences by stochastic analysis. The Kahn-Kalai conjecture was proved by Park and Pham (2022). Khot, Minzer and Safra (2018) used the analysis of functions on the Grassmann graph to prove the 2-to-2 games theorem. The Fourier entropy-influence conjecture and the Aaronson-Ambainis conjecture are open.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/Fourier/FiniteAbelian`; Boolean Fourier analysis and hypercontractivity have little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
