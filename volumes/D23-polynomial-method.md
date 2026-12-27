# D23 Incidence Geometry and the Polynomial Method

This page in Vietnamese: [Tiếng Việt](../vi/volumes/D23-polynomial-method.md).

[Awesome Math 3.0](../README.md) / [Discrete mathematics](../shelves/D-discrete-mathematics.md) / D23

Research. Status: planned. Size: 350 pages.

## Before and after

Read first: [D7 Extremal Combinatorics](../volumes/D7-extremal-combinatorics.md), [G5 Algebraic Topology](../volumes/G5-algebraic-topology.md).

## Why read it

How many distinct distances must n points in the plane determine? How many incidences can n points and n lines have? Polynomials that vanish on the configuration answer such questions, and the method solved Erdős's distinct distances problem and the finite field Kakeya problem. This volume teaches the method from its simplest case to its main theorem.

**Milestone.** The distinct distances theorem (Guth and Katz, 2015): n points in the plane determine at least c n / log n distinct distances, by the Elekes-Sharir framework and polynomial partitioning in R^3.

## Start here

The books that most chapters of this volume cite.

- [Polynomial Methods in Combinatorics](https://doi.org/10.1090/ulect/064) - Larry Guth, 2016, book, American Mathematical Society. Teaches the polynomial method from the finite field Kakeya problem to polynomial partitioning and the distinct distances problem, with exercises.
- [Lectures on Discrete Geometry](https://doi.org/10.1007/978-1-4613-0039-7) - Jiří Matoušek, 2002, book, Springer. A graduate text on convexity, incidence bounds, crossing numbers, Erdős-Szekeres problems, epsilon-nets and embeddings of finite metric spaces.
- [Combinatorial Geometry](https://doi.org/10.1002/9781118033203) - János Pach and Pankaj K. Agarwal, 1995, book, Wiley. A text on packing and covering, incidences of points and curves, distinct and repeated distances and geometric graphs, with exercises.

## Chapters in the plan

1 The Szemerédi-Trotter theorem and the crossing lemma; 2 Unit distances and distinct distances: the problems of Erdős; 3 Dvir's proof of the finite field Kakeya conjecture; 4 Slice rank and the cap set problem revisited; 5 The joints problem; 6 Polynomial partitioning; 7 The real algebraic geometry that is needed: Bézout and Milnor-Thom; 8 Incidences in three dimensions; 9 The Elekes-Sharir framework; 10 Lines in R^3: the Guth-Katz incidence bound; 11 The distinct distances theorem.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Combinatorial Geometry](https://doi.org/10.1002/9781118033203) - János Pach and Pankaj K. Agarwal, 1995, book, Wiley. A text on packing and covering, incidences of points and curves, distinct and repeated distances and geometric graphs, with exercises.
- [Lectures on Discrete Geometry](https://doi.org/10.1007/978-1-4613-0039-7) - Jiří Matoušek, 2002, book, Springer. A graduate text on convexity, incidence bounds, crossing numbers, Erdős-Szekeres problems, epsilon-nets and embeddings of finite metric spaces.
- [Polynomial Methods in Combinatorics](https://doi.org/10.1090/ulect/064) - Larry Guth, 2016, book, American Mathematical Society. Teaches the polynomial method from the finite field Kakeya problem to polynomial partitioning and the distinct distances problem, with exercises.
- [Algebraic methods in discrete analogs of the Kakeya problem](https://doi.org/10.1016/j.aim.2010.05.015) - Larry Guth and Nets Hawk Katz, 2010, article (free), Advances in Mathematics. Solves the joints problem in three dimensions with a polynomial argument in the style of Dvir.
- [On the Erdős distinct distances problem in the plane](https://arxiv.org/abs/1011.4105) - Larry Guth and Nets Hawk Katz, 2015, article (free), Annals of Mathematics. [doi](https://doi.org/10.4007/annals.2015.181.1.2). Proves that N points in the plane give at least cN/log N distinct distances, with polynomial partitioning and a count of lines in three dimensions.
- [On the Erdős-Szekeres convex polygon problem](https://doi.org/10.1090/jams/869) - Andrew Suk, 2017, article (free), Journal of the American Mathematical Society. Proves that every set of 2^(n + o(n)) points in general position in the plane contains n points in convex position, which almost matches the conjecture of Erdős and Szekeres.

## Sources in the plan

Guth, Polynomial Methods in Combinatorics (2016); Matoušek, Lectures on Discrete Geometry (2002); Pach and Agarwal, Combinatorial Geometry (1995).

## People

The people whose works this volume cites most, and the people chosen for it.

- **Larry Guth** - Volumes: [N13](../volumes/N13-harmonic-analysis.md), [N20](../volumes/N20-geometric-measure-theory.md), [N36](../volumes/N36-restriction-kakeya-decoupling.md), [D23](../volumes/D23-polynomial-method.md). Cited works: 6.
- **Nets Hawk Katz** - Volumes: [N13](../volumes/N13-harmonic-analysis.md), [N36](../volumes/N36-restriction-kakeya-decoupling.md), [D7](../volumes/D7-extremal-combinatorics.md), [D23](../volumes/D23-polynomial-method.md). Cited works: 4.

### Recent research in the plan

Dvir (2009) proved the finite field Kakeya conjecture with a short polynomial argument. Guth and Katz solved the joints problem (2010) and the Erdős distinct distances problem (2015). Ellenberg and Gijswijt (2017) solved the cap set problem. Suk (2017) proved that the Erdős-Szekeres number for convex n-gons is 2^(n + o(n)). Cohen, Pohoata and Zakharov (2023) improved the upper bound in Heilbronn's triangle problem. Wang and Zahl (2025) proved the Kakeya conjecture in R^3. Tóth (2015) proved the Szemerédi-Trotter theorem over the complex numbers with the same exponents as over the real numbers. In May 2026 OpenAI announced a counterexample to the Erdős unit distance conjecture (`openai2026d`), and Alon and others explained the construction in a preprint (`alonbloom2026`). A preprint of OpenAI of September 2026 claims an upper bound with an exponent below 4/3 (`openai2026c`). As of December 2026 these three texts are not refereed.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Combinatorics/Nullstellensatz.lean` (Alon's combinatorial Nullstellensatz), `Mathlib/Combinatorics/SimpleGraph/UnitDistance`, `Mathlib/Analysis/Convex/Radon.lean`; polynomial partitioning has little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
