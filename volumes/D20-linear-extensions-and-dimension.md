# D20 Linear Extensions and Order Dimension

This page in Vietnamese: [Tiếng Việt](../vi/volumes/D20-linear-extensions-and-dimension.md).

[Awesome Math 3.0](../README.md) / [Discrete mathematics](../shelves/D-discrete-mathematics.md) / D20

Research. Status: planned. Size: 350 pages.

## Before and after

Read first: [D13 Posets, Lattices and Matroids](../volumes/D13-posets-lattices-matroids.md), [D15 Randomized Algorithms](../volumes/D15-randomized-algorithms.md).

## Why read it

A finite poset is the simplest structure of incomplete information: some pairs are compared, others are not. How many ways are there to complete it to a total order, how fast can you sample one, how many comparisons finish the sort, and how many total orders are needed to describe it? This volume follows these questions to work of 2013 to 2025, where convex geometry and complexity theory meet.

**Milestone.** Stanley's inequality and its equality cases: the number N_k of linear extensions that put a fixed element in position k is log-concave in k (Stanley, 1981, by the Alexandrov-Fenchel inequality), and the cases of equality are those found by Shenfeld and van Handel (2023).

## Start here

The books that most chapters of this volume cite.

- [Combinatorics and Partially Ordered Sets: Dimension Theory](https://doi.org/10.56021/9780801844256) - William T. Trotter, 1992, book, Johns Hopkins University Press. The monograph on the dimension of finite posets, which links dimension to graph theory, Ramsey theory, probabilistic methods, hypergraphs and computational geometry.

## Chapters in the plan

1 Counting linear extensions is #P-complete; 2 Sampling linear extensions and approximate counting; 3 Sorting under partial information; 4 Correlation inequalities for linear extensions: the XYZ inequality; 5 Dimension theory: the theorems of Dushnik-Miller and Hiraguchi; 6 Dimension and the cover graph: planarity and treewidth; 7 Local and Boolean dimension; 8 Antichains in the Boolean lattice and the Dedekind numbers; 9 Mixed volumes and the Alexandrov-Fenchel inequality, as far as needed; 10 Stanley's inequality; 11 Equality cases of Stanley's inequality.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Combinatorics and Partially Ordered Sets: Dimension Theory](https://doi.org/10.56021/9780801844256) - William T. Trotter, 1992, book, Johns Hopkins University Press. The monograph on the dimension of finite posets, which links dimension to graph theory, Ramsey theory, probabilistic methods, hypergraphs and computational geometry.
- [Sorting under partial information (without the ellipsoid algorithm)](https://doi.org/10.1007/s00493-013-2821-5) - Jean Cardinal, Samuel Fiorini and others, 2013, article (free), Combinatorica. Gives a polynomial algorithm that sorts a set with a known partial order with a count of comparisons within a constant factor of the information bound, the logarithm of the number of linear extensions.
- [The extremals of the Alexandrov-Fenchel inequality for convex polytopes](https://doi.org/10.4310/ACTA.2023.v231.n1.a3) - Yair Shenfeld and Ramon van Handel, 2023, article (free), Acta Mathematica. Finds the equality cases of the Alexandrov-Fenchel inequality for polytopes and, as an application, the equality cases of Stanley's inequality for linear extensions.
- [Equality cases of the Alexandrov-Fenchel inequality are not in the polynomial hierarchy](https://doi.org/10.1017/fmp.2024.20) - Swee Hong Chan and Igor Pak, 2024, article (free), Forum of Mathematics, Pi. Shows that the equality cases of some Stanley-type inequalities for linear extensions have no description in the polynomial hierarchy unless the hierarchy collapses.
- [Two combinatorial applications of the Aleksandrov-Fenchel inequalities](https://doi.org/10.1016/0097-3165(81)90053-4) - Richard P. Stanley, 1981, article, Journal of Combinatorial Theory, Series A. Derives from the Alexandrov-Fenchel inequality that the number of linear extensions with a fixed element in position k is log-concave in k, the inequality of the milestone.
- [Dimension and height for posets with planar cover graphs](https://doi.org/10.1016/j.ejc.2013.06.017) - Noah Streib and William T. Trotter, 2014, article, European Journal of Combinatorics. Proves that posets of bounded height whose cover graphs are planar have bounded dimension.

## Sources in the plan

Trotter, Combinatorics and Partially Ordered Sets: Dimension Theory (1992); Stanley, Two combinatorial applications of the Aleksandrov-Fenchel inequalities (J. Combin. Theory Ser. A, 1981); Shenfeld and van Handel, The extremals of the Alexandrov-Fenchel inequality for convex polytopes (Acta Math., 2023).

## People

The people whose works this volume cites most, and the people chosen for it.

- [Richard P. Stanley](https://math.mit.edu/~rstan/) - Born 1944, Enumerative and algebraic combinatorics. Wrote Enumerative Combinatorics and Catalan Numbers, the main sources of D2, and proved that the chromatic polynomial at -1 counts the acyclic orientations of a graph, a theorem of D3. Volumes: [A2](../volumes/A2-advanced-linear-algebra.md), [A9](../volumes/A9-lie-algebras.md), [D1](../volumes/D1-discrete-mathematics.md), [D2](../volumes/D2-combinatorics.md), [D3](../volumes/D3-graph-theory.md), [D11](../volumes/D11-olympiad-combinatorics.md), [D13](../volumes/D13-posets-lattices-matroids.md), [D20](../volumes/D20-linear-extensions-and-dimension.md). Cited works: 8.
- **William T. Trotter** - Volumes: [D4](../volumes/D4-probabilistic-method.md), [D7](../volumes/D7-extremal-combinatorics.md), [D13](../volumes/D13-posets-lattices-matroids.md), [D14](../volumes/D14-computational-complexity.md), [D20](../volumes/D20-linear-extensions-and-dimension.md). Cited works: 6.

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [Equality cases of the Alexandrov-Fenchel inequality are not in the polynomial hierarchy](https://doi.org/10.1017/fmp.2024.20) - Swee Hong Chan and Igor Pak, 2024, article (free), Forum of Mathematics, Pi. Shows that the equality cases of some Stanley-type inequalities for linear extensions have no description in the polynomial hierarchy unless the hierarchy collapses.
- [The extremals of the Alexandrov-Fenchel inequality for convex polytopes](https://doi.org/10.4310/ACTA.2023.v231.n1.a3) - Yair Shenfeld and Ramon van Handel, 2023, article (free), Acta Mathematica. Finds the equality cases of the Alexandrov-Fenchel inequality for polytopes and, as an application, the equality cases of Stanley's inequality for linear extensions.

### Recent research in the plan

Cardinal, Fiorini, Joret, Jungers and Munro (2013) gave a polynomial algorithm for sorting under partial information with a number of comparisons within a constant factor of the information bound. Streib and Trotter (2014) proved that posets of bounded height with planar cover graphs have bounded dimension, and Joret, Micek, Milans, Trotter, Walczak and Wang (2016) extended this to cover graphs of bounded treewidth. Shenfeld and van Handel (2023) found the extremals of the Alexandrov-Fenchel inequality for polytopes and with them the equality cases of Stanley's inequality, and Chan and Pak (2023) showed that the equality cases of some Stanley-type inequalities cannot be described in the polynomial hierarchy unless it collapses. The ninth Dedekind number, the number of antichains in the Boolean lattice on nine elements, was computed in 2023 by two independent groups. The 1/3-2/3 conjecture is open.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Order/Extension/Linear.lean`, `Mathlib/Order/Antichain.lean`; linear extension counts and dimension have little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
