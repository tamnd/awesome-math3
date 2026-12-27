# F23 Univalent Foundations

[Awesome Math 3.0](../README.md) / [Foundations](../shelves/F-foundations.md) / F23

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [F10 Topos Theory](../volumes/F10-topos-theory.md), [F11 Homotopy Type Theory](../volumes/F11-homotopy-type-theory.md), [G10 Homotopy Theory](../volumes/G10-homotopy-theory.md).

## Why read it

F11 taught homotopy type theory from the inside. This volume asks what it means: which mathematical worlds it describes, how univalence can compute, and how far synthetic homotopy theory and synthetic higher category theory reach. It is the research field where logic, topology and higher categories meet.

**Milestone.** Shulman's theorem (2019): every Grothendieck (∞,1)-topos is a model of homotopy type theory with strict univalent universes.

## Chapters in the plan

1 The semantics of dependent type theory: categories with families and natural models; 2 The simplicial set model of univalent foundations; 3 Cubical sets and the model of Cohen, Coquand, Huber and Mörtberg; 4 Cubical type theory: univalence that computes, and canonicity; 5 Higher inductive types in models; 6 Univalent universes in every (∞,1)-topos; 7 Synthetic homotopy theory: Blakers-Massey and $\pi_4(S^3)$; 8 Modal and cohesive type theory; 9 Simplicial type theory and synthetic ∞-categories; 10 Synthetic algebraic geometry; 11 Proof assistants for univalent mathematics; 12 Open problems.

## Sources in the plan

Kapulkin and Lumsdaine, The Simplicial Model of Univalent Foundations (after Voevodsky), JEMS (2021); Shulman, All (∞,1)-toposes have strict univalent universes (preprint, 2019); Riehl and Verity, Elements of ∞-Category Theory (2022).

### Recent research in the plan

The simplicial model (Kapulkin and Lumsdaine, after Voevodsky; published 2021); cubical type theory (Cohen, Coquand, Huber and Mörtberg, 2018), Huber's canonicity theorem and Cubical Agda; Shulman's univalent universes in every (∞,1)-topos (2019); the homotopy-theoretic Blakers-Massey theorem proved in type theory (Favonia, Finster, Licata and Lumsdaine, 2016); Brunerie's $\pi_4(S^3) \simeq \mathbb{Z}/2$ (2016) and the computation of the Brunerie number (Ljungström and Mörtberg); synthetic ∞-categories (Riehl and Shulman, 2017); synthetic algebraic geometry (Cherubini, Coquand and Hutzler); higher observational type theory, in progress; the UniMath library in Rocq (formerly Coq).

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

The semantic side has a Lean target: `Mathlib/AlgebraicTopology/SimplicialSet` (`KanComplex`), `Mathlib/AlgebraicTopology/ModelCategory`, `Mathlib/AlgebraicTopology/Quasicategory`, `Mathlib/CategoryTheory/Sites`. The synthetic side cannot be stated in Lean, whose proof irrelevance is inconsistent with univalence (see F11); it is stated with a written reason, with pointers to the Agda and Rocq libraries.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
