# F23 Univalent Foundations

This page in Vietnamese: [Tiếng Việt](../vi/volumes/F23-univalent-foundations.md).

[Awesome Math 3.0](../README.md) / [Foundations](../shelves/F-foundations.md) / F23

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [F10 Topos Theory](../volumes/F10-topos-theory.md), [F11 Homotopy Type Theory](../volumes/F11-homotopy-type-theory.md), [G10 Homotopy Theory](../volumes/G10-homotopy-theory.md).

## Why read it

F11 taught homotopy type theory from the inside. This volume asks what it means: which mathematical worlds it describes, how univalence can compute, and how far synthetic homotopy theory and synthetic higher category theory reach. It is the research field where logic, topology and higher categories meet.

**Milestone.** Shulman's theorem (2019): every Grothendieck (∞,1)-topos is a model of homotopy type theory with strict univalent universes.

## Start here

The books that most chapters of this volume cite.

- [Elements of ∞-Category Theory](https://emilyriehl.github.io/files/elements.pdf) - Emily Riehl and Dominic Verity, 2022, book (free), Cambridge University Press. [doi](https://doi.org/10.1017/9781108936880). Develops ∞-category theory model-independently in an ∞-cosmos, with adjunctions, limits, fibrations and the Yoneda lemma; the authors give a free PDF of the first edition.

## Chapters in the plan

1 The semantics of dependent type theory: categories with families and natural models; 2 The simplicial set model of univalent foundations; 3 Cubical sets and the model of Cohen, Coquand, Huber and Mörtberg; 4 Cubical type theory: univalence that computes, and canonicity; 5 Higher inductive types in models; 6 Univalent universes in every (∞,1)-topos; 7 Synthetic homotopy theory: Blakers-Massey and $\pi_4(S^3)$; 8 Modal and cohesive type theory; 9 Simplicial type theory and synthetic ∞-categories; 10 Synthetic algebraic geometry; 11 Proof assistants for univalent mathematics; 12 Open problems.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Elements of ∞-Category Theory](https://emilyriehl.github.io/files/elements.pdf) - Emily Riehl and Dominic Verity, 2022, book (free), Cambridge University Press. [doi](https://doi.org/10.1017/9781108936880). Develops ∞-category theory model-independently in an ∞-cosmos, with adjunctions, limits, fibrations and the Yoneda lemma; the authors give a free PDF of the first edition.
- [A Mechanization of the Blakers-Massey Connectivity Theorem in Homotopy Type Theory](https://doi.org/10.1145/2933575.2934545) - Kuen-Bang Hou (Favonia), Eric Finster and others, 2016, paper (free), Proceedings of the 31st Annual ACM/IEEE Symposium on Logic in Computer Science. Proves the Blakers-Massey connectivity theorem in homotopy type theory and checks the proof in Agda, which is an example of classical homotopy theory done synthetically.
- [On the homotopy groups of spheres in homotopy type theory](https://arxiv.org/abs/1606.05916) - Guillaume Brunerie, 2016, thesis (free), Université de Nice Sophia Antipolis. The PhD thesis that proves π_4(S^3) ≅ ℤ/2ℤ in homotopy type theory, by a constructive proof. Proposition 1.8.8 proves S^m * S^n ≃ S^(m+n+1), Section 1.9 states two cases of the flattening lemma without proof, and Proposition 2.5.5 uses S^1 * S^1 ≃ S^3 for the Hopf fibration.
- [A type theory for synthetic infty-categories](https://arxiv.org/abs/1705.07442) - Emily Riehl and Michael Shulman, 2017, preprint (free). Adds shapes and directed paths to homotopy type theory, so that one can define and prove results about infinity-categories inside type theory.
- [All (∞,1)-toposes have strict univalent universes](https://arxiv.org/abs/1904.07004) - Michael Shulman, 2019, preprint (free). Shows that each Grothendieck (∞,1)-topos is presented by a model category that interprets homotopy type theory with strict univalent universes. First version of 15 April 2019, second version of 26 April 2019. The arXiv page named no journal on 29 December 2026, so the result is not refereed.

## Sources in the plan

Kapulkin and Lumsdaine, The Simplicial Model of Univalent Foundations (after Voevodsky), JEMS (2021); Shulman, All (∞,1)-toposes have strict univalent universes (preprint, 2019); Riehl and Verity, Elements of ∞-Category Theory (2022).

## People

The people whose works this volume cites most, and the people chosen for it.

- **Emily Riehl** - Volumes: [F6](../volumes/F6-category-theory.md), [F10](../volumes/F10-topos-theory.md), [F11](../volumes/F11-homotopy-type-theory.md), [F14](../volumes/F14-monoidal-categories.md), [F23](../volumes/F23-univalent-foundations.md). Cited works: 3.
- **Michael Shulman** - Volumes: [F7](../volumes/F7-type-theory.md), [F10](../volumes/F10-topos-theory.md), [F11](../volumes/F11-homotopy-type-theory.md), [F23](../volumes/F23-univalent-foundations.md). Cited works: 9.

## Recent research in the plan

The simplicial model (Kapulkin and Lumsdaine, after Voevodsky; published 2021); cubical type theory (Cohen, Coquand, Huber and Mörtberg, 2018), Huber's canonicity theorem and Cubical Agda; Shulman's univalent universes in every (∞,1)-topos (2019); the homotopy-theoretic Blakers-Massey theorem proved in type theory (Favonia, Finster, Licata and Lumsdaine, 2016); Brunerie's $\pi_4(S^3) \simeq \mathbb{Z}/2$ (2016) and the computation of the Brunerie number (Ljungström and Mörtberg); synthetic ∞-categories (Riehl and Shulman, 2017); synthetic algebraic geometry (Cherubini, Coquand and Hutzler); higher observational type theory, in progress; the UniMath library in Rocq (formerly Coq).

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

The semantic side has a Lean target: `Mathlib/AlgebraicTopology/SimplicialSet` (`KanComplex`), `Mathlib/AlgebraicTopology/ModelCategory`, `Mathlib/AlgebraicTopology/Quasicategory`, `Mathlib/CategoryTheory/Sites`. The synthetic side cannot be stated in Lean, whose proof irrelevance is inconsistent with univalence (see F11); it is stated with a written reason, with pointers to the Agda and Rocq libraries.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `90b7cc1`, 1 January 2027, release v0.1.98. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
