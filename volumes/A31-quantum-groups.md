# A31 Quantum Groups

[Awesome Math 3.0](../README.md) / [Algebra](../shelves/A-algebra.md) / A31

Research. Status: planned. Size: 450 pages.

## Before and after

Read first: [A11 Algebraic Groups](../volumes/A11-algebraic-groups.md), [A20 Kac-Moody Algebras](../volumes/A20-kac-moody-algebras.md).

## Why read it

Deform the enveloping algebra of a Lie algebra by a parameter $q$ and you get a Hopf algebra with an R-matrix that solves the Yang-Baxter equation. At $q = 0$ its representations become combinatorics (crystals); its canonical basis has positivity that only geometry or categorification explains. This volume treats quantum groups as algebra; their tensor categories are on shelf F.

**Milestone.** The canonical basis: the negative part of a quantum group has a unique basis that is bar-invariant and congruent to a PBW basis modulo $q^{-1}$, and it agrees with Kashiwara's global crystal basis (Lusztig, 1990; Kashiwara, 1991).

## Chapters in the plan

1 Hopf algebras and the quantum plane; 2 $U_q(\mathfrak{sl}_2)$ and its representations; 3 Drinfeld-Jimbo quantum groups; 4 The quantum double and the universal R-matrix; 5 Braid group actions and PBW bases; 6 Lusztig's canonical basis; 7 Kashiwara's crystal bases and crystals; 8 Quantum groups at roots of unity; 9 Quantum affine algebras and their finite-dimensional representations; 10 KLR algebras and the categorification of quantum groups; 11 Canonical bases from categorification; 12 iquantum groups and their canonical bases.

## Sources in the plan

Jantzen, Lectures on Quantum Groups (1996); Lusztig, Introduction to Quantum Groups (1993); Kassel, Quantum Groups (1995); Hong and Kang, Introduction to Quantum Groups and Crystal Bases (2002).

### Recent research in the plan

The categorification of quantum groups by Khovanov and Lauda (2009) and by Rouquier (2008), and the proof that indecomposable projective modules give the canonical basis in characteristic 0 (Varagnolo and Vasserot, 2011; Rouquier, 2012); categorification of tensor products (Webster); canonical bases for iquantum groups (Bao and Wang, 2018); generalized quantum affine Schur-Weyl duality (Kang, Kashiwara and Kim, 2018); cluster structures on categories of modules over quantum affine algebras (Hernandez and Leclerc, 2010).

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support: `Mathlib/RingTheory/HopfAlgebra`, `Mathlib/CategoryTheory/Monoidal/Braided`, `Mathlib/Algebra/Lie`.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
