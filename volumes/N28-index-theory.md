# N28 Index Theory

This page in Vietnamese: [Tiếng Việt](../vi/volumes/N28-index-theory.md).

[Awesome Math 3.0](../README.md) / [Analysis](../shelves/N-analysis.md) / N28

Graduate. Status: planned. Size: 400 pages.

## Before and after

Read first: [N19 Microlocal Analysis](../volumes/N19-microlocal-analysis.md), [G11 Characteristic Classes](../volumes/G11-characteristic-classes.md).

Read next: [N49 Noncommutative Geometry](../volumes/N49-noncommutative-geometry.md).

## Why read it

The index of an elliptic operator counts solutions minus obstructions, and the Atiyah-Singer theorem computes it from topology. The theorem joins analysis to geometry: Gauss-Bonnet, the signature theorem and Riemann-Roch are special cases, and the Dirac operator gives obstructions to metrics of positive scalar curvature.

**Milestone.** The Atiyah-Singer index theorem for Dirac operators, proved by the heat kernel and Getzler's rescaling.

## Start here

The books that most chapters of this volume cite.

- [Elliptic Operators, Topology and Asymptotic Methods](https://doi.org/10.1201/b16418) - John Roe, 1998, book, Chapman and Hall/CRC. A short course that proves the index theorem for Dirac operators with the heat equation, from Hodge theory and Clifford bundles to the Lefschetz formula.
- [Heat Kernels and Dirac Operators](https://doi.org/10.1007/978-3-642-58088-8) - Nicole Berline, Ezra Getzler and others, 1992, book, Springer. Proves the local index theorem for Dirac operators with the heat kernel and Getzler rescaling, and extends it to equivariant and family index theorems.
- [Spin Geometry](https://doi.org/10.1515/9781400883912) - H. Blaine Lawson and Marie-Louise Michelsohn, 1989, book, Princeton University Press. Builds Clifford algebras, spin structures and Dirac operators, proves the Atiyah-Singer index theorem, and applies it to positive scalar curvature.

## Chapters in the plan

1 Elliptic operators and Fredholm theory on compact manifolds; 2 Clifford algebras and spin structures; 3 Dirac operators and the Lichnerowicz formula; 4 Heat kernels and their asymptotic expansion; 5 The McKean-Singer formula; 6 Getzler rescaling and the local index theorem; 7 Gauss-Bonnet, the signature theorem and Riemann-Roch as index theorems; 8 The Atiyah-Singer theorem in K-theory; 9 Families and equivariant index theorems; 10 Positive scalar curvature and the Â-genus; 11 The Atiyah-Patodi-Singer theorem and the eta invariant; 12 K-homology and the analytic index.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Spin Geometry](https://doi.org/10.1515/9781400883912) - H. Blaine Lawson and Marie-Louise Michelsohn, 1989, book, Princeton University Press. Builds Clifford algebras, spin structures and Dirac operators, proves the Atiyah-Singer index theorem, and applies it to positive scalar curvature.
- [Heat Kernels and Dirac Operators](https://doi.org/10.1007/978-3-642-58088-8) - Nicole Berline, Ezra Getzler and others, 1992, book, Springer. Proves the local index theorem for Dirac operators with the heat kernel and Getzler rescaling, and extends it to equivariant and family index theorems.
- [Elliptic Operators, Topology and Asymptotic Methods](https://doi.org/10.1201/b16418) - John Roe, 1998, book, Chapman and Hall/CRC. A short course that proves the index theorem for Dirac operators with the heat equation, from Hodge theory and Clifford bundles to the Lefschetz formula.
- [Four Lectures on Scalar Curvature](https://arxiv.org/abs/1908.10612) - Misha Gromov, 2023, chapter (free), Perspectives in Scalar Curvature, Volume 1. [doi](https://doi.org/10.1142/9789811273223_0001). Long lectures that collect the methods for scalar curvature, with Dirac operators and index theory next to minimal hypersurfaces and mu-bubbles.
- [Generalized soap bubbles and the topology of manifolds with positive scalar curvature](https://arxiv.org/abs/2008.11888) - Otis Chodosh and Chao Li, 2024, article (free), Annals of Mathematics. [doi](https://doi.org/10.4007/annals.2024.199.2.3). Uses generalized soap bubbles, a weighted form of minimal hypersurfaces, to show that some manifolds carry no metric of positive scalar curvature, in cases that the Dirac method does not reach.

## Sources in the plan

Lawson and Michelsohn, *Spin Geometry* (1989); Berline, Getzler and Vergne, *Heat Kernels and Dirac Operators* (1992); Roe, *Elliptic Operators, Topology and Asymptotic Methods* (2nd edition, 1998).

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [Generalized soap bubbles and the topology of manifolds with positive scalar curvature](https://arxiv.org/abs/2008.11888) - Otis Chodosh and Chao Li, 2024, article (free), Annals of Mathematics. [doi](https://doi.org/10.4007/annals.2024.199.2.3). Uses generalized soap bubbles, a weighted form of minimal hypersurfaces, to show that some manifolds carry no metric of positive scalar curvature, in cases that the Dirac method does not reach.
- [Four Lectures on Scalar Curvature](https://arxiv.org/abs/1908.10612) - Misha Gromov, 2023, chapter (free), Perspectives in Scalar Curvature, Volume 1. [doi](https://doi.org/10.1142/9789811273223_0001). Long lectures that collect the methods for scalar curvature, with Dirac operators and index theory next to minimal hypersurfaces and mu-bubbles.

### Recent research in the plan

Chodosh and Li (Annals of Mathematics, 2024) used generalized soap bubbles to prove topological obstructions to positive scalar curvature that the Dirac method does not reach. Gromov's lectures on scalar curvature (2023) collect the methods that compete with index theory in this problem.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/Normed/Operator/Fredholm`, `Mathlib/Geometry/Manifold`; little support for elliptic operators on manifolds and index theory.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
