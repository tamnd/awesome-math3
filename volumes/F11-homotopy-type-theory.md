# F11 Homotopy Type Theory

[Awesome Math 3.0](../README.md) / [Foundations](../shelves/F-foundations.md) / F11

Graduate. Status: planned. Size: 450 pages.

## Before and after

Read first: [F7 Type Theory](../volumes/F7-type-theory.md), [G5 Algebraic Topology](../volumes/G5-algebraic-topology.md).

Read next: [F23 Univalent Foundations](../volumes/F23-univalent-foundations.md).

## Why read it

In homotopy type theory a proof of an equality is a path, and types behave like spaces. You can compute homotopy groups of spheres by writing programs, and isomorphic structures are equal by an axiom. It is a second foundation of mathematics beside sets and the type theory of Lean.

**Milestone.** The Freudenthal suspension theorem in homotopy type theory, and its corollary $\pi_n(S^n) \simeq \mathbb{Z}$ for all $n \geq 1$.

## Chapters in the plan

1 Martin-Löf type theory and identity types; 2 Paths, transport and the groupoid laws; 3 Homotopies, equivalences and contractible types; 4 The univalence axiom and function extensionality; 5 Propositions, sets and the hierarchy of n-types; 6 Higher inductive types: the circle, suspensions, pushouts; 7 Truncations and the image factorization; 8 The fundamental group of the circle; 9 Covering spaces and the Hopf fibration; 10 The Freudenthal suspension theorem; 11 Univalent mathematics: the structure identity principle; 12 Homotopy type theory and Lean.

## Sources in the plan

The Univalent Foundations Program, Homotopy Type Theory (2013); Rijke, Introduction to Homotopy Type Theory (2022); Hatcher, Algebraic Topology (2002), for the classical side.

### Recent research in the plan

The Homotopy Type Theory book (2013); the proof that $\pi_1(S^1) \simeq \mathbb{Z}$ by Licata and Shulman (2013); Brunerie's proof that $\pi_4(S^3) \simeq \mathbb{Z}/2$ (thesis, 2016), and the later computation in Cubical Agda that the Brunerie number is $\pm 2$ (Ljungström and Mörtberg); cubical type theory (Cohen, Coquand, Huber and Mörtberg, 2018) and Cubical Agda, in which univalence computes; Shulman's models in every (∞,1)-topos (2019); synthetic ∞-categories in simplicial type theory (Riehl and Shulman, 2017). F23 takes these further.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Lean 4 has definitional proof irrelevance: its equality `a = b` is a proposition, and any two proofs of it are equal. Univalence would give two different proofs of `Bool = Bool`, one from each self-equivalence of `Bool`, so univalence is inconsistent with Lean and the synthetic theorems of F11 cannot be Lean theorems about Lean types. The Lean target is a written reason (D6) for each synthetic statement, and a model in Lean for the semantic ones: Kan complexes in `Mathlib/AlgebraicTopology/SimplicialSet` (`KanComplex`), `Mathlib/AlgebraicTopology/Quasicategory`, and the classical facts in `Mathlib/Topology/Homotopy` and `Mathlib/AlgebraicTopology/FundamentalGroupoid`.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
