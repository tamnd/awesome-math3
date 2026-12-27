# C10 Numerical PDE

[Awesome Math 3.0](../README.md) / [Computation and applications](../shelves/C-computation-and-applications.md) / C10

Graduate. Status: planned. Size: 450 pages.

## Before and after

Read first: [N11 Elliptic Equations](../volumes/N11-elliptic-equations.md), [C3 Numerical Linear Algebra](../volumes/C3-numerical-linear-algebra.md).

Read next: [C25 Finite Element Exterior Calculus](../volumes/C25-finite-element-exterior-calculus.md), [C27 Uncertainty Quantification](../volumes/C27-uncertainty-quantification.md), [C28 Scientific Machine Learning](../volumes/C28-scientific-machine-learning.md).

## Why read it

Engineers and scientists solve PDEs on computers every day with finite differences, finite elements and spectral methods. This volume proves when these methods converge, at what rate, and how to estimate the error from the computed solution.

**Milestone.** Quasi-optimality of Galerkin methods under the inf-sup condition, with the convergence rate h^k for finite elements of degree k.

## Chapters in the plan

1 Finite differences for the Poisson equation; 2 Consistency, stability and the Lax equivalence theorem; 3 Weak formulations and the Galerkin method; 4 Finite element spaces and interpolation; 5 Céa's lemma and a priori estimates; 6 Solving the discrete system: conjugate gradients and multigrid; 7 Time stepping for parabolic problems; 8 Conservation laws and finite volumes; 9 Spectral methods; 10 Discontinuous Galerkin methods; 11 A posteriori estimates and adaptivity; 12 Saddle point problems: the Babuška-Brezzi theory and mixed methods.

## Sources in the plan

Brenner and Scott, *The Mathematical Theory of Finite Element Methods* (3rd edition, 2008); Ern and Guermond, *Finite Elements I to III* (2021); LeVeque, *Finite Volume Methods for Hyperbolic Problems* (2002); Boffi, Brezzi and Fortin, *Mixed Finite Element Methods and Applications* (2013).

### Recent research in the plan

Arnold, Falk and Winther (2006, 2010) built finite element exterior calculus. Beirão da Veiga, Brezzi, Cangiani, Manzini, Marini and Russo (2013) introduced the virtual element method, and Di Pietro, Ern and Lemaire (2014) the hybrid high-order method. Carstensen, Feischl, Page and Praetorius (2014) gave axioms for optimal adaptive methods. Hughes, Cottrell and Bazilevs (2005) started isogeometric analysis, and Cockburn, Gopalakrishnan and Lazarov (2009) the hybridizable discontinuous Galerkin method.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/InnerProductSpace/LaxMilgram.lean`, `Mathlib/Analysis/Distribution/Sobolev.lean`, `Mathlib/Analysis/FunctionalSpaces/SobolevInequality.lean`; no discretizations.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
