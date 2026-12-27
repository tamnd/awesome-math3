# D20 Linear Extensions and Order Dimension

[Awesome Math 3.0](../README.md) / [Discrete mathematics](../shelves/D-discrete-mathematics.md) / D20

Research. Status: planned. Size: 350 pages.

## Before and after

Read first: [D13 Posets, Lattices and Matroids](../volumes/D13-posets-lattices-matroids.md), [D15 Randomized Algorithms](../volumes/D15-randomized-algorithms.md).

## Why read it

A finite poset is the simplest structure of incomplete information: some pairs are compared, others are not. How many ways are there to complete it to a total order, how fast can you sample one, how many comparisons finish the sort, and how many total orders are needed to describe it? This volume follows these questions to work of 2013 to 2025, where convex geometry and complexity theory meet.

**Milestone.** Stanley's inequality and its equality cases: the number N_k of linear extensions that put a fixed element in position k is log-concave in k (Stanley, 1981, by the Alexandrov-Fenchel inequality), and the cases of equality are those found by Shenfeld and van Handel (2023).

## Chapters in the plan

1 Counting linear extensions is #P-complete; 2 Sampling linear extensions and approximate counting; 3 Sorting under partial information; 4 Correlation inequalities for linear extensions: the XYZ inequality; 5 Dimension theory: the theorems of Dushnik-Miller and Hiraguchi; 6 Dimension and the cover graph: planarity and treewidth; 7 Local and Boolean dimension; 8 Antichains in the Boolean lattice and the Dedekind numbers; 9 Mixed volumes and the Alexandrov-Fenchel inequality, as far as needed; 10 Stanley's inequality; 11 Equality cases of Stanley's inequality.

## Sources in the plan

Trotter, Combinatorics and Partially Ordered Sets: Dimension Theory (1992); Stanley, Two combinatorial applications of the Aleksandrov-Fenchel inequalities (J. Combin. Theory Ser. A, 1981); Shenfeld and van Handel, The extremals of the Alexandrov-Fenchel inequality for convex polytopes (Acta Math., 2023).

### Recent research in the plan

Cardinal, Fiorini, Joret, Jungers and Munro (2013) gave a polynomial algorithm for sorting under partial information with a number of comparisons within a constant factor of the information bound. Streib and Trotter (2014) proved that posets of bounded height with planar cover graphs have bounded dimension, and Joret, Micek, Milans, Trotter, Walczak and Wang (2016) extended this to cover graphs of bounded treewidth. Shenfeld and van Handel (2023) found the extremals of the Alexandrov-Fenchel inequality for polytopes and with them the equality cases of Stanley's inequality, and Chan and Pak (2023) showed that the equality cases of some Stanley-type inequalities cannot be described in the polynomial hierarchy unless it collapses. The ninth Dedekind number, the number of antichains in the Boolean lattice on nine elements, was computed in 2023 by two independent groups. The 1/3-2/3 conjecture is open.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Order/Extension/Linear.lean`, `Mathlib/Order/Antichain.lean`; linear extension counts and dimension have little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
