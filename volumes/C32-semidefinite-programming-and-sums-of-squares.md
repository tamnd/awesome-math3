# C32 Semidefinite Programming and Sums of Squares

This page in Vietnamese: [Tiếng Việt](../vi/volumes/C32-semidefinite-programming-and-sums-of-squares.md).

[Awesome Math 3.0](../README.md) / [Computation and applications](../shelves/C-computation-and-applications.md) / C32

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [C17 Convex Analysis](../volumes/C17-convex-analysis.md), [C7 Combinatorial Optimization](../volumes/C7-combinatorial-optimization.md), [G7 Algebraic Varieties](../volumes/G7-algebraic-varieties.md).

## Why read it

A polynomial that is a sum of squares is nonnegative, and this certificate can be found by semidefinite programming. This idea gives the strongest known relaxations for hard problems, links real algebraic geometry with optimization, and gives both algorithms and lower bounds in complexity theory.

**Milestone.** Putinar's Positivstellensatz and the convergence of the Lasserre hierarchy for polynomial optimization over compact sets.

## Start here

The books that most chapters of this volume cite.

- [Semidefinite Optimization and Convex Algebraic Geometry](https://doi.org/10.1137/1.9781611972290) - Grigoriy Blekherman, Pablo A. Parrilo and others, 2012, book, Society for Industrial and Applied Mathematics. An edited collection of chapters on semidefinite programming, sums of squares, moment relaxations, spectrahedra and their projections, written as a connected course.
- [Moments, Positive Polynomials and Their Applications](https://doi.org/10.1142/p665) - Jean Bernard Lasserre, 2009, book, Imperial College Press. The author of the Lasserre hierarchy sets out moment problems, Putinar's Positivstellensatz and the convergence of the semidefinite relaxations for polynomial optimization.
- [Positive Polynomials and Sums of Squares](https://doi.org/10.1090/surv/146) - Murray Marshall, 2008, book, American Mathematical Society. A monograph on the real algebra behind the volume, with preorderings, quadratic modules, the Positivstellensätze of Schmüdgen and Putinar, and the moment problem.

## Chapters in the plan

1 Hilbert's seventeenth problem; 2 Spectrahedra and semidefinite duality; 3 Sums of squares as semidefinite programs; 4 The Positivstellensätze of Schmüdgen and Putinar; 5 Moments and the Lasserre hierarchy; 6 Flat extensions and extraction of optima; 7 How many nonnegative polynomials are sums of squares; 8 Spectrahedral shadows; 9 The theta function, max-cut and the unique games conjecture; 10 Sum-of-squares lower bounds for planted clique; 11 Sums of squares for tensors and for statistics with corrupted data; 12 Linear and semidefinite bounds for codes and sphere packing.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Positive Polynomials and Sums of Squares](https://doi.org/10.1090/surv/146) - Murray Marshall, 2008, book, American Mathematical Society. A monograph on the real algebra behind the volume, with preorderings, quadratic modules, the Positivstellensätze of Schmüdgen and Putinar, and the moment problem.
- [Moments, Positive Polynomials and Their Applications](https://doi.org/10.1142/p665) - Jean Bernard Lasserre, 2009, book, Imperial College Press. The author of the Lasserre hierarchy sets out moment problems, Putinar's Positivstellensatz and the convergence of the semidefinite relaxations for polynomial optimization.
- [Semidefinite Optimization and Convex Algebraic Geometry](https://doi.org/10.1137/1.9781611972290) - Grigoriy Blekherman, Pablo A. Parrilo and others, 2012, book, Society for Industrial and Applied Mathematics. An edited collection of chapters on semidefinite programming, sums of squares, moment relaxations, spectrahedra and their projections, written as a connected course.
- [Proofs, Beliefs, and Algorithms through the Lens of Sum-of-Squares](https://www.sumofsquares.org/public/index.html) - Boaz Barak and David Steurer, 2016, lecture notes (free). Free lecture notes with videos on the sum-of-squares method in algorithms, with Max Cut, unique games, planted clique lower bounds, pseudo-distributions and tensor problems.

## Sources in the plan

Blekherman, Parrilo and Thomas (editors), *Semidefinite Optimization and Convex Algebraic Geometry* (2013); Lasserre, *Moments, Positive Polynomials and Their Applications* (2010); Marshall, *Positive Polynomials and Sums of Squares* (2008); Barak and Steurer, *Proofs, Beliefs, and Algorithms through the Lens of Sum-of-Squares* (lecture notes).

### Recent research in the plan

Blekherman (2006) proved that most nonnegative polynomials are not sums of squares. Barak, Hopkins, Kelner, Kothari, Moitra and Potechin (2016) proved sum-of-squares lower bounds for planted clique. Hopkins and Li (2018) and Kothari, Steinhardt and Steurer (2018) used sums of squares to learn mixtures of Gaussians. Raghavendra (2008) proved that, under the unique games conjecture, the basic semidefinite program is optimal for every constraint satisfaction problem. Scheiderer (2018) found convex semialgebraic sets that are not spectrahedral shadows. Nie (2014) proved finite convergence of the Lasserre hierarchy under generic conditions. O'Donnell (2017) showed that sum-of-squares proofs can need large bit complexity, and Raghavendra and Weitz (2017) gave conditions that bound it. Boumal, Voroninski and Bandeira (2016) proved that low-rank Burer-Monteiro methods find global optima, and Waldspurger and Waters (2020) proved that the rank bound is tight. Bachoc and Vallentin (2008) bounded kissing numbers by semidefinite programming. Viazovska (2016) solved sphere packing in dimension 8, and Cohn, Kumar, Miller, Radchenko and Viazovska (2017) in dimension 24, with linear programming bounds.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Algebra/Ring/SumsOfSquares.lean`, `Mathlib/Analysis/Matrix/PosDef.lean`, `Mathlib/LinearAlgebra/Matrix/PosDef.lean`; no Positivstellensatz.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
