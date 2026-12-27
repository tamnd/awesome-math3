# D23 Incidence Geometry and the Polynomial Method

[Awesome Math 3.0](../README.md) / [Discrete mathematics](../shelves/D-discrete-mathematics.md) / D23

Research. Status: planned. Size: 350 pages.

## Before and after

Read first: [D7 Extremal Combinatorics](../volumes/D7-extremal-combinatorics.md), [G5 Algebraic Topology](../volumes/G5-algebraic-topology.md).

## Why read it

How many distinct distances must n points in the plane determine? How many incidences can n points and n lines have? Polynomials that vanish on the configuration answer such questions, and the method solved Erdős's distinct distances problem and the finite field Kakeya problem. This volume teaches the method from its simplest case to its main theorem.

**Milestone.** The distinct distances theorem (Guth and Katz, 2015): n points in the plane determine at least c n / log n distinct distances, by the Elekes-Sharir framework and polynomial partitioning in R^3.

## Chapters in the plan

1 The Szemerédi-Trotter theorem and the crossing lemma; 2 Unit distances and distinct distances: the problems of Erdős; 3 Dvir's proof of the finite field Kakeya conjecture; 4 Slice rank and the cap set problem revisited; 5 The joints problem; 6 Polynomial partitioning; 7 The real algebraic geometry that is needed: Bézout and Milnor-Thom; 8 Incidences in three dimensions; 9 The Elekes-Sharir framework; 10 Lines in R^3: the Guth-Katz incidence bound; 11 The distinct distances theorem.

## Sources in the plan

Guth, Polynomial Methods in Combinatorics (2016); Matoušek, Lectures on Discrete Geometry (2002); Pach and Agarwal, Combinatorial Geometry (1995).

### Recent research in the plan

Dvir (2009) proved the finite field Kakeya conjecture with a short polynomial argument. Guth and Katz solved the joints problem (2010) and the Erdős distinct distances problem (2015). Ellenberg and Gijswijt (2017) solved the cap set problem. Suk (2017) proved that the Erdős-Szekeres number for convex n-gons is 2^(n + o(n)). Cohen, Pohoata and Zakharov (2023) improved the upper bound in Heilbronn's triangle problem. Wang and Zahl (2025) proved the Kakeya conjecture in R^3. Tóth (2015) proved the Szemerédi-Trotter theorem over the complex numbers with the same exponents as over the real numbers. In May 2026 OpenAI announced a counterexample to the Erdős unit distance conjecture (`openai2026d`), and Alon and others explained the construction in a preprint (`alonbloom2026`). A preprint of OpenAI of September 2026 claims an upper bound with an exponent below 4/3 (`openai2026c`). As of December 2026 these three texts are not refereed.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Combinatorics/Nullstellensatz.lean` (Alon's combinatorial Nullstellensatz), `Mathlib/Combinatorics/SimpleGraph/UnitDistance`, `Mathlib/Analysis/Convex/Radon.lean`; polynomial partitioning has little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
