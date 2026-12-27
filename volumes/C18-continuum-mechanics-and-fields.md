# C18 Continuum Mechanics and Fields

[Awesome Math 3.0](../README.md) / [Computation and applications](../shelves/C-computation-and-applications.md) / C18

Graduate. Status: planned. Size: 500 pages.

## Before and after

Read first: [N11 Elliptic Equations](../volumes/N11-elliptic-equations.md), [C8 Classical Mechanics](../volumes/C8-classical-mechanics.md).

Read next: [C20 Mathematics of the Earth and the Sky](../volumes/C20-mathematics-of-the-earth-and-the-sky.md), [C41 Mathematics of Materials](../volumes/C41-mathematics-of-materials.md), [C42 Electromagnetic Waves and Photonics](../volumes/C42-electromagnetic-waves-and-photonics.md).

## Why read it

Solids, fluids, heat and light obey field equations that come from balance laws and constitutive laws. This volume derives elasticity, fluid dynamics, thermodynamics and Maxwell's equations from a common frame and proves the first theorems on each, so that it is the graduate base for classes 74, 76, 78 and 80.

**Milestone.** Leray's theorem: the Navier-Stokes equations in three dimensions have global weak solutions that satisfy the energy inequality.

## Chapters in the plan

1 Kinematics of deformation; 2 Balance laws and Cauchy's stress theorem; 3 Constitutive laws and frame indifference; 4 Linear elasticity and Korn's inequality; 5 Nonlinear hyperelasticity; 6 The Euler equations, vorticity and Kelvin's theorem; 7 The Navier-Stokes equations and Leray's theorem; 8 Waves, shocks and elastic waves; 9 Thermodynamics and the Clausius-Duhem inequality; 10 Heat conduction and the Stefan problem; 11 Maxwell's equations; 12 Optics: geometric optics, diffraction and the eikonal equation.

## Sources in the plan

Gurtin, Fried and Anand, *The Mechanics and Thermodynamics of Continua* (2010); Ciarlet, *Mathematical Elasticity I* (1988); Chorin and Marsden, *A Mathematical Introduction to Fluid Mechanics* (3rd edition, 1993); Jackson, *Classical Electrodynamics* (3rd edition, 1999).

### Recent research in the plan

Isett (2018) and Buckmaster, De Lellis, Székelyhidi and Vicol (2019) proved Onsager's conjecture on energy dissipation in the Euler equations. Elgindi (2021) proved finite-time blowup for C^{1,α} solutions of the three-dimensional Euler equations. Ball's list of open problems in elasticity (2002) still guides the field. Deng, Hani and Ma (preprints, 2025) derived the Boltzmann equation for long times and from it the equations of fluids, a step toward Hilbert's sixth problem.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/Calculus/DifferentialForm`, `Mathlib/Analysis/InnerProductSpace/Laplacian.lean`, `Mathlib/Analysis/Distribution/Sobolev.lean`; little support for continuum mechanics.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
