# X7 Topological Field Theory

This page in Vietnamese: [Tiếng Việt](../vi/volumes/X7-topological-field-theory.md).

[Awesome Math 3.0](../README.md) / [Frontiers](../shelves/X-frontiers.md) / X7

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [X1 Higher Categories](../volumes/X1-higher-categories.md), [G18 Low-Dimensional Topology](../volumes/G18-low-dimensional-topology.md), [C16 Quantum Field Theory](../volumes/C16-quantum-field-theory.md), [F25 Tensor Categories](../volumes/F25-tensor-categories.md).

Read next: [X12 Quantum Topology](../volumes/X12-quantum-topology.md).

## Why read it

A topological field theory is a functor from manifolds and cobordisms to an algebraic category. The idea comes from physics, it turns modular tensor categories into invariants of 3-manifolds, and in its extended form it says that a whole theory is fixed by what it assigns to a point. It also classifies the invertible phases of matter.

**Milestone.** The cobordism hypothesis (Baez and Dolan; Lurie's 2009 outline): a framed fully extended $n$-dimensional topological field theory with values in a symmetric monoidal $(\infty,n)$-category $\mathcal{C}$ is fixed by its value on a point, which may be any fully dualizable object of $\mathcal{C}$; with the theorem of Douglas, Schommer-Pries and Snyder that fusion categories are fully dualizable, so each gives a 3-dimensional local field theory.

## Start here

The books that most chapters of this volume cite.

- [Lectures on Field Theory and Topology](https://people.math.harvard.edu/~dafr/CBMS133.pdf) - Daniel S. Freed, 2019, book (free), American Mathematical Society. [doi](https://doi.org/10.1090/cbms/133). Lectures on the axioms of field theory, extended locality, invertible theories, homotopy theory and anomalies, which lead to the Freed-Hopkins classification of chapter 10; the free file is the author's preliminary version.
- [Quantum Invariants of Knots and 3-Manifolds](https://doi.org/10.1515/9783110435221) - Vladimir G. Turaev, 2016, book, De Gruyter. Builds invariants of knots and 3-manifolds and topological quantum field theories from modular categories, after the work of Reshetikhin and Turaev.

## Chapters in the plan

1 Atiyah's axioms and the bordism category; 2 Two-dimensional theories and Frobenius algebras; 3 Chern-Simons theory and the Jones polynomial (Witten, 1989); 4 Modular tensor categories and Reshetikhin-Turaev invariants; 5 Fusion categories and Turaev-Viro state sums; 6 Extended field theories and higher bordism categories; 7 The cobordism hypothesis (Baez-Dolan; Lurie's outline); 8 Dualizable tensor categories; 9 Factorization algebras; 10 Invertible field theories, anomalies and the classification of Freed and Hopkins; 11 Open problems.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Lectures on Field Theory and Topology](https://people.math.harvard.edu/~dafr/CBMS133.pdf) - Daniel S. Freed, 2019, book (free), American Mathematical Society. [doi](https://doi.org/10.1090/cbms/133). Lectures on the axioms of field theory, extended locality, invertible theories, homotopy theory and anomalies, which lead to the Freed-Hopkins classification of chapter 10; the free file is the author's preliminary version.
- [Quantum Invariants of Knots and 3-Manifolds](https://doi.org/10.1515/9783110435221) - Vladimir G. Turaev, 2016, book, De Gruyter. Builds invariants of knots and 3-manifolds and topological quantum field theories from modular categories, after the work of Reshetikhin and Turaev.
- [On the Classification of Topological Field Theories](https://arxiv.org/abs/0905.0465) - Jacob Lurie, 2009, chapter (free), Current Developments in Mathematics, 2008. [doi](https://doi.org/10.4310/CDM.2008.v2008.n1.a3). Gives the outline of the proof of the cobordism hypothesis for framed extended field theories with values in symmetric monoidal (infinity,n)-categories, which is the milestone of the volume and the subject of chapters 6 and 7.
- [Reflection positivity and invertible topological phases](https://arxiv.org/abs/1604.06527) - Daniel S. Freed and Michael J. Hopkins, 2021, article (free), Geometry & Topology. [doi](https://doi.org/10.2140/gt.2021.25.1165). Gives a formula for the group of symmetry protected topological phases in terms of Thom's bordism spectra, by reflection positivity and stable homotopy theory, with computations for fermionic systems.

## Sources in the plan

Freed, Lectures on Field Theory and Topology (CBMS, 2019); Lurie, On the classification of topological field theories (2009); Turaev, Quantum Invariants of Knots and 3-Manifolds (2016).

## Courses

- [M392C Bordism: Old and New](https://people.math.harvard.edu/~dafr/M392C-2012/index.html) - University of Texas at Austin, Dan Freed, notes, problems (free). Notes of 24 lectures and four homework sets, from the Pontrjagin-Thom theorem and characteristic classes to bordism categories, invertible field theories and the cobordism hypothesis.

## People

The people whose works this volume cites most, and the people chosen for it.

- **Daniel S. Freed** - Volumes: [G11](../volumes/G11-characteristic-classes.md), [G21](../volumes/G21-gauge-theory.md), [X7](../volumes/X7-topological-field-theory.md). Cited works: 3.

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [Reflection positivity and invertible topological phases](https://arxiv.org/abs/1604.06527) - Daniel S. Freed and Michael J. Hopkins, 2021, article (free), Geometry & Topology. [doi](https://doi.org/10.2140/gt.2021.25.1165). Gives a formula for the group of symmetry protected topological phases in terms of Thom's bordism spectra, by reflection positivity and stable homotopy theory, with computations for fermionic systems.

### Recent research in the plan

Lurie's outline of the proof of the cobordism hypothesis (2009) and the later proofs in progress, including the geometric cobordism hypothesis of Grady and Pavlov (preprint); dualizable tensor categories (Douglas, Schommer-Pries and Snyder, 2020); the classification of reflection positive invertible field theories and its use for topological phases of matter (Freed and Hopkins, 2021); factorization algebras in quantum field theory (Costello and Gwilliam, two volumes, 2017 and 2021); the factorization homology of Ayala and Francis; fusion 2-categories and the classification of topological orders in dimension 3+1 (Douglas and Reutter; Johnson-Freyd).

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Geometry/Manifold/Bordism.lean`, `Mathlib/CategoryTheory/Monoidal` (`Braided`, `Rigid`), `Mathlib/CategoryTheory/Bicategory`. Bordism categories and field theories are not in Mathlib; the milestone is stated with a written reason.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
