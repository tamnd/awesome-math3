# C33 Integer Programming

This page in Vietnamese: [Tiếng Việt](../vi/volumes/C33-integer-programming.md).

[Awesome Math 3.0](../README.md) / [Computation and applications](../shelves/C-computation-and-applications.md) / C33

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [C7 Combinatorial Optimization](../volumes/C7-combinatorial-optimization.md).

## Why read it

Integer programs model scheduling, routing and design, and solvers handle instances with millions of variables. This volume gives the theory behind the solvers (polyhedra, cutting planes, branch and cut) and the geometry of numbers that gives the best algorithms in fixed dimension.

**Milestone.** Lenstra's theorem that integer programming in fixed dimension is solvable in polynomial time, and its improvement to (log n)^{O(n)} by Reis and Rothvoss (2023).

## Start here

The books that most chapters of this volume cite.

- [Integer Programming](https://doi.org/10.1007/978-3-319-11008-0) - Michele Conforti, Gérard Cornuéjols and others, 2014, book, Springer. A graduate text on integer programming, with polyhedral theory, cutting planes, perfect formulations, extended formulations, lattices and Lenstra's algorithm in fixed dimension.
- [50 Years of Integer Programming 1958-2008](https://doi.org/10.1007/978-3-540-68279-0) - Michael Jünger, Thomas M. Liebling and others, 2010, book, Springer. An edited collection that reprints early integer programming papers with comments by their authors and adds surveys on the state of the field in 2008.

## Chapters in the plan

1 Modelling with integer variables; 2 Integer hulls and Meyer's theorem; 3 Total unimodularity and total dual integrality; 4 Cutting planes and the Chvátal closure; 5 Branch and cut; 6 Lattices and the LLL algorithm; 7 Lenstra's algorithm and the flatness theorem; 8 Subspace flatness and the Reis-Rothvoss theorem; 9 Proximity and the Steinitz lemma; 10 N-fold and bimodular integer programs; 11 Extended formulations and their limits; 12 Δ-modular programs and open problems.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [50 Years of Integer Programming 1958-2008](https://doi.org/10.1007/978-3-540-68279-0) - Michael Jünger, Thomas M. Liebling and others, 2010, book, Springer. An edited collection that reprints early integer programming papers with comments by their authors and adds surveys on the state of the field in 2008.
- [Integer Programming](https://doi.org/10.1007/978-3-319-11008-0) - Michele Conforti, Gérard Cornuéjols and others, 2014, book, Springer. A graduate text on integer programming, with polyhedral theory, cutting planes, perfect formulations, extended formulations, lattices and Lenstra's algorithm in fixed dimension.
- [The Subspace Flatness Conjecture and Faster Integer Programming](https://doi.org/10.1109/focs57990.2023.00060) - Victor Reis and Thomas Rothvoss, 2023, paper (free), 2023 IEEE 64th Annual Symposium on Foundations of Computer Science (FOCS). Proves the subspace flatness conjecture up to a constant in the exponent, by the reverse Minkowski theorem, and gives the (log n)^{O(n)} algorithm for integer programming named in the milestone.
- [Integer Programming with a Fixed Number of Variables](https://doi.org/10.1287/moor.8.4.538) - Hendrik W. Lenstra Jr., 1983, article, Mathematics of Operations Research. The paper that proves the milestone of the volume, that integer programming in fixed dimension is solvable in polynomial time, by lattice basis reduction and a flatness argument.

## Sources in the plan

Conforti, Cornuéjols and Zambelli, *Integer Programming* (2014); Schrijver, *Theory of Linear and Integer Programming* (1986); Jünger et al. (editors), *50 Years of Integer Programming 1958 to 2008* (2010).

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [The Subspace Flatness Conjecture and Faster Integer Programming](https://doi.org/10.1109/focs57990.2023.00060) - Victor Reis and Thomas Rothvoss, 2023, paper (free), 2023 IEEE 64th Annual Symposium on Foundations of Computer Science (FOCS). Proves the subspace flatness conjecture up to a constant in the exponent, by the reverse Minkowski theorem, and gives the (log n)^{O(n)} algorithm for integer programming named in the milestone.

### Recent research in the plan

Reis and Rothvoss (2023) proved the subspace flatness conjecture and the (log n)^{O(n)} algorithm. Eisenbrand and Weismantel (2018) used the Steinitz lemma to give pseudo-polynomial algorithms and proximity bounds. Fiorini, Massar, Pokutta, Tiwary and de Wolf (2012) and Rothvoss (2014) proved lower bounds on extended formulations. Hemmecke, Onn and Romanchuk (2013) gave a cubic algorithm for n-fold programs, and later work made it near-linear. Artmann, Weismantel and Zenklusen (2017) solved bimodular integer programs in strongly polynomial time. Whether Δ-modular programs are polynomial for every fixed Δ is open.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/LinearAlgebra/Matrix/Determinant/TotallyUnimodular.lean`; little support (no LLL).

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
