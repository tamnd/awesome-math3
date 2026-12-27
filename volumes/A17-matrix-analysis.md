# A17 Matrix Analysis

This page in Vietnamese: [Tiếng Việt](../vi/volumes/A17-matrix-analysis.md).

[Awesome Math 3.0](../README.md) / [Algebra](../shelves/A-algebra.md) / A17

Graduate. Status: planned. Size: 400 pages.

## Before and after

Read first: [A2 Advanced Linear Algebra](../volumes/A2-advanced-linear-algebra.md), [N3 Real Analysis](../volumes/N3-real-analysis.md).

## Why read it

If you know the eigenvalues of $A$ and of $B$, what can you say about those of $A + B$? Questions of this kind run through numerical analysis, quantum information, statistics and combinatorics. This volume gives the inequalities, the majorization theory and the interlacing arguments that answer them, up to the solution of Horn's problem and the method behind the Kadison-Singer theorem.

**Milestone.** The solution of Horn's problem: the possible eigenvalues of $A + B$ for Hermitian $A$ and $B$ with given spectra are exactly those that satisfy Horn's inequalities (Klyachko, 1998; Knutson and Tao, 1999).

## Start here

The books that most chapters of this volume cite.

- [Positive Definite Matrices](https://doi.org/10.1515/9781400827787) - Rajendra Bhatia, 2009, book, Princeton University Press. Treats positive maps, matrix means and the Riemannian geometry of the cone of positive definite matrices, the sequel to the author's Matrix Analysis.

## Chapters in the plan

1 Unitary similarity, the Schur form and normal matrices; 2 Variational principles and Weyl's inequalities; 3 Majorization and doubly stochastic matrices; 4 The Schur-Horn theorem and Lidskii's theorem; 5 Unitarily invariant norms; 6 Perturbation of eigenvalues and eigenvectors: Bauer-Fike and Davis-Kahan; 7 Positive semidefinite matrices, Schur products and the Loewner order; 8 Matrix monotone and matrix convex functions; 9 Totally positive matrices; 10 Horn's problem and the saturation theorem; 11 Real stable polynomials and interlacing families; 12 The Marcus-Spielman-Srivastava theorem.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Positive Definite Matrices](https://doi.org/10.1515/9781400827787) - Rajendra Bhatia, 2009, book, Princeton University Press. Treats positive maps, matrix means and the Riemannian geometry of the cone of positive definite matrices, the sequel to the author's Matrix Analysis.
- [Interlacing families I: Bipartite Ramanujan graphs of all degrees](https://doi.org/10.4007/annals.2015.182.1.7) - Adam W. Marcus, Daniel A. Spielman and others, 2015, article (free), Annals of Mathematics. Introduces the method of interlacing families of real-rooted polynomials and uses it to show that bipartite Ramanujan graphs of every degree exist.
- [Interlacing families II: Mixed characteristic polynomials and the Kadison-Singer problem](https://doi.org/10.4007/annals.2015.182.1.8) - Adam W. Marcus, Daniel A. Spielman and others, 2015, article (free), Annals of Mathematics. Solves the Kadison-Singer problem with bounds on the roots of mixed characteristic polynomials, an argument that uses only linear algebra and real-rooted polynomials.

## Sources in the plan

Horn and Johnson, Matrix Analysis (2013); Bhatia, Matrix Analysis (1997); Bhatia, Positive Definite Matrices (2007).

## People

The people whose works this volume cites most, and the people chosen for it.

- **Adam W. Marcus** - Volumes: [A17](../volumes/A17-matrix-analysis.md), [D22](../volumes/D22-spectral-graph-theory.md). Cited works: 2.
- **Daniel A. Spielman** - Volumes: [A17](../volumes/A17-matrix-analysis.md), [D5](../volumes/D5-coding-theory.md), [D22](../volumes/D22-spectral-graph-theory.md), [P8](../volumes/P8-high-dimensional-probability.md), [C4](../volumes/C4-optimization.md). Cited works: 8.
- **Nikhil Srivastava** - Volumes: [A17](../volumes/A17-matrix-analysis.md), [D22](../volumes/D22-spectral-graph-theory.md), [P8](../volumes/P8-high-dimensional-probability.md). Cited works: 4.

### Recent research in the plan

Interlacing families and the existence of bipartite Ramanujan graphs of every degree, and the proof of the Kadison-Singer conjecture (Marcus, Spielman and Srivastava, 2015); Huang's proof of the sensitivity conjecture (2019) by Cauchy interlacing; matrix concentration inequalities (Tropp, 2012) and their sharp forms by free probability (Bandeira, Boedihardjo and van Handel, 2023); multivariate trace inequalities for quantum information.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/LinearAlgebra/Matrix` (`PosDef.lean`, `Hermitian.lean`), `Mathlib/Analysis/Matrix` (`Spectrum.lean`, `PosDef.lean`, `Order.lean`, `Normed.lean`, `HermitianFunctionalCalculus.lean`), `Mathlib/Analysis/CStarAlgebra`.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
