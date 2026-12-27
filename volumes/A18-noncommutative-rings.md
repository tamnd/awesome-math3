# A18 Noncommutative Rings

This page in Vietnamese: [Tiếng Việt](../vi/volumes/A18-noncommutative-rings.md).

[Awesome Math 3.0](../README.md) / [Algebra](../shelves/A-algebra.md) / A18

Graduate. Status: planned. Size: 400 pages.

## Before and after

Read first: [A6 Modules](../volumes/A6-modules.md).

Read next: [A29 Noncommutative Projective Geometry](../volumes/A29-noncommutative-projective-geometry.md).

## Why read it

Rings of differential operators, group algebras and quantum planes do not commute, and A6 covers only the Artinian ones. This volume treats the Noetherian rings that arise in analysis and physics: how to form fractions, how to measure their growth, and which rings satisfy a polynomial identity.

**Milestone.** Goldie's theorem: a semiprime right Goldie ring has a classical right ring of quotients, and that ring is semisimple Artinian.

## Start here

The books that most chapters of this volume cite.

- [An Introduction to Noncommutative Noetherian Rings](https://doi.org/10.1017/CBO9780511841699) - K. R. Goodearl and R. B. Warfield, Jr., 2004, book, Cambridge University Press. A first course built on examples such as the Weyl algebra and skew polynomial rings, from Goldie's theorem to prime ideals and localization.
- [Noncommutative Noetherian Rings](https://doi.org/10.1090/gsm/030) - J. C. McConnell and J. C. Robson, 2001, book, American Mathematical Society. A book on Ore localization, Goldie's theorem, rings of differential operators and Gelfand-Kirillov dimension.

## Chapters in the plan

1 The Weyl algebra and rings of differential operators; 2 Ore's condition and rings of fractions; 3 Prime and semiprime rings; 4 Goldie's theorem; 5 Primitive rings and Jacobson's density theorem; 6 Division algebras: cyclic algebras and crossed products; 7 Skew polynomial rings and quantum planes; 8 Polynomial identities and Kaplansky's theorem; 9 Central polynomials and Posner's theorem; 10 Gelfand-Kirillov dimension; 11 Bernstein's inequality and holonomic modules; 12 Open problems: Köthe's conjecture and Kaplansky's conjectures on group rings.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Noncommutative Noetherian Rings](https://doi.org/10.1090/gsm/030) - J. C. McConnell and J. C. Robson, 2001, book, American Mathematical Society. A book on Ore localization, Goldie's theorem, rings of differential operators and Gelfand-Kirillov dimension.
- [An Introduction to Noncommutative Noetherian Rings](https://doi.org/10.1017/CBO9780511841699) - K. R. Goodearl and R. B. Warfield, Jr., 2004, book, Cambridge University Press. A first course built on examples such as the Weyl algebra and skew polynomial rings, from Goldie's theorem to prime ideals and localization.
- [The Structure of Prime Rings Under Ascending Chain Conditions](https://doi.org/10.1112/plms/s3-8.4.589) - A. W. Goldie, 1958, article, Proceedings of the London Mathematical Society. The paper that proves the milestone of the volume, that a prime right Goldie ring has a simple Artinian ring of quotients.
- [The Jacobian Conjecture is Stably Equivalent to the Dixmier Conjecture](https://doi.org/10.17323/1609-4514-2007-7-2-209-218) - A. Belov-Kanel and M. Kontsevich, 2007, article, Moscow Mathematical Journal. Proves by reduction to positive characteristic that the Jacobian conjecture in dimension 2n implies the Dixmier conjecture for the n-th Weyl algebra, so that the two conjectures are stably equivalent.

## Sources in the plan

McConnell and Robson, Noncommutative Noetherian Rings (2001); Goodearl and Warfield, An Introduction to Noncommutative Noetherian Rings (2004); Lam, A First Course in Noncommutative Rings (2001).

### Recent research in the plan

Gardam's counterexample to Kaplansky's unit conjecture for group rings of torsion-free groups (2021), found with a computer search; the stable equivalence of the Dixmier conjecture on the Weyl algebra and the Jacobian conjecture (Belov-Kanel and Kontsevich; Tsuchimoto); the classification of algebras of small Gelfand-Kirillov dimension. As of December 2026 no refereed answer is known to the zero divisor conjecture for torsion-free groups; a preprint of OpenAI of September 2026 claims a counterexample over the field with two elements.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/RingTheory/OreLocalization`, `Mathlib/RingTheory/Jacobson`, `Mathlib/RingTheory/SimpleModule`, `Mathlib/Algebra/Azumaya`. Polynomial identities and Gelfand-Kirillov dimension have little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
