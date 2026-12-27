# C15 General Relativity

This page in Vietnamese: [Tiếng Việt](../vi/volumes/C15-general-relativity.md).

[Awesome Math 3.0](../README.md) / [Computation and applications](../shelves/C-computation-and-applications.md) / C15

Graduate. Status: planned. Size: 400 pages.

## Before and after

Read first: [G8 Riemannian Geometry](../volumes/G8-riemannian-geometry.md), [N9 Partial Differential Equations](../volumes/N9-partial-differential-equations.md).

Read next: [C40 Black Hole Stability](../volumes/C40-black-hole-stability.md).

## Why read it

General relativity describes gravity as the curvature of a Lorentzian manifold. This volume teaches the geometry, the exact solutions and the causal theory, and it treats the Einstein equations as a well-posed hyperbolic system.

**Milestone.** Local well-posedness of the Einstein equations (Choquet-Bruhat 1952) and the existence of a maximal globally hyperbolic development (Choquet-Bruhat and Geroch 1969).

## Start here

The books that most chapters of this volume cite.

- [The Cauchy Problem in General Relativity](https://doi.org/10.4171/053) - Hans Ringström, 2009, book, European Mathematical Society. A text that proves local existence for the Einstein equations from the theory of nonlinear wave equations and builds the maximal globally hyperbolic development.
- [General Relativity and the Einstein Equations](https://doi.org/10.1093/acprof:oso/9780199230723.001.0001) - Yvonne Choquet-Bruhat, 2008, book, Oxford University Press. A monograph by the founder of the Cauchy problem in general relativity, on the constraint equations, local well-posedness and the global hyperbolicity of solutions.
- [General Relativity](https://doi.org/10.7208/chicago/9780226870373.001.0001) - Robert M. Wald, 1984, book, University of Chicago Press. A graduate text, with Lorentzian geometry, the Schwarzschild and Kerr solutions, cosmology, causal structure, the singularity theorems and the initial value formulation.
- [The Large Scale Structure of Space-Time](https://doi.org/10.1017/CBO9780511524646) - S. W. Hawking and G. F. R. Ellis, 1973, book, Cambridge University Press. The monograph on the global causal structure of space-time, with full proofs of the singularity theorems of Penrose and Hawking and the Cauchy problem.

## Chapters in the plan

1 Special relativity; 2 Lorentzian geometry; 3 The Einstein equations; 4 The Schwarzschild solution; 5 The Kerr solution; 6 Cosmology and the FLRW models; 7 Causal structure; 8 The singularity theorems of Penrose and Hawking; 9 The constraint equations; 10 The Cauchy problem; 11 Gravitational waves; 12 The stability of Minkowski space in outline.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [The Large Scale Structure of Space-Time](https://doi.org/10.1017/CBO9780511524646) - S. W. Hawking and G. F. R. Ellis, 1973, book, Cambridge University Press. The monograph on the global causal structure of space-time, with full proofs of the singularity theorems of Penrose and Hawking and the Cauchy problem.
- [General Relativity](https://doi.org/10.7208/chicago/9780226870373.001.0001) - Robert M. Wald, 1984, book, University of Chicago Press. A graduate text, with Lorentzian geometry, the Schwarzschild and Kerr solutions, cosmology, causal structure, the singularity theorems and the initial value formulation.
- [General Relativity and the Einstein Equations](https://doi.org/10.1093/acprof:oso/9780199230723.001.0001) - Yvonne Choquet-Bruhat, 2008, book, Oxford University Press. A monograph by the founder of the Cauchy problem in general relativity, on the constraint equations, local well-posedness and the global hyperbolicity of solutions.
- [The Cauchy Problem in General Relativity](https://doi.org/10.4171/053) - Hans Ringström, 2009, book, European Mathematical Society. A text that proves local existence for the Einstein equations from the theory of nonlinear wave equations and builds the maximal globally hyperbolic development.
- [The global non-linear stability of the Kerr-de Sitter family of black holes](https://doi.org/10.4310/ACTA.2018.v220.n1.a1) - Peter Hintz and András Vasy, 2018, article (free), Acta Mathematica. The paper that proves the nonlinear stability of slowly rotating Kerr-de Sitter black holes for the Einstein equations with a positive cosmological constant.
- [The linear stability of the Schwarzschild solution to gravitational perturbations](https://doi.org/10.4310/ACTA.2019.v222.n1.a1) - Mihalis Dafermos, Gustav Holzegel and others, 2019, article (free), Acta Mathematica. The paper that proves that solutions of the linearized Einstein equations around Schwarzschild decay to a linearized Kerr solution plus a pure gauge part.

## Sources in the plan

Wald, *General Relativity* (1984); Hawking and Ellis, *The Large Scale Structure of Space-Time* (1973); Choquet-Bruhat, *General Relativity and the Einstein Equations* (2009); Ringström, *The Cauchy Problem in General Relativity* (2009).

### Recent research in the plan

Klainerman and Szeftel, with Giorgi (2022), proved the nonlinear stability of Kerr for small angular momentum. Hintz and Vasy (2018) proved the stability of Kerr-de Sitter for small angular momentum. Dafermos, Holzegel and Rodnianski (2019) proved the linear stability of Schwarzschild. Dafermos and Luk (2017) proved the C^0 stability of the Kerr Cauchy horizon. Christodoulou (2009) proved that trapped surfaces form from regular data. LIGO observed gravitational waves in 2015, and Penrose received the Nobel Prize in 2020 for the singularity theorem.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Geometry/Manifold/Riemannian`; little support (no Lorentzian geometry).

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
