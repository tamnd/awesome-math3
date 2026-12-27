# F25 Tensor Categories

This page in Vietnamese: [Tiếng Việt](../vi/volumes/F25-tensor-categories.md).

[Awesome Math 3.0](../README.md) / [Foundations](../shelves/F-foundations.md) / F25

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [F14 Monoidal Categories](../volumes/F14-monoidal-categories.md), [A9 Lie Algebras](../volumes/A9-lie-algebras.md).

Read next: [X7 Topological Field Theory](../volumes/X7-topological-field-theory.md).

## Why read it

Fusion and modular tensor categories are the algebra behind quantum invariants of knots and 3-manifolds, behind subfactors, and behind the anyons of topological quantum computing. This volume takes you to the classification problems that drive the field.

**Milestone.** The rank-finiteness theorem of Bruillard, Ng, Rowell and Wang (2016): for each $n$ there are finitely many modular tensor categories of rank $n$, up to equivalence.

## Start here

The books that most chapters of this volume cite.

- [Quantum Invariants of Knots and 3-Manifolds](https://doi.org/10.1515/9783110435221) - Vladimir G. Turaev, 2016, book, De Gruyter. Builds invariants of knots and 3-manifolds and topological quantum field theories from modular categories, after the work of Reshetikhin and Turaev.
- [Lectures on Tensor Categories and Modular Functors](https://doi.org/10.1090/ulect/021) - Bojko Bakalov and Alexander Kirillov, 2001, book, American Mathematical Society. Lectures on braided, ribbon and modular tensor categories and their link to 3-dimensional topological field theory, 2-dimensional modular functors and conformal field theory.

## Chapters in the plan

1 Fusion categories and their Grothendieck rings; 2 Frobenius-Perron dimensions; 3 Module categories and Morita equivalence; 4 The Drinfeld centre; 5 Braided fusion categories and modular tensor categories; 6 Modular data and the congruence subgroup theorem; 7 Quantum groups at roots of unity and their fusion categories; 8 Subfactors and exotic fusion categories; 9 Rank-finiteness and the classification of modular categories of small rank; 10 Symmetric tensor categories in positive characteristic; 11 Fusion 2-categories; 12 Open problems: the property F conjecture and the reach of quantum groups.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Lectures on Tensor Categories and Modular Functors](https://doi.org/10.1090/ulect/021) - Bojko Bakalov and Alexander Kirillov, 2001, book, American Mathematical Society. Lectures on braided, ribbon and modular tensor categories and their link to 3-dimensional topological field theory, 2-dimensional modular functors and conformal field theory.
- [Quantum Invariants of Knots and 3-Manifolds](https://doi.org/10.1515/9783110435221) - Vladimir G. Turaev, 2016, book, De Gruyter. Builds invariants of knots and 3-manifolds and topological quantum field theories from modular categories, after the work of Reshetikhin and Turaev.
- [Congruence Subgroups and Generalized Frobenius-Schur Indicators](https://doi.org/10.1007/s00220-010-1096-6) - Siu-Hung Ng and Peter Schauenburg, 2010, article (free), Communications in Mathematical Physics. Defines generalized Frobenius-Schur indicators for a class of tensor categories and uses them to prove that the kernel of the modular representation of a modular category is a congruence subgroup.

## Sources in the plan

Etingof, Gelaki, Nikshych and Ostrik, Tensor Categories (2015); Bakalov and Kirillov, Lectures on Tensor Categories and Modular Functors (2001); Turaev, Quantum Invariants of Knots and 3-Manifolds (2016).

### Recent research in the plan

The congruence property of modular data (Ng and Schauenburg, 2010); rank-finiteness (Bruillard, Ng, Rowell and Wang, 2016) and the classification of modular categories of small rank; the extended Haagerup subfactor and its fusion categories (Bigelow, Morrison, Peters and Snyder, 2012), which no quantum group is known to give; Frobenius exact symmetric tensor categories in positive characteristic (Coulembier, Etingof and Ostrik); fusion 2-categories (Douglas and Reutter); the classification of topological orders in terms of higher fusion categories (Johnson-Freyd); the property F conjecture on braid group images, open.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/CategoryTheory/Monoidal` (`Braided`, `Rigid`, `Linear.lean`, `Center.lean`), `Mathlib/RingTheory/HopfAlgebra`, `Mathlib/Algebra/Lie`. Fusion and modular categories are not in Mathlib; the main theorems are stated where the monoidal library allows.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
