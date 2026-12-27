# A20 Kac-Moody Algebras

[Awesome Math 3.0](../README.md) / [Algebra](../shelves/A-algebra.md) / A20

Graduate. Status: planned. Size: 400 pages.

## Before and after

Read first: [A9 Lie Algebras](../volumes/A9-lie-algebras.md).

Read next: [A31 Quantum Groups](../volumes/A31-quantum-groups.md).

## Why read it

Drop the finiteness condition from a Cartan matrix and you get infinite-dimensional Lie algebras with the same combinatorics. The affine ones are loop algebras; their characters are modular forms, and their denominator identities are the Macdonald identities, which contain Jacobi's triple product. This volume is the bridge from Lie theory to number theory and to conformal field theory.

**Milestone.** The Weyl-Kac character formula for integrable highest weight modules, with the Macdonald identities as the denominator identities of the affine algebras.

## Chapters in the plan

1 Generalized Cartan matrices; 2 Kac-Moody algebras by generators and relations; 3 The invariant bilinear form; 4 Real and imaginary roots and the Weyl group; 5 Affine algebras as central extensions of loop algebras; 6 Integrable highest weight modules; 7 The Weyl-Kac character formula; 8 The Macdonald identities and Jacobi's triple product; 9 The Virasoro algebra and the Sugawara construction; 10 Theta functions and the modular invariance of characters; 11 Vertex operator constructions of the basic representation; 12 Borcherds algebras and monstrous moonshine: an overview.

## Sources in the plan

Kac, Infinite Dimensional Lie Algebras (1990); Carter, Lie Algebras of Finite and Affine Type (2005); Kac and Raina, Bombay Lectures on Highest Weight Representations (1987).

### Recent research in the plan

Umbral moonshine (Cheng, Duncan and Harvey, 2014) and its proof (Duncan, Griffin and Ono, 2015); the categorification of Kac-Moody algebras by Khovanov, Lauda and Rouquier (A31); the Feigin-Frenkel centre of the affine algebra at the critical level, an input to geometric Langlands; Kac-Moody groups over finite fields as lattices in the automorphism groups of buildings.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support: `Mathlib/Algebra/Lie` (`Loop.lean`, `Weights`), `Mathlib/LinearAlgebra/RootSystem`. Kac-Moody algebras are not in Mathlib.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
