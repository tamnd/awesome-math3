# N28 Index Theory

[Awesome Math 3.0](../README.md) / [Analysis](../shelves/N-analysis.md) / N28

Graduate. Status: planned. Size: 400 pages.

## Before and after

Read first: [N19 Microlocal Analysis](../volumes/N19-microlocal-analysis.md), [G11 Characteristic Classes](../volumes/G11-characteristic-classes.md).

Read next: [N49 Noncommutative Geometry](../volumes/N49-noncommutative-geometry.md).

## Why read it

The index of an elliptic operator counts solutions minus obstructions, and the Atiyah-Singer theorem computes it from topology. The theorem joins analysis to geometry: Gauss-Bonnet, the signature theorem and Riemann-Roch are special cases, and the Dirac operator gives obstructions to metrics of positive scalar curvature.

**Milestone.** The Atiyah-Singer index theorem for Dirac operators, proved by the heat kernel and Getzler's rescaling.

## Chapters in the plan

1 Elliptic operators and Fredholm theory on compact manifolds; 2 Clifford algebras and spin structures; 3 Dirac operators and the Lichnerowicz formula; 4 Heat kernels and their asymptotic expansion; 5 The McKean-Singer formula; 6 Getzler rescaling and the local index theorem; 7 Gauss-Bonnet, the signature theorem and Riemann-Roch as index theorems; 8 The Atiyah-Singer theorem in K-theory; 9 Families and equivariant index theorems; 10 Positive scalar curvature and the Â-genus; 11 The Atiyah-Patodi-Singer theorem and the eta invariant; 12 K-homology and the analytic index.

## Sources in the plan

Lawson and Michelsohn, *Spin Geometry* (1989); Berline, Getzler and Vergne, *Heat Kernels and Dirac Operators* (1992); Roe, *Elliptic Operators, Topology and Asymptotic Methods* (2nd edition, 1998).

### Recent research in the plan

Chodosh and Li (Annals of Mathematics, 2024) used generalized soap bubbles to prove topological obstructions to positive scalar curvature that the Dirac method does not reach. Gromov's lectures on scalar curvature (2023) collect the methods that compete with index theory in this problem.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/Normed/Operator/Fredholm`, `Mathlib/Geometry/Manifold`; little support for elliptic operators on manifolds and index theory.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
