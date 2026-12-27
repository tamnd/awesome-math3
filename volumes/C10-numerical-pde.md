# C10 Numerical PDE

This page in Vietnamese: [Tiếng Việt](../vi/volumes/C10-numerical-pde.md).

[Awesome Math 3.0](../README.md) / [Computation and applications](../shelves/C-computation-and-applications.md) / C10

Graduate. Status: planned. Size: 450 pages.

## Before and after

Read first: [N11 Elliptic Equations](../volumes/N11-elliptic-equations.md), [C3 Numerical Linear Algebra](../volumes/C3-numerical-linear-algebra.md).

Read next: [C25 Finite Element Exterior Calculus](../volumes/C25-finite-element-exterior-calculus.md), [C27 Uncertainty Quantification](../volumes/C27-uncertainty-quantification.md), [C28 Scientific Machine Learning](../volumes/C28-scientific-machine-learning.md).

## Why read it

Engineers and scientists solve PDEs on computers every day with finite differences, finite elements and spectral methods. This volume proves when these methods converge, at what rate, and how to estimate the error from the computed solution.

**Milestone.** Quasi-optimality of Galerkin methods under the inf-sup condition, with the convergence rate h^k for finite elements of degree k.

## Start here

The books that most chapters of this volume cite.

- [Finite Elements I: Approximation and Interpolation](https://doi.org/10.1007/978-3-030-56341-7) - Alexandre Ern and Jean-Luc Guermond, 2021, book, Springer. The first of three volumes on finite elements, which builds simplicial and other finite element spaces and proves interpolation, quasi-interpolation and best approximation estimates.
- [Finite Elements II: Galerkin Approximation, Elliptic and Mixed PDEs](https://doi.org/10.1007/978-3-030-56923-5) - Alexandre Ern and Jean-Luc Guermond, 2021, book, Springer. The second volume, on Galerkin approximation of elliptic problems, with the inf-sup theory, mixed finite elements, discontinuous Galerkin methods and a posteriori estimates.
- [Finite Elements III: First-Order and Time-Dependent PDEs](https://doi.org/10.1007/978-3-030-57348-5) - Alexandre Ern and Jean-Luc Guermond, 2021, book, Springer. The third volume, on first-order and time-dependent problems, with time stepping for parabolic equations and finite elements for hyperbolic equations and conservation laws.
- [Mixed Finite Element Methods and Applications](https://doi.org/10.1007/978-3-642-36519-5) - Daniele Boffi, Franco Brezzi and others, 2013, book, Springer. A book on saddle point problems, which proves the Babuška-Brezzi theory and applies mixed elements to Darcy flow, Stokes flow, elasticity and Maxwell's equations.
- [The Mathematical Theory of Finite Element Methods](https://doi.org/10.1007/978-0-387-75934-0) - Susanne C. Brenner and L. Ridgway Scott, 2008, book, Springer. A graduate text on finite elements, from Sobolev spaces and interpolation to Céa's lemma, multigrid and mixed methods, with full proofs of the a priori error estimates.

## Chapters in the plan

1 Finite differences for the Poisson equation; 2 Consistency, stability and the Lax equivalence theorem; 3 Weak formulations and the Galerkin method; 4 Finite element spaces and interpolation; 5 Céa's lemma and a priori estimates; 6 Solving the discrete system: conjugate gradients and multigrid; 7 Time stepping for parabolic problems; 8 Conservation laws and finite volumes; 9 Spectral methods; 10 Discontinuous Galerkin methods; 11 A posteriori estimates and adaptivity; 12 Saddle point problems: the Babuška-Brezzi theory and mixed methods.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [The Mathematical Theory of Finite Element Methods](https://doi.org/10.1007/978-0-387-75934-0) - Susanne C. Brenner and L. Ridgway Scott, 2008, book, Springer. A graduate text on finite elements, from Sobolev spaces and interpolation to Céa's lemma, multigrid and mixed methods, with full proofs of the a priori error estimates.
- [Mixed Finite Element Methods and Applications](https://doi.org/10.1007/978-3-642-36519-5) - Daniele Boffi, Franco Brezzi and others, 2013, book, Springer. A book on saddle point problems, which proves the Babuška-Brezzi theory and applies mixed elements to Darcy flow, Stokes flow, elasticity and Maxwell's equations.
- [Finite Elements I: Approximation and Interpolation](https://doi.org/10.1007/978-3-030-56341-7) - Alexandre Ern and Jean-Luc Guermond, 2021, book, Springer. The first of three volumes on finite elements, which builds simplicial and other finite element spaces and proves interpolation, quasi-interpolation and best approximation estimates.
- [Finite Elements II: Galerkin Approximation, Elliptic and Mixed PDEs](https://doi.org/10.1007/978-3-030-56923-5) - Alexandre Ern and Jean-Luc Guermond, 2021, book, Springer. The second volume, on Galerkin approximation of elliptic problems, with the inf-sup theory, mixed finite elements, discontinuous Galerkin methods and a posteriori estimates.
- [Finite Elements III: First-Order and Time-Dependent PDEs](https://doi.org/10.1007/978-3-030-57348-5) - Alexandre Ern and Jean-Luc Guermond, 2021, book, Springer. The third volume, on first-order and time-dependent problems, with time stepping for parabolic equations and finite elements for hyperbolic equations and conservation laws.
- [Finite element exterior calculus, homological techniques, and applications](https://doi.org/10.1017/S0962492906210018) - Douglas N. Arnold, Richard S. Falk and others, 2006, article, Acta Numerica. The survey that founded finite element exterior calculus, which uses differential forms and bounded cochain projections to explain why some mixed finite elements are stable.

## Sources in the plan

Brenner and Scott, *The Mathematical Theory of Finite Element Methods* (3rd edition, 2008); Ern and Guermond, *Finite Elements I to III* (2021); LeVeque, *Finite Volume Methods for Hyperbolic Problems* (2002); Boffi, Brezzi and Fortin, *Mixed Finite Element Methods and Applications* (2013).

## People

The people whose works this volume cites most, and the people chosen for it.

- **Alexandre Ern** - Volumes: [C10](../volumes/C10-numerical-pde.md). Cited works: 3.
- **Jean-Luc Guermond** - Volumes: [C10](../volumes/C10-numerical-pde.md). Cited works: 3.

### Recent research in the plan

Arnold, Falk and Winther (2006, 2010) built finite element exterior calculus. Beirão da Veiga, Brezzi, Cangiani, Manzini, Marini and Russo (2013) introduced the virtual element method, and Di Pietro, Ern and Lemaire (2014) the hybrid high-order method. Carstensen, Feischl, Page and Praetorius (2014) gave axioms for optimal adaptive methods. Hughes, Cottrell and Bazilevs (2005) started isogeometric analysis, and Cockburn, Gopalakrishnan and Lazarov (2009) the hybridizable discontinuous Galerkin method.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/InnerProductSpace/LaxMilgram.lean`, `Mathlib/Analysis/Distribution/Sobolev.lean`, `Mathlib/Analysis/FunctionalSpaces/SobolevInequality.lean`; no discretizations.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
