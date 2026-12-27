# N22 Evolution Equations

This page in Vietnamese: [Tiếng Việt](../vi/volumes/N22-evolution-equations.md).

[Awesome Math 3.0](../README.md) / [Analysis](../shelves/N-analysis.md) / N22

Graduate. Status: planned. Size: 450 pages.

## Before and after

Read first: [N11 Elliptic Equations](../volumes/N11-elliptic-equations.md), [N13 Harmonic Analysis](../volumes/N13-harmonic-analysis.md).

Read next: [N18 Nonlinear Dispersive and Wave Equations](../volumes/N18-nonlinear-dispersive-wave-equations.md), [N30 Mathematical Fluid Dynamics](../volumes/N30-mathematical-fluid-dynamics.md), [N31 Kinetic Theory](../volumes/N31-kinetic-theory.md), [C44 Geophysical Fluid Dynamics](../volumes/C44-geophysical-fluid-dynamics.md).

## Why read it

Equations that change in time ask different questions from elliptic ones: does a solution exist for all time, does it blow up, does it scatter? This volume gives the linear theory (semigroups, energy and dispersive estimates) and the first nonlinear results, and prepares the research volumes on waves, fluids and kinetic theory.

**Milestone.** Leray's theorem: the Navier-Stokes equations in ℝ^3 have a global weak solution for each initial velocity of finite energy, with the Fujita-Kato theorem on local smooth solutions.

## Start here

The books that most chapters of this volume cite.

- [The Three-Dimensional Navier-Stokes Equations: Classical Theory](https://doi.org/10.1017/CBO9781139095143) - James C. Robinson, José L. Rodrigo and others, 2016, book, Cambridge University Press. A graduate text on weak and strong solutions of the Navier-Stokes equations, with Leray-Hopf solutions, conditions for regularity and the partial regularity theorem of Caffarelli, Kohn and Nirenberg.
- [Nonlinear Dispersive Equations](https://doi.org/10.1090/cbms/106) - Terence Tao, 2006, book, American Mathematical Society. Treats Strichartz estimates, local and global well-posedness, conservation laws and scattering for nonlinear Schrödinger, wave and KdV equations, with many exercises.
- [Semigroups of Linear Operators and Applications to Partial Differential Equations](https://doi.org/10.1007/978-1-4612-5561-1) - A. Pazy, 1983, book, Springer. Proves the Hille-Yosida and Lumer-Phillips theorems, treats analytic semigroups and nonautonomous evolution equations, and applies them to parabolic, wave and Schrödinger equations.

## Chapters in the plan

1 Semigroups of operators and the Hille-Yosida theorem; 2 Analytic semigroups and abstract parabolic equations; 3 Linear parabolic equations: energy estimates and regularity; 4 Linear hyperbolic systems and energy estimates; 5 Dispersive estimates for the Schrödinger and wave equations; 6 Strichartz estimates; 7 Local well-posedness by fixed point methods; 8 Nonlinear parabolic equations: reaction-diffusion and blow-up; 9 Systems of conservation laws; 10 The Navier-Stokes equations: Leray's weak solutions; 11 The Navier-Stokes equations: mild solutions and the Fujita-Kato theorem; 12 Gradient flows.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Semigroups of Linear Operators and Applications to Partial Differential Equations](https://doi.org/10.1007/978-1-4612-5561-1) - A. Pazy, 1983, book, Springer. Proves the Hille-Yosida and Lumer-Phillips theorems, treats analytic semigroups and nonautonomous evolution equations, and applies them to parabolic, wave and Schrödinger equations.
- [Nonlinear Dispersive Equations](https://doi.org/10.1090/cbms/106) - Terence Tao, 2006, book, American Mathematical Society. Treats Strichartz estimates, local and global well-posedness, conservation laws and scattering for nonlinear Schrödinger, wave and KdV equations, with many exercises.
- [The Three-Dimensional Navier-Stokes Equations: Classical Theory](https://doi.org/10.1017/CBO9781139095143) - James C. Robinson, José L. Rodrigo and others, 2016, book, Cambridge University Press. A graduate text on weak and strong solutions of the Navier-Stokes equations, with Leray-Hopf solutions, conditions for regularity and the partial regularity theorem of Caffarelli, Kohn and Nirenberg.

## Sources in the plan

Pazy, *Semigroups of Linear Operators and Applications to Partial Differential Equations* (1983); Evans, *Partial Differential Equations* (2nd edition, 2010), part II; Tao, *Nonlinear Dispersive Equations* (2006); Robinson, Rodrigo and Sadowski, *The Three-Dimensional Navier-Stokes Equations* (2016).

### Recent research in the plan

Kenig and Merle (Inventiones, 2006) introduced the concentration compactness and rigidity method for critical dispersive equations. Tao (Journal of the AMS, 2016) proved finite-time blow-up for an averaged form of the Navier-Stokes equations. Buckmaster and Vicol (Annals of Mathematics, 2019) proved that weak solutions of the Navier-Stokes equations with finite energy are not unique.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/Normed/Algebra/MatrixExponential.lean` (semigroups in finite dimension), `Mathlib/Analysis/ODE`; little support for semigroups and evolution PDE.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
