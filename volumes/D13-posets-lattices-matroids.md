# D13 Posets, Lattices and Matroids

[Awesome Math 3.0](../README.md) / [Discrete mathematics](../shelves/D-discrete-mathematics.md) / D13

Graduate. Status: planned. Size: 400 pages.

## Before and after

Read first: [D2 Combinatorics](../volumes/D2-combinatorics.md), [D3 Graph Theory](../volumes/D3-graph-theory.md).

Read next: [D20 Linear Extensions and Order Dimension](../volumes/D20-linear-extensions-and-dimension.md), [X11 Combinatorial Hodge Theory](../volumes/X11-combinatorial-hodge-theory.md).

## Why read it

A poset is the right setting for chains, antichains and Möbius inversion; a lattice of flats is the right setting for independence in linear algebra and graphs. This volume develops both, and it ends with a theorem that counts the regions cut out by hyperplanes using only the lattice of their intersections.

**Milestone.** Zaslavsky's theorem: a real hyperplane arrangement has (-1)^n chi(-1) regions and |chi(1)| bounded regions, where chi is the characteristic polynomial of its lattice of flats.

## Chapters in the plan

1 Chains and antichains: the theorems of Dilworth and Mirsky; 2 Linear extensions and the 1/3-2/3 conjecture; 3 The dimension of a poset; 4 Lattices: distributive, modular and semimodular; 5 Birkhoff's representation theorem for finite distributive lattices; 6 Möbius functions of lattices: the theorems of Weisner and Crapo; 7 Order complexes and Philip Hall's theorem; 8 Matroids: independence, rank, circuits and closure; 9 Geometric lattices and lattices of flats; 10 Minors, duality and representability; 11 The Tutte polynomial and deletion-contraction invariants; 12 Hyperplane arrangements and the characteristic polynomial; 13 Zaslavsky's theorem.

## Sources in the plan

Stanley, Enumerative Combinatorics, Volume 1, chapter 3 (2nd ed., 2012); Davey and Priestley, Introduction to Lattices and Order (2nd ed., 2002); Oxley, Matroid Theory (2nd ed., 2011); Stanley, An introduction to hyperplane arrangements (2007).

### Recent research in the plan

Adiprasito, Huh and Katz (2018) proved the log-concavity of the coefficients of the characteristic polynomial of every matroid (X11 Combinatorial Hodge Theory). Geelen, Gerards and Whittle announced (2013) a proof of Rota's conjecture that matroids representable over a fixed finite field have finitely many excluded minors; the write-up is in progress. Pokrovskiy (2020) proved an asymptotic form of Rota's basis conjecture. The 1/3-2/3 conjecture on linear extensions is open, and the best constant is that of Brightwell, Felsner and Trotter (1995).

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Order` (`Lattice.lean`, `ModularLattice.lean`, `Birkhoff.lean`, `Atoms`, `Grade.lean`, `Extension/Linear.lean`, `Antichain.lean`), `Mathlib/Combinatorics/Matroid` (`Rank`, `Minor`, `Dual.lean`, `Closure.lean`, `Circuit.lean`), `Mathlib/Combinatorics/Enumerative/IncidenceAlgebra.lean`; Dilworth's theorem, the Tutte polynomial and arrangements have little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
