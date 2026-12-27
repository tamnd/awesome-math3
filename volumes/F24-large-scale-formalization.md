# F24 Large-Scale Formalization

[Awesome Math 3.0](../README.md) / [Foundations](../shelves/F-foundations.md) / F24

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [F7 Type Theory](../volumes/F7-type-theory.md), [A10 Homological Algebra](../volumes/A10-homological-algebra.md).

Read next: [X13 Mathematics and Machine Learning](../volumes/X13-mathematics-and-machine-learning.md).

## Why read it

Since 2020, research mathematics has been checked by computer within months of its discovery, in projects of dozens of people. This volume teaches how such a project works: how to design definitions that scale, how to plan with a blueprint, and what the large projects of the last twenty years have taught.

**Milestone.** The blueprint method: a research paper turned into a dependency graph of Lean statements and carried to a complete formal proof, with the formalization of the polynomial Freiman-Ruzsa theorem (2023) as the worked case.

## Chapters in the plan

1 What a formal proof is worth: trusted kernels and the de Bruijn criterion; 2 The four colour theorem and the odd order theorem in Coq; 3 Flyspeck and the Kepler conjecture; 4 Libraries at scale: the design of Mathlib, its algebraic hierarchy and its maintenance; 5 Blueprints and dependency graphs; 6 The liquid tensor experiment; 7 The polynomial Freiman-Ruzsa theorem, from proof to formal proof in weeks; 8 Fermat's Last Theorem in Lean: the plan and the state of the project; 9 Collaborative mathematics: the equational theories project; 10 Proofs that need computation: certified computation and the busy beaver value BB(5); 11 Automation in large projects; 12 Open problems of the field.

## Sources in the plan

Avigad, Mathematics and the formal turn, Bull. AMS (2024); Buzzard, What is the point of computers? A question for pure mathematicians (ICM 2022); The mathlib Community, The Lean Mathematical Library (CPP 2020).

### Recent research in the plan

The odd order theorem in Coq (Gonthier and others, 2012); the formal proof of the Kepler conjecture (Flyspeck, completed 2014, published 2017); the liquid tensor experiment, which checked a theorem of Clausen and Scholze in Lean (completed 2022); the end of the port of Mathlib to Lean 4 (2023); the proof of the polynomial Freiman-Ruzsa conjecture by Gowers, Green, Manners and Tao (November 2023) and its formalization in Lean in about three weeks; the project led by Kevin Buzzard, begun in 2024, to formalize a proof of Fermat's Last Theorem and reduce it to results known in the 1980s; the equational theories project (2024) that settled all implications between thousands of laws of magmas; the value BB(5) = 47,176,870 with a proof checked in Coq (2024).

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

The library as a whole is the object of study; the chapters use `Mathlib/Condensed` (from the liquid tensor experiment), `Mathlib/Combinatorics/Additive` (`PluenneckeRuzsa.lean`, `RuzsaCovering.lean`, `ApproximateSubgroup.lean`), `Mathlib/NumberTheory/FLT` (exponents 3 and 4) and `Mathlib/Tactic`.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
