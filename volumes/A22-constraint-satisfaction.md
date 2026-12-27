# A22 Constraint Satisfaction

[Awesome Math 3.0](../README.md) / [Algebra](../shelves/A-algebra.md) / A22

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [A14 Lattices and Universal Algebra](../volumes/A14-lattices-universal-algebra.md), [D14 Computational Complexity](../volumes/D14-computational-complexity.md).

## Why read it

Graph colouring, 2-SAT, linear equations mod 2 and Sudoku are all constraint satisfaction problems. Feder and Vardi conjectured in 1993 that each such problem over a finite template is either solvable in polynomial time or NP-complete. The proof came from universal algebra: the operations that preserve the constraints decide the answer. This volume tells that story and the open problems it left.

**Milestone.** The dichotomy theorem (Bulatov; Zhuk, 2017): for a finite relational structure, the constraint satisfaction problem is in P if the structure has a Taylor polymorphism, and NP-complete otherwise.

## Chapters in the plan

1 Constraint problems as homomorphisms of relational structures; 2 Schaefer's theorem for Boolean templates; 3 The Hell-Nešetřil theorem for graphs; 4 Polymorphisms and the Galois connection Pol-Inv; 5 Primitive positive interpretations and the algebraic reduction; 6 Taylor, Siggers and cyclic terms; 7 Local consistency and bounded width; 8 Few subpowers and the Mal'cev algorithm; 9 Absorption theory; 10 The proof of the dichotomy theorem; 11 Promise constraint satisfaction; 12 Valued and infinite-domain constraint problems.

## Sources in the plan

Krokhin and Živný (editors), The Constraint Satisfaction Problem: Complexity and Approximability (2017), with the survey by Barto, Krokhin and Willard; Bodirsky, Complexity of Infinite-Domain Constraint Satisfaction (2021); Bergman, Universal Algebra (2012).

### Recent research in the plan

The Siggers term (2010) and cyclic terms (Barto and Kozik, 2012); the characterization of bounded width (Barto and Kozik, 2014); the dichotomy theorem, proved on independent lines by Bulatov and by Zhuk (2017); the complexity classification of finite-valued constraint problems (Thapper and Živný, 2016) and of general-valued ones (Kolmogorov, Krokhin and Rolínek, 2017); the algebraic theory of promise problems (Barto, Bulín, Krokhin and Opršal, 2021) and its topological methods; Schaefer-type theorems for infinite templates (Bodirsky and Pinsker, 2015). As of December 2026 no refereed proof settles the complexity of approximate graph colouring. A preprint of OpenAI of September 2026 claims that it is NP-hard to colour a 3-colourable graph with any fixed number of colours.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support: `Mathlib/Order`, `Mathlib/Combinatorics/SimpleGraph` for graph homomorphisms. Clones and polymorphisms are not in Mathlib.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
