# G42 Asymptotic Convex Geometry

[Awesome Math 3.0](../README.md) / [Geometry and topology](../shelves/G-geometry-and-topology.md) / G42

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [G26 Convex Geometry](../volumes/G26-convex-geometry.md), [P8 High-Dimensional Probability](../volumes/P8-high-dimensional-probability.md).

## Why read it

In high dimension, convex bodies behave like Gaussian clouds: most of their mass sits in a thin shell, and almost every section is almost round. This volume teaches you the methods that prove such facts, up to the solution of Bourgain's slicing problem, which stood open for almost forty years.

**Milestone.** The solution of Bourgain's slicing problem: every convex body of volume 1 in R^n has a hyperplane section through its barycentre of volume at least an absolute constant (Klartag and Lehec, 2024, after Guan), with the structure of the proof by stochastic localization.

## Chapters in the plan

1 Concentration on the sphere and Dvoretzky's theorem; 2 The Banach-Mazur distance and positions of convex bodies; 3 Isotropic position and the slicing problem; 4 Log-concave measures and the Prékopa-Leindler inequality; 5 Paouris's inequality and the thin shell; 6 The central limit theorem for convex sets; 7 The KLS conjecture and the Cheeger constant; 8 Stochastic localization; 9 From polylogarithmic bounds to the solution of the slicing problem; 10 Mahler's conjecture and the volume product; 11 Gaussian inequalities: Ehrhard and the Gaussian correlation inequality; 12 Open problems.

## Sources in the plan

Artstein-Avidan, Giannopoulos and Milman, Asymptotic Geometric Analysis, Part I (2015); Brazitikos, Giannopoulos, Valettas and Vritsiou, Geometry of Isotropic Convex Bodies (2014); Milman and Schechtman, Asymptotic Theory of Finite Dimensional Normed Spaces (1986); Pisier, The Volume of Convex Bodies and Banach Space Geometry (1989).

### Recent research in the plan

A central limit theorem for convex sets (Klartag, 2007). Stochastic localization and the reduction of KLS to the thin-shell problem up to polylogarithmic factors (Eldan, 2013), with Lee and Vempala (2017). An almost constant bound in the KLS conjecture (Chen, 2021). Polylogarithmic bounds for slicing and KLS (Klartag and Lehec, 2022) and the bound of order √(log n) (Klartag, 2023). Guan's bound (2024) and the solution of the slicing problem (Klartag and Lehec, 2024). The Gaussian correlation inequality (Royen, 2014). Mahler's conjecture for symmetric bodies in dimension 3 (Iriyeh and Shibata, 2020). Open, at the time of writing: the KLS conjecture with an absolute constant. As of December 2026 no refereed proof is known of Mahler's conjecture in dimension 4 and above; preprints of OpenAI of September 2026 claim it in every dimension.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/Convex/Body.lean`. Little support beyond it.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
