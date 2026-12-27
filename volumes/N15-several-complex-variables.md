# N15 Several Complex Variables

This page in Vietnamese: [Tiếng Việt](../vi/volumes/N15-several-complex-variables.md).

[Awesome Math 3.0](../README.md) / [Analysis](../shelves/N-analysis.md) / N15

Graduate. Status: planned. Size: 400 pages.

## Before and after

Read first: [N5 Complex Analysis](../volumes/N5-complex-analysis.md), [N7 Functional Analysis](../volumes/N7-functional-analysis.md), [G4 Manifolds](../volumes/G4-manifolds.md).

Read next: [N50 Pluripotential Theory and Complex Monge-Ampère Equations](../volumes/N50-pluripotential-theory-complex-monge-ampere.md), [G29 Singularities](../volumes/G29-singularities.md).

## Why read it

In two or more complex variables, new things happen: a function holomorphic on a shell extends to the whole ball, and only special domains carry functions that cannot extend. This volume explains which domains these are and gives the L^2 method for the ∂̄-equation, a main tool of complex geometry.

**Milestone.** Hörmander's L^2 existence theorem for the ∂̄-equation on pseudoconvex domains, with the solution of the Levi problem.

## Start here

The books that most chapters of this volume cite.

- [Function Theory of Several Complex Variables](https://doi.org/10.1090/chel/340) - Steven G. Krantz, 2001, book, AMS Chelsea Publishing. A long text with integral formulas, the d-bar problem, the d-bar Neumann problem, the boundary behaviour of holomorphic functions and biholomorphic maps; this edition reprints the 1992 second edition with corrections.
- **An Introduction to Complex Analysis in Several Variables** - Lars Hörmander, 1990, book, North-Holland. Builds the theory of several complex variables on L2 estimates for the d-bar operator, with domains of holomorphy, pseudoconvexity, Stein manifolds and coherent analytic sheaves.
- [Holomorphic Functions and Integral Representations in Several Complex Variables](https://doi.org/10.1007/978-1-4757-1918-5) - R. Michael Range, 1986, book, Springer. Solves the Levi problem and the d-bar equation with explicit integral formulas of Cauchy-Fantappiè type, and gives history and many exercises.

## Chapters in the plan

1 Holomorphic functions of several variables and Cauchy's formula on polydiscs; 2 The Hartogs extension phenomenon; 3 Domains of holomorphy and holomorphic convexity; 4 Plurisubharmonic functions and pseudoconvexity; 5 The ∂̄-equation and Hörmander's L^2 estimates; 6 The Levi problem; 7 The Weierstrass preparation theorem and local rings; 8 Analytic sets; 9 Coherent sheaves and Oka's theorem; 10 Stein manifolds and Cartan's theorems A and B; 11 The Bergman kernel and CR geometry; 12 The Ohsawa-Takegoshi extension theorem.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Holomorphic Functions and Integral Representations in Several Complex Variables](https://doi.org/10.1007/978-1-4757-1918-5) - R. Michael Range, 1986, book, Springer. Solves the Levi problem and the d-bar equation with explicit integral formulas of Cauchy-Fantappiè type, and gives history and many exercises.
- **An Introduction to Complex Analysis in Several Variables** - Lars Hörmander, 1990, book, North-Holland. Builds the theory of several complex variables on L2 estimates for the d-bar operator, with domains of holomorphy, pseudoconvexity, Stein manifolds and coherent analytic sheaves.
- [Function Theory of Several Complex Variables](https://doi.org/10.1090/chel/340) - Steven G. Krantz, 2001, book, AMS Chelsea Publishing. A long text with integral formulas, the d-bar problem, the d-bar Neumann problem, the boundary behaviour of holomorphic functions and biholomorphic maps; this edition reprints the 1992 second edition with corrections.

## Sources in the plan

Hörmander, *An Introduction to Complex Analysis in Several Variables* (3rd edition, 1990); Krantz, *Function Theory of Several Complex Variables* (2nd edition, 1992); Range, *Holomorphic Functions and Integral Representations in Several Complex Variables* (1986).

### Recent research in the plan

Błocki (Inventiones, 2013) proved the Suita conjecture in the plane case with the ∂̄-method. Guan and Zhou (Annals of Mathematics, 2015) proved the Ohsawa-Takegoshi theorem with the optimal constant, and also proved Demailly's strong openness conjecture (2015). Berndtsson (Annals of Mathematics, 2009) proved the positivity of direct image bundles.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/Analytic` (power series in several variables); little support for Hartogs extension, plurisubharmonic functions and pseudoconvexity.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
