# A17 Matrix Analysis

[Awesome Math 3.0](../README.md) / [Algebra](../shelves/A-algebra.md) / A17

Graduate. Status: planned. Size: 400 pages.

## Before and after

Read first: [A2 Advanced Linear Algebra](../volumes/A2-advanced-linear-algebra.md), [N3 Real Analysis](../volumes/N3-real-analysis.md).

## Why read it

If you know the eigenvalues of $A$ and of $B$, what can you say about those of $A + B$? Questions of this kind run through numerical analysis, quantum information, statistics and combinatorics. This volume gives the inequalities, the majorization theory and the interlacing arguments that answer them, up to the solution of Horn's problem and the method behind the Kadison-Singer theorem.

**Milestone.** The solution of Horn's problem: the possible eigenvalues of $A + B$ for Hermitian $A$ and $B$ with given spectra are exactly those that satisfy Horn's inequalities (Klyachko, 1998; Knutson and Tao, 1999).

## Chapters in the plan

1 Unitary similarity, the Schur form and normal matrices; 2 Variational principles and Weyl's inequalities; 3 Majorization and doubly stochastic matrices; 4 The Schur-Horn theorem and Lidskii's theorem; 5 Unitarily invariant norms; 6 Perturbation of eigenvalues and eigenvectors: Bauer-Fike and Davis-Kahan; 7 Positive semidefinite matrices, Schur products and the Loewner order; 8 Matrix monotone and matrix convex functions; 9 Totally positive matrices; 10 Horn's problem and the saturation theorem; 11 Real stable polynomials and interlacing families; 12 The Marcus-Spielman-Srivastava theorem.

## Sources in the plan

Horn and Johnson, Matrix Analysis (2013); Bhatia, Matrix Analysis (1997); Bhatia, Positive Definite Matrices (2007).

### Recent research in the plan

Interlacing families and the existence of bipartite Ramanujan graphs of every degree, and the proof of the Kadison-Singer conjecture (Marcus, Spielman and Srivastava, 2015); Huang's proof of the sensitivity conjecture (2019) by Cauchy interlacing; matrix concentration inequalities (Tropp, 2012) and their sharp forms by free probability (Bandeira, Boedihardjo and van Handel, 2023); multivariate trace inequalities for quantum information.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/LinearAlgebra/Matrix` (`PosDef.lean`, `Hermitian.lean`), `Mathlib/Analysis/Matrix` (`Spectrum.lean`, `PosDef.lean`, `Order.lean`, `Normed.lean`, `HermitianFunctionalCalculus.lean`), `Mathlib/Analysis/CStarAlgebra`.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
