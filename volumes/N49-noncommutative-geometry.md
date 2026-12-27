# N49 Noncommutative Geometry

[Awesome Math 3.0](../README.md) / [Analysis](../shelves/N-analysis.md) / N49

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [N14 Operator Algebras](../volumes/N14-operator-algebras.md), [N28 Index Theory](../volumes/N28-index-theory.md).

## Why read it

Gelfand duality says that a compact space is the same as a commutative C*-algebra. Noncommutative geometry takes noncommutative algebras as spaces and does geometry on them with spectral triples, K-theory and cyclic cohomology. It treats spaces that classical tools cannot: leaf spaces of foliations, duals of groups, and models of particle physics.

**Milestone.** The local index formula of Connes and Moscovici (1995) for spectral triples, which computes the index pairing by residues of zeta functions.

## Chapters in the plan

1 Gelfand duality as the starting point; 2 Noncommutative spaces from groups, foliations and dynamics; 3 K-theory and K-homology; 4 Spectral triples; 5 Cyclic cohomology and the Chern-Connes character; 6 The local index formula; 7 The Baum-Connes conjecture; 8 Counterexamples and Lafforgue's Banach KK-theory; 9 Connes' reconstruction theorem; 10 Noncommutative tori; 11 The spectral action and the standard model; 12 The Bost-Connes system and arithmetic.

## Sources in the plan

Connes, *Noncommutative Geometry* (1994); Higson and Roe, *Analytic K-Homology* (2000); Gracia-Bondía, Várilly and Figueroa, *Elements of Noncommutative Geometry* (2001); Connes and Marcolli, *Noncommutative Geometry, Quantum Fields and Motives* (2008).

### Recent research in the plan

Lafforgue (Inventiones, 2002): Banach KK-theory and the Baum-Connes conjecture for many groups with property (T). Higson, Lafforgue and Skandalis (GAFA, 2002): counterexamples to the Baum-Connes conjecture with coefficients. Chamseddine, Connes and Marcolli (2007): gravity and the standard model with neutrino mixing from the spectral action. Connes (2013): the reconstruction theorem for commutative spectral triples. Connes and Consani: the arithmetic site. Connes and van Suijlekom: spectral truncations and operator systems. As of December 2026 no refereed proof settles the Baum-Connes conjecture without coefficients for all discrete groups; preprints of OpenAI of September 2026 claim counterexamples.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/CStarAlgebra/GelfandDuality.lean`; little support for K-homology and cyclic cohomology.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
