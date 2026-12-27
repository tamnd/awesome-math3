# C25 Finite Element Exterior Calculus

This page in Vietnamese: [Tiếng Việt](../vi/volumes/C25-finite-element-exterior-calculus.md).

[Awesome Math 3.0](../README.md) / [Computation and applications](../shelves/C-computation-and-applications.md) / C25

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [C10 Numerical PDE](../volumes/C10-numerical-pde.md), [G4 Manifolds](../volumes/G4-manifolds.md).

## Why read it

Many PDEs, such as Maxwell's equations and mixed formulations of elasticity, need finite elements that respect the structure of the de Rham complex, or the method gives wrong answers. Finite element exterior calculus explains which elements work by the homological algebra of Hilbert complexes, and it now builds new elements for elasticity and for geometry.

**Milestone.** The stability and convergence theorem of Arnold, Falk and Winther: a subcomplex with bounded cochain projections gives a stable and convergent discretization of the Hodge Laplacian.

## Start here

The books that most chapters of this volume cite.

- [Finite Element Exterior Calculus](https://doi.org/10.1137/1.9781611975543) - Douglas N. Arnold, 2018, book, Society for Industrial and Applied Mathematics. The textbook of the theory, from Hilbert complexes and their discretization to finite element differential forms and the stable discretization of the Hodge Laplacian.
- [Mixed Finite Element Methods and Applications](https://doi.org/10.1007/978-3-642-36519-5) - Daniele Boffi, Franco Brezzi and others, 2013, book, Springer. A book on saddle point problems, which proves the Babuška-Brezzi theory and applies mixed elements to Darcy flow, Stokes flow, elasticity and Maxwell's equations.

## Chapters in the plan

1 Spurious modes and why structure matters; 2 Hilbert complexes and their Hodge theory; 3 The L^2 de Rham complex; 4 The polynomial form spaces P_r and P_r^-; 5 Degrees of freedom and unisolvence; 6 Bounded cochain projections; 7 The stability and convergence theorem; 8 Mixed methods for the Hodge Laplacian: Darcy flow and Maxwell; 9 The elasticity complex and stress elements; 10 Complexes from complexes and the BGG construction; 11 Variational crimes and surfaces; 12 Regge elements, discrete curvature and open problems.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Mixed Finite Element Methods and Applications](https://doi.org/10.1007/978-3-642-36519-5) - Daniele Boffi, Franco Brezzi and others, 2013, book, Springer. A book on saddle point problems, which proves the Babuška-Brezzi theory and applies mixed elements to Darcy flow, Stokes flow, elasticity and Maxwell's equations.
- [Finite Element Exterior Calculus](https://doi.org/10.1137/1.9781611975543) - Douglas N. Arnold, 2018, book, Society for Industrial and Applied Mathematics. The textbook of the theory, from Hilbert complexes and their discretization to finite element differential forms and the stable discretization of the Hodge Laplacian.
- [Finite element exterior calculus: from Hodge theory to numerical stability](https://doi.org/10.1090/S0273-0979-10-01278-4) - Douglas Arnold, Richard Falk and others, 2010, article (free), Bulletin of the American Mathematical Society. Sets the theory in the language of Hilbert complexes and proves the stability and convergence theorem for subcomplexes with bounded cochain projections, the milestone of the volume.
- [Finite element exterior calculus, homological techniques, and applications](https://doi.org/10.1017/S0962492906210018) - Douglas N. Arnold, Richard S. Falk and others, 2006, article, Acta Numerica. The survey that founded finite element exterior calculus, which uses differential forms and bounded cochain projections to explain why some mixed finite elements are stable.

## Sources in the plan

Arnold, *Finite Element Exterior Calculus* (2018); Arnold, Falk and Winther, "Finite element exterior calculus, homological techniques, and applications" (*Acta Numerica*, 2006) and "Finite element exterior calculus: from Hodge theory to numerical stability" (*Bull. AMS*, 2010); Boffi, Brezzi and Fortin, *Mixed Finite Element Methods and Applications* (2013).

## People

The people whose works this volume cites most, and the people chosen for it.

- **Douglas N. Arnold** - Volumes: [C10](../volumes/C10-numerical-pde.md), [C25](../volumes/C25-finite-element-exterior-calculus.md). Cited works: 2.
- **Ragnar Winther** - Volumes: [C10](../volumes/C10-numerical-pde.md), [C25](../volumes/C25-finite-element-exterior-calculus.md). Cited works: 2.

### Recent research in the plan

Arnold, Falk and Winther (2006, 2010) founded the theory, and Arnold (2018) wrote its textbook. Arnold and Hu (2021) derived new complexes from old ones by the BGG construction. Conforming elements now exist for the Hessian, elasticity and divdiv complexes. Christiansen introduced Regge finite elements for metrics, and later work uses them to discretize curvature. Holst and Stern (2012) extended the theory to variational crimes on surfaces. Structure-preserving methods for magnetohydrodynamics use the same complexes.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/Calculus/DifferentialForm`, `Mathlib/LinearAlgebra/ExteriorAlgebra`, `Mathlib/LinearAlgebra/ExteriorPower`, `Mathlib/Analysis/Convex/SimplicialComplex`; no finite element spaces.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
