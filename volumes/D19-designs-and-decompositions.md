# D19 Designs and Decompositions

[Awesome Math 3.0](../README.md) / [Discrete mathematics](../shelves/D-discrete-mathematics.md) / D19

Research. Status: planned. Size: 350 pages.

## Before and after

Read first: [D5 Coding Theory](../volumes/D5-coding-theory.md), [D7 Extremal Combinatorics](../volumes/D7-extremal-combinatorics.md).

## Why read it

Can the triples of a set be arranged so that every pair lies in exactly one? Can the edges of a complete graph be split into copies of a given tree? Questions of this kind were open for 150 years, and from 2014 a mix of randomness and absorption answered many of them. This volume teaches those methods.

**Milestone.** The existence of designs (Keevash, 2014; a second proof by Glock, Kühn, Lo and Osthus by iterative absorption): for fixed q, r and k, every large enough set whose size satisfies the divisibility conditions carries a Steiner system and, more generally, a design with these parameters.

## Chapters in the plan

1 Designs, Steiner systems and Kirkman's schoolgirls; 2 Algebraic constructions: finite geometries and difference sets; 3 Fisher's inequality and the Bruck-Ryser-Chowla theorem; 4 Latin squares and transversals; 5 The Rödl nibble and approximate designs; 6 Random greedy processes; 7 The absorption method; 8 Ringel's conjecture and packing trees; 9 Transversals in Latin squares: the Ryser-Brualdi-Stein conjecture; 10 Iterative absorption and graph decompositions; 11 High-girth Steiner triple systems; 12 The existence of designs.

## Sources in the plan

Colbourn and Dinitz (eds.), Handbook of Combinatorial Designs (2nd ed., 2007); Keevash, The existence of designs (2014); Glock, Kühn, Lo and Osthus, The existence of designs via iterative absorption (Mem. Amer. Math. Soc., 2023).

### Recent research in the plan

Keevash (2014) proved the existence conjecture for designs, and Glock, Kühn, Lo and Osthus gave a proof by iterative absorption. Montgomery, Pokrovskiy and Sudakov (2021) proved Ringel's conjecture for large n. Glock, Joos, Kim, Kühn and Osthus (2021) solved the Oberwolfach problem for large n. Kang, Kelly, Kühn, Methuku and Osthus (2023) proved the Erdős-Faber-Lovász conjecture for large n. Kwan, Sah, Sawhney and Simkin (2022) proved Erdős's conjecture on Steiner triple systems of high girth. Simkin (2021) found the asymptotics of the number of n-queens configurations. Montgomery (2023) proved that every large Latin square of order n has a partial transversal of size n - 1.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Combinatorics/Design/Defs.lean`, `Mathlib/Combinatorics/Hypergraph/Basic.lean`; little support beyond the definitions.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
