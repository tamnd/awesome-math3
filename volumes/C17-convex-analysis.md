# C17 Convex Analysis

[Awesome Math 3.0](../README.md) / [Computation and applications](../shelves/C-computation-and-applications.md) / C17

Graduate. Status: planned. Size: 450 pages.

## Before and after

Read first: [C4 Optimization](../volumes/C4-optimization.md), [N7 Functional Analysis](../volumes/N7-functional-analysis.md).

Read next: [C31 First-Order Methods](../volumes/C31-first-order-methods.md), [C32 Semidefinite Programming and Sums of Squares](../volumes/C32-semidefinite-programming-and-sums-of-squares.md).

## Why read it

Convex analysis is the theory behind duality, nonsmooth optimization and interior point methods. This volume develops conjugate functions, subdifferentials and monotone operators, then conic programming and the theory of self-concordant barriers that gives polynomial-time algorithms.

**Milestone.** Path-following interior point methods with a ν-self-concordant barrier reach accuracy ε in O(√ν log(ν/ε)) Newton steps (Nesterov and Nemirovski).

## Chapters in the plan

1 Convex sets and separation in infinite dimension; 2 Convex functions and conjugates; 3 Subdifferentials; 4 Fenchel-Rockafellar duality; 5 Monotone operators and proximal maps; 6 Nonsmooth and variational analysis; 7 Polyhedra and the complexity of linear programming; 8 Conic programs; 9 Conic duality and facial reduction; 10 Hyperbolic polynomials and hyperbolic programming; 11 Self-concordant barriers; 12 Path-following interior point methods.

## Sources in the plan

Rockafellar, *Convex Analysis* (1970); Bauschke and Combettes, *Convex Analysis and Monotone Operator Theory in Hilbert Spaces* (2nd edition, 2017); Nesterov and Nemirovski, *Interior-Point Polynomial Algorithms in Convex Programming* (1994); Ben-Tal and Nemirovski, *Lectures on Modern Convex Optimization* (2001).

### Recent research in the plan

Santos (2012) disproved the Hirsch conjecture. Cohen, Lee and Song (2019) solved linear programs in the time of matrix multiplication. Scheiderer (2018) proved that not every convex semialgebraic set is a spectrahedral shadow. Bubeck and Eldan (2019) proved that the entropic barrier is self-concordant with near-optimal parameter. Allamigeon, Benchimol, Gaubert and Joswig (2018) proved that log-barrier interior point methods are not strongly polynomial. As of December 2026 no refereed proof settles Smale's ninth problem, a strongly polynomial algorithm for linear programming, or the generalized Lax conjecture. Preprints of OpenAI claim such an algorithm (November 2026) and a counterexample to the Lax conjecture (September 2026).

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/Convex` (cones and dual cones, strong convexity, extreme points, Krein-Milman), `Mathlib/Analysis/LocallyConvex`, `Mathlib/Topology/Sion.lean`, `Mathlib/Order/SaddlePoint.lean`; no subdifferentials or barriers.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
