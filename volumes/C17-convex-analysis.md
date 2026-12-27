# C17 Convex Analysis

This page in Vietnamese: [Tiếng Việt](../vi/volumes/C17-convex-analysis.md).

[Awesome Math 3.0](../README.md) / [Computation and applications](../shelves/C-computation-and-applications.md) / C17

Graduate. Status: planned. Size: 450 pages.

## Before and after

Read first: [C4 Optimization](../volumes/C4-optimization.md), [N7 Functional Analysis](../volumes/N7-functional-analysis.md).

Read next: [C31 First-Order Methods](../volumes/C31-first-order-methods.md), [C32 Semidefinite Programming and Sums of Squares](../volumes/C32-semidefinite-programming-and-sums-of-squares.md).

## Why read it

Convex analysis is the theory behind duality, nonsmooth optimization and interior point methods. This volume develops conjugate functions, subdifferentials and monotone operators, then conic programming and the theory of self-concordant barriers that gives polynomial-time algorithms.

**Milestone.** Path-following interior point methods with a ν-self-concordant barrier reach accuracy ε in O(√ν log(ν/ε)) Newton steps (Nesterov and Nemirovski).

## Start here

The books that most chapters of this volume cite.

- [Convex Analysis and Monotone Operator Theory in Hilbert Spaces](https://doi.org/10.1007/978-3-319-48311-5) - Heinz H. Bauschke and Patrick L. Combettes, 2017, book, Springer. A graduate text on convex analysis in Hilbert space, with conjugates, subdifferentials, Fenchel-Rockafellar duality, monotone operators, proximal maps and splitting algorithms.
- [Lectures on Modern Convex Optimization: Analysis, Algorithms, and Engineering Applications](https://doi.org/10.1137/1.9780898718829) - Aharon Ben-Tal and Arkadi Nemirovski, 2001, book, Society for Industrial and Applied Mathematics. Lectures on conic programming, with conic duality, second-order cone and semidefinite programs, their applications and the complexity of interior point methods.

## Chapters in the plan

1 Convex sets and separation in infinite dimension; 2 Convex functions and conjugates; 3 Subdifferentials; 4 Fenchel-Rockafellar duality; 5 Monotone operators and proximal maps; 6 Nonsmooth and variational analysis; 7 Polyhedra and the complexity of linear programming; 8 Conic programs; 9 Conic duality and facial reduction; 10 Hyperbolic polynomials and hyperbolic programming; 11 Self-concordant barriers; 12 Path-following interior point methods.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Lectures on Modern Convex Optimization: Analysis, Algorithms, and Engineering Applications](https://doi.org/10.1137/1.9780898718829) - Aharon Ben-Tal and Arkadi Nemirovski, 2001, book, Society for Industrial and Applied Mathematics. Lectures on conic programming, with conic duality, second-order cone and semidefinite programs, their applications and the complexity of interior point methods.
- [Convex Analysis and Monotone Operator Theory in Hilbert Spaces](https://doi.org/10.1007/978-3-319-48311-5) - Heinz H. Bauschke and Patrick L. Combettes, 2017, book, Springer. A graduate text on convex analysis in Hilbert space, with conjugates, subdifferentials, Fenchel-Rockafellar duality, monotone operators, proximal maps and splitting algorithms.
- [A counterexample to the Hirsch Conjecture](https://doi.org/10.4007/annals.2012.176.1.7) - Francisco Santos, 2012, article (free), Annals of Mathematics. The paper that builds a 43-dimensional polytope with 86 facets whose diameter is larger than 43, and so disproves the Hirsch conjecture on the diameter of polytopes.
- [Log-Barrier Interior Point Methods Are Not Strongly Polynomial](https://doi.org/10.1137/17M1142132) - Xavier Allamigeon, Pascal Benchimol and others, 2018, article (free), SIAM Journal on Applied Algebra and Geometry. The paper that uses tropical geometry to build linear programs on which every log-barrier path-following method needs exponentially many iterations in the dimension.
- [Solving linear programs in the current matrix multiplication time](https://doi.org/10.1145/3313276.3316303) - Michael B. Cohen, Yin Tat Lee and others, 2019, paper (free), Proceedings of the 51st Annual ACM SIGACT Symposium on Theory of Computing. The paper that solves linear programs in the time of matrix multiplication with a stochastic central path method and fast updates of the inverse of the system matrix.

## Sources in the plan

Rockafellar, *Convex Analysis* (1970); Bauschke and Combettes, *Convex Analysis and Monotone Operator Theory in Hilbert Spaces* (2nd edition, 2017); Nesterov and Nemirovski, *Interior-Point Polynomial Algorithms in Convex Programming* (1994); Ben-Tal and Nemirovski, *Lectures on Modern Convex Optimization* (2001).

### Recent research in the plan

Santos (2012) disproved the Hirsch conjecture. Cohen, Lee and Song (2019) solved linear programs in the time of matrix multiplication. Scheiderer (2018) proved that not every convex semialgebraic set is a spectrahedral shadow. Bubeck and Eldan (2019) proved that the entropic barrier is self-concordant with near-optimal parameter. Allamigeon, Benchimol, Gaubert and Joswig (2018) proved that log-barrier interior point methods are not strongly polynomial. As of December 2026 no refereed proof settles Smale's ninth problem, a strongly polynomial algorithm for linear programming, or the generalized Lax conjecture. Preprints of OpenAI claim such an algorithm (November 2026) and a counterexample to the Lax conjecture (September 2026).

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/Convex` (cones and dual cones, strong convexity, extreme points, Krein-Milman), `Mathlib/Analysis/LocallyConvex`, `Mathlib/Topology/Sion.lean`, `Mathlib/Order/SaddlePoint.lean`; no subdifferentials or barriers.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
