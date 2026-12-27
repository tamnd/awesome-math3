# N40 Inverse Problems

[Awesome Math 3.0](../README.md) / [Analysis](../shelves/N-analysis.md) / N40

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [N19 Microlocal Analysis](../volumes/N19-microlocal-analysis.md), [N24 Integral Equations](../volumes/N24-integral-equations.md).

## Why read it

A CT scanner measures integrals of the density of the body along lines and must recover the density. Electrical impedance imaging measures voltages on the skin and must recover the conductivity inside. Inverse problems ask whether such data fix the unknown, how stably, and how to compute it; microlocal analysis and complex geometrical optics give the answers.

**Milestone.** The theorem of Sylvester and Uhlmann (1987): in dimension 3 and higher, the Dirichlet-to-Neumann map determines a smooth conductivity, proved by complex geometrical optics solutions.

## Chapters in the plan

1 Ill-posed problems and regularization; 2 The Radon transform and computed tomography; 3 The X-ray transform on manifolds; 4 Calderón's problem; 5 Complex geometrical optics solutions; 6 Calderón's problem in the plane; 7 Conductivities of low regularity; 8 Boundary rigidity and lens rigidity; 9 Local inversion by microlocal analysis; 10 Inverse problems for hyperbolic equations and the boundary control method; 11 Nonlinear interactions and the recovery of spacetime; 12 Stability and statistical methods.

## Sources in the plan

Natterer, *The Mathematics of Computerized Tomography* (1986); Isakov, *Inverse Problems for Partial Differential Equations* (3rd edition, 2017); Paternain, Salo and Uhlmann, *Geometric Inverse Problems* (2023).

### Recent research in the plan

Astala and Päivärinta (Annals of Mathematics, 2006): Calderón's problem in the plane for bounded conductivities. Haberman and Tataru (Duke, 2013) and Haberman (2015): uniqueness for conductivities of low regularity. Caro and Rogers: uniqueness for Lipschitz conductivities. Uhlmann and Vasy (Inventiones, 2016): local inversion of the geodesic X-ray transform. Kurylev, Lassas and Uhlmann (Inventiones, 2018): nonlinear waves determine the topology and geometry of a spacetime. Stefanov, Uhlmann and Vasy (2021): local and global boundary rigidity. Paternain, Salo and Uhlmann (2023): a book on geometric inverse problems in dimension 2.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
