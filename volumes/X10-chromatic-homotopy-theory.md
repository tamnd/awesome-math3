# X10 Chromatic Homotopy Theory

[Awesome Math 3.0](../README.md) / [Frontiers](../shelves/X-frontiers.md) / X10

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [X1 Higher Categories](../volumes/X1-higher-categories.md), [G11 Characteristic Classes](../volumes/G11-characteristic-classes.md).

## Why read it

The stable homotopy groups of spheres look random, but Quillen found that complex cobordism is governed by formal groups, and the heights of formal groups sort stable homotopy into layers. This volume teaches the organizing theorems and the 2023 disproof of the telescope conjecture, where algebra, number theory and higher categories meet topology.

**Milestone.** The nilpotence theorem of Devinatz, Hopkins and Smith (1988): a map between finite spectra is nilpotent if and only if it induces a nilpotent map in complex cobordism, with its corollary, the thick subcategory theorem.

## Chapters in the plan

1 Complex-oriented cohomology theories; 2 Formal group laws and the Lazard ring; 3 Quillen's theorem on complex cobordism; 4 The Landweber exact functor theorem; 5 Morava K-theories and Lubin-Tate theory; 6 The nilpotence theorem (Devinatz, Hopkins, Smith); 7 The periodicity theorem (Hopkins, Smith); 8 Chromatic convergence; 9 The Kervaire invariant problem (Hill, Hopkins, Ravenel); 10 The telescope conjecture and its disproof (Burklund, Hahn, Levy, Schlank, 2023); 11 Algebraic K-theory and redshift.

## Sources in the plan

Ravenel, Nilpotence and Periodicity in Stable Homotopy Theory (1992); Ravenel, Complex Cobordism and Stable Homotopy Groups of Spheres (2003); Lurie, Chromatic Homotopy Theory (lecture notes, 2010).

### Recent research in the plan

The solution of the Kervaire invariant problem in all dimensions except 126 (Hill, Hopkins and Ravenel, 2016) and the construction of a manifold of Kervaire invariant one in dimension 126 (Lin, Wang and Xu, 2024 preprint); the disproof of the telescope conjecture (Burklund, Hahn, Levy and Schlank, 2023 preprint); the redshift theorem for algebraic K-theory (Hahn and Wilson, 2022; Burklund, Schlank and Yuan with the chromatic Nullstellensatz); the asymptotic algebraicity of chromatic homotopy theory (Barthel, Schlank and Stapleton, 2020); the computation of stable stems up to dimension 90 and beyond by Isaksen, Wang and Xu.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/RingTheory/FormalGroup`, `Mathlib/RingTheory/PowerSeries`, `Mathlib/AlgebraicTopology`. Spectra and complex cobordism are not in Mathlib; the milestone is stated with a written reason.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
