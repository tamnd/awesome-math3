# A11 Algebraic Groups

[Awesome Math 3.0](../README.md) / [Algebra](../shelves/A-algebra.md) / A11

Graduate. Status: planned. Size: 450 pages.

## Before and after

Read first: [A9 Lie Algebras](../volumes/A9-lie-algebras.md), [A10 Homological Algebra](../volumes/A10-homological-algebra.md), [G7 Algebraic Varieties](../volumes/G7-algebraic-varieties.md), [F14 Monoidal Categories](../volumes/F14-monoidal-categories.md).

Read next: [A12 Geometric Representation Theory](../volumes/A12-geometric-representation-theory.md), [A21 Representations of p-adic Groups](../volumes/A21-representations-of-p-adic-groups.md), [A26 Representations of Finite Groups of Lie Type](../volumes/A26-finite-groups-of-lie-type.md), [A31 Quantum Groups](../volumes/A31-quantum-groups.md), [G23 Stacks and Moduli](../volumes/G23-stacks-and-moduli.md), [G30 Lattices and Rigidity](../volumes/G30-lattices-and-rigidity.md).

## Why read it

Matrix groups such as $\mathrm{GL}_n$, $\mathrm{SL}_n$ and the orthogonal and symplectic groups are defined by polynomial equations, so they make sense over any field, finite or p-adic. This volume classifies the reductive ones by root data. It is the setting of the Langlands program and of the finite groups of Lie type.

**Milestone.** The isomorphism and existence theorems: split reductive groups over a field correspond one to one to reduced root data.

## Chapters in the plan

1 Affine group schemes and Hopf algebras; 2 Linear algebraic groups and their Lie algebras; 3 The Jordan decomposition; 4 Tori and diagonalizable groups; 5 Solvable groups and Borel's fixed point theorem; 6 Borel and parabolic subgroups; 7 Reductive groups and root data; 8 The Bruhat decomposition; 9 The classification over an algebraically closed field; 10 Representations of reductive groups and highest weights; 11 Forms over other fields and Galois cohomology; 12 The Langlands dual group.

## Sources in the plan

Milne, Algebraic Groups (2017); Springer, Linear Algebraic Groups (1998); Borel, Linear Algebraic Groups (1991).

### Recent research in the plan

The classification of pseudo-reductive groups over imperfect fields (Conrad, Gabber and Prasad, 2010), which completed the structure theory of smooth affine groups; a new approach to Bruhat-Tits theory by Kaletha and Prasad (2023); the essential dimension of algebraic groups, which counts the parameters needed to describe torsors; the representation theory of reductive groups in positive characteristic, where the character formula of simple modules is still open for small primes (see A12 and A26).

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support: `Mathlib/AlgebraicGeometry/Group`, `Mathlib/RingTheory/HopfAlgebra`, `Mathlib/LinearAlgebra/RootSystem`. The structure theory of reductive groups is not in Mathlib; the main theorems are stated with a written reason.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
