# A27 The Homological Conjectures

This page in Vietnamese: [Tiếng Việt](../vi/volumes/A27-homological-conjectures.md).

[Awesome Math 3.0](../README.md) / [Algebra](../shelves/A-algebra.md) / A27

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [A16 Cohen-Macaulay Rings](../volumes/A16-cohen-macaulay-rings.md), [T14 p-adic Hodge Theory](../volumes/T14-p-adic-hodge-theory.md).

## Why read it

In the 1970s Hochster stated a family of conjectures on local rings that all follow from one: the existence of big Cohen-Macaulay algebras. They were proved in characteristic $p$ by the Frobenius map, but mixed characteristic resisted for forty years, until perfectoid methods from arithmetic geometry settled them. This volume tells both proofs.

**Milestone.** The direct summand theorem (André, 2018): a regular ring is a direct summand, as a module, of every module-finite extension ring.

## Start here

The books that most chapters of this volume cite.

- [Cohen-Macaulay Rings](https://doi.org/10.1017/CBO9780511608681) - Winfried Bruns and H. Jürgen Herzog, 1998, book, Cambridge University Press. A book on depth, Cohen-Macaulay and Gorenstein rings, canonical modules, Stanley-Reisner rings and Hilbert functions.
- [Topics in the Homological Theory of Modules over Commutative Rings](https://doi.org/10.1090/cbms/024) - Melvin Hochster, 1975, book, American Mathematical Society. The lectures that set out the homological conjectures, with big Cohen-Macaulay modules and the reduction to characteristic p.

## Chapters in the plan

1 Hochster's homological conjectures and how they imply each other; 2 Frobenius and tight closure in characteristic $p$; 3 Big Cohen-Macaulay algebras in characteristic $p$; 4 The new intersection theorem; 5 Why mixed characteristic is hard; 6 Perfectoid rings and almost mathematics; 7 André's flatness lemma and the direct summand theorem; 8 Big Cohen-Macaulay algebras in mixed characteristic; 9 Bhatt's theorem on the absolute integral closure; 10 Singularities in mixed characteristic: perfectoid test ideals; 11 Serre's positivity conjecture and the minimal model program in mixed characteristic.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Topics in the Homological Theory of Modules over Commutative Rings](https://doi.org/10.1090/cbms/024) - Melvin Hochster, 1975, book, American Mathematical Society. The lectures that set out the homological conjectures, with big Cohen-Macaulay modules and the reduction to characteristic p.
- [Cohen-Macaulay Rings](https://doi.org/10.1017/CBO9780511608681) - Winfried Bruns and H. Jürgen Herzog, 1998, book, Cambridge University Press. A book on depth, Cohen-Macaulay and Gorenstein rings, canonical modules, Stanley-Reisner rings and Hilbert functions.
- [On the direct summand conjecture and its derived variant](https://doi.org/10.1007/s00222-017-0768-7) - Bhargav Bhatt, 2017, article (free), Inventiones mathematicae. A short proof of the derived direct summand conjecture with perfectoid methods, which builds on the work of André.

## Sources in the plan

Hochster, Topics in the Homological Theory of Modules over Commutative Rings (1975); Bruns and Herzog, Cohen-Macaulay Rings (1998); Scholze, Perfectoid Spaces (2012).

### Recent research in the plan

André's proof of the direct summand conjecture and the existence of big Cohen-Macaulay algebras (2018); Bhatt's derived proof of the direct summand theorem (2018) and his theorem that the absolute integral closure of an excellent local domain of mixed characteristic is Cohen-Macaulay modulo $p$ (2020); perfectoid singularities and multiplier ideals in mixed characteristic (Ma and Schwede); the minimal model program for threefolds in mixed characteristic by Bhatt, Ma, Patakfalvi, Schwede, Tucker, Waldron and Witaszek. As of December 2026 no refereed proof is known of Serre's positivity conjecture for intersection multiplicities in ramified mixed characteristic; a preprint of OpenAI of September 2026 claims one.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support: `Mathlib/RingTheory/Perfectoid`, `Mathlib/RingTheory/WittVector`, `Mathlib/RingTheory/Regular`.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
