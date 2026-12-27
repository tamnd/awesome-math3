# C18 Continuum Mechanics and Fields

This page in Vietnamese: [Tiếng Việt](../vi/volumes/C18-continuum-mechanics-and-fields.md).

[Awesome Math 3.0](../README.md) / [Computation and applications](../shelves/C-computation-and-applications.md) / C18

Graduate. Status: planned. Size: 500 pages.

## Before and after

Read first: [N11 Elliptic Equations](../volumes/N11-elliptic-equations.md), [C8 Classical Mechanics](../volumes/C8-classical-mechanics.md).

Read next: [C20 Mathematics of the Earth and the Sky](../volumes/C20-mathematics-of-the-earth-and-the-sky.md), [C41 Mathematics of Materials](../volumes/C41-mathematics-of-materials.md), [C42 Electromagnetic Waves and Photonics](../volumes/C42-electromagnetic-waves-and-photonics.md).

## Why read it

Solids, fluids, heat and light obey field equations that come from balance laws and constitutive laws. This volume derives elasticity, fluid dynamics, thermodynamics and Maxwell's equations from a common frame and proves the first theorems on each, so that it is the graduate base for classes 74, 76, 78 and 80.

**Milestone.** Leray's theorem: the Navier-Stokes equations in three dimensions have global weak solutions that satisfy the energy inequality.

## Start here

The books that most chapters of this volume cite.

- [Mathematical Elasticity: Three-Dimensional Elasticity](https://doi.org/10.1137/1.9781611976786) - Philippe G. Ciarlet, 2021, book, Society for Industrial and Applied Mathematics. A mathematical text on three-dimensional elasticity, with Cauchy's stress theorem, constitutive laws, Korn's inequality, linear elasticity and existence for nonlinear hyperelasticity.
- [The Mechanics and Thermodynamics of Continua](https://doi.org/10.1017/CBO9780511762956) - Morton E. Gurtin, Eliot Fried and others, 2010, book, Cambridge University Press. A graduate text that derives kinematics, balance laws, frame indifference and the second law in one frame, and applies them to fluids, elastic solids and plasticity.
- **Classical Electrodynamics** - John David Jackson, 1999, book, Wiley. A graduate physics text on Maxwell's equations, with boundary value problems, waveguides, radiation, diffraction and special relativity.
- [A Mathematical Introduction to Fluid Mechanics](https://doi.org/10.1007/978-1-4612-0883-9) - Alexandre J. Chorin and Jerrold E. Marsden, 1993, book, Springer. A short text that derives the Euler and Navier-Stokes equations, treats vorticity, Kelvin's theorem and boundary layers, and ends with gas dynamics and shocks.

## Chapters in the plan

1 Kinematics of deformation; 2 Balance laws and Cauchy's stress theorem; 3 Constitutive laws and frame indifference; 4 Linear elasticity and Korn's inequality; 5 Nonlinear hyperelasticity; 6 The Euler equations, vorticity and Kelvin's theorem; 7 The Navier-Stokes equations and Leray's theorem; 8 Waves, shocks and elastic waves; 9 Thermodynamics and the Clausius-Duhem inequality; 10 Heat conduction and the Stefan problem; 11 Maxwell's equations; 12 Optics: geometric optics, diffraction and the eikonal equation.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [A Mathematical Introduction to Fluid Mechanics](https://doi.org/10.1007/978-1-4612-0883-9) - Alexandre J. Chorin and Jerrold E. Marsden, 1993, book, Springer. A short text that derives the Euler and Navier-Stokes equations, treats vorticity, Kelvin's theorem and boundary layers, and ends with gas dynamics and shocks.
- **Classical Electrodynamics** - John David Jackson, 1999, book, Wiley. A graduate physics text on Maxwell's equations, with boundary value problems, waveguides, radiation, diffraction and special relativity.
- [The Mechanics and Thermodynamics of Continua](https://doi.org/10.1017/CBO9780511762956) - Morton E. Gurtin, Eliot Fried and others, 2010, book, Cambridge University Press. A graduate text that derives kinematics, balance laws, frame indifference and the second law in one frame, and applies them to fluids, elastic solids and plasticity.
- [Mathematical Elasticity: Three-Dimensional Elasticity](https://doi.org/10.1137/1.9781611976786) - Philippe G. Ciarlet, 2021, book, Society for Industrial and Applied Mathematics. A mathematical text on three-dimensional elasticity, with Cauchy's stress theorem, constitutive laws, Korn's inequality, linear elasticity and existence for nonlinear hyperelasticity.
- [A proof of Onsager's conjecture](https://doi.org/10.4007/annals.2018.188.3.4) - Philip Isett, 2018, article (free), Annals of Mathematics. The paper that builds, by convex integration, Hölder continuous weak solutions of the three-dimensional Euler equations with compact support in time that do not conserve energy.
- [Onsager's Conjecture for Admissible Weak Solutions](https://doi.org/10.1002/cpa.21781) - Tristan Buckmaster, Camillo De Lellis and others, 2019, article (free), Communications on Pure and Applied Mathematics. The paper that builds Hölder continuous weak solutions of the Euler equations whose energy strictly decreases, so that the dissipative case of Onsager's conjecture holds.

## Sources in the plan

Gurtin, Fried and Anand, *The Mechanics and Thermodynamics of Continua* (2010); Ciarlet, *Mathematical Elasticity I* (1988); Chorin and Marsden, *A Mathematical Introduction to Fluid Mechanics* (3rd edition, 1993); Jackson, *Classical Electrodynamics* (3rd edition, 1999).

### Recent research in the plan

Isett (2018) and Buckmaster, De Lellis, Székelyhidi and Vicol (2019) proved Onsager's conjecture on energy dissipation in the Euler equations. Elgindi (2021) proved finite-time blowup for C^{1,α} solutions of the three-dimensional Euler equations. Ball's list of open problems in elasticity (2002) still guides the field. Deng, Hani and Ma (preprints, 2025) derived the Boltzmann equation for long times and from it the equations of fluids, a step toward Hilbert's sixth problem.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/Calculus/DifferentialForm`, `Mathlib/Analysis/InnerProductSpace/Laplacian.lean`, `Mathlib/Analysis/Distribution/Sobolev.lean`; little support for continuum mechanics.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
