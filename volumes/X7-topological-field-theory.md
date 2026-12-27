# X7 Topological Field Theory

[Awesome Math 3.0](../README.md) / [Frontiers](../shelves/X-frontiers.md) / X7

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [X1 Higher Categories](../volumes/X1-higher-categories.md), [G18 Low-Dimensional Topology](../volumes/G18-low-dimensional-topology.md), [C16 Quantum Field Theory](../volumes/C16-quantum-field-theory.md), [F25 Tensor Categories](../volumes/F25-tensor-categories.md).

Read next: [X12 Quantum Topology](../volumes/X12-quantum-topology.md).

## Why read it

A topological field theory is a functor from manifolds and cobordisms to an algebraic category. The idea comes from physics, it turns modular tensor categories into invariants of 3-manifolds, and in its extended form it says that a whole theory is fixed by what it assigns to a point. It also classifies the invertible phases of matter.

**Milestone.** The cobordism hypothesis (Baez and Dolan; Lurie's 2009 outline): a framed fully extended $n$-dimensional topological field theory with values in a symmetric monoidal $(\infty,n)$-category $\mathcal{C}$ is fixed by its value on a point, which may be any fully dualizable object of $\mathcal{C}$; with the theorem of Douglas, Schommer-Pries and Snyder that fusion categories are fully dualizable, so each gives a 3-dimensional local field theory.

## Chapters in the plan

1 Atiyah's axioms and the bordism category; 2 Two-dimensional theories and Frobenius algebras; 3 Chern-Simons theory and the Jones polynomial (Witten, 1989); 4 Modular tensor categories and Reshetikhin-Turaev invariants; 5 Fusion categories and Turaev-Viro state sums; 6 Extended field theories and higher bordism categories; 7 The cobordism hypothesis (Baez-Dolan; Lurie's outline); 8 Dualizable tensor categories; 9 Factorization algebras; 10 Invertible field theories, anomalies and the classification of Freed and Hopkins; 11 Open problems.

## Sources in the plan

Freed, Lectures on Field Theory and Topology (CBMS, 2019); Lurie, On the classification of topological field theories (2009); Turaev, Quantum Invariants of Knots and 3-Manifolds (2016).

### Recent research in the plan

Lurie's outline of the proof of the cobordism hypothesis (2009) and the later proofs in progress, including the geometric cobordism hypothesis of Grady and Pavlov (preprint); dualizable tensor categories (Douglas, Schommer-Pries and Snyder, 2020); the classification of reflection positive invertible field theories and its use for topological phases of matter (Freed and Hopkins, 2021); factorization algebras in quantum field theory (Costello and Gwilliam, two volumes, 2017 and 2021); the factorization homology of Ayala and Francis; fusion 2-categories and the classification of topological orders in dimension 3+1 (Douglas and Reutter; Johnson-Freyd).

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Geometry/Manifold/Bordism.lean`, `Mathlib/CategoryTheory/Monoidal` (`Braided`, `Rigid`), `Mathlib/CategoryTheory/Bicategory`. Bordism categories and field theories are not in Mathlib; the milestone is stated with a written reason.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
