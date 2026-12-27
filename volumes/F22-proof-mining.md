# F22 Proof Mining

This page in Vietnamese: [Tiếng Việt](../vi/volumes/F22-proof-mining.md).

[Awesome Math 3.0](../README.md) / [Foundations](../shelves/F-foundations.md) / F22

Research. Status: planned. Size: 350 pages.

## Before and after

Read first: [F13 Proof Theory](../volumes/F13-proof-theory.md), [N7 Functional Analysis](../volumes/N7-functional-analysis.md).

## Why read it

A proof that a sequence converges often hides an explicit rate, even when it uses compactness or the law of the excluded middle. Proof mining extracts such rates by logical transformations, and gives new quantitative theorems in fixed point theory, ergodic theory and convex optimization.

**Milestone.** The logical metatheorems of Kohlenbach and of Gerhardy and Kohlenbach (2005 to 2008) for abstract metric and normed spaces: from a proof of a $\forall\exists$ statement in these theories one extracts a bound that depends only on majorants of the parameters; with a rate of metastability for the mean ergodic theorem as the worked case.

## Start here

The books that most chapters of this volume cite.

- [Applied Proof Theory: Proof Interpretations and Their Use in Mathematics](https://doi.org/10.1007/978-3-540-77533-1) - Ulrich Kohlenbach, 2008, book, Springer. The textbook of proof mining, with modified realizability, functional interpretation and majorizability, and their use to extract bounds from proofs in approximation theory and fixed point theory.
- [Structure and Randomness: Pages from Year One of a Mathematical Blog](https://doi.org/10.1090/mbk/059) - Terence Tao, 2008, book, American Mathematical Society. Essays from the first year of a mathematical blog, with posts on soft and hard analysis that turn infinitary convergence statements into finitary metastable ones, as proof mining does.

## Chapters in the plan

1 Kreisel's unwinding and the program of proof mining; 2 Gödel's functional interpretation and its monotone form; 3 Majorizability and the bounded functional interpretation; 4 Logical metatheorems for metric, normed and Hilbert spaces; 5 Metastability: Tao's finitary view of convergence; 6 Rates of metastability for ergodic averages; 7 Fixed point theory: Krasnoselskii-Mann and Halpern iterations; 8 Monotone operators and the proximal point algorithm; 9 Fejér monotone sequences; 10 Open problems and formal proof mining.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Applied Proof Theory: Proof Interpretations and Their Use in Mathematics](https://doi.org/10.1007/978-3-540-77533-1) - Ulrich Kohlenbach, 2008, book, Springer. The textbook of proof mining, with modified realizability, functional interpretation and majorizability, and their use to extract bounds from proofs in approximation theory and fixed point theory.
- [Structure and Randomness: Pages from Year One of a Mathematical Blog](https://doi.org/10.1090/mbk/059) - Terence Tao, 2008, book, American Mathematical Society. Essays from the first year of a mathematical blog, with posts on soft and hard analysis that turn infinitary convergence statements into finitary metastable ones, as proof mining does.
- [Gödel's Functional ("Dialectica") Interpretation](https://doi.org/10.1016/S0049-237X(98)80020-7) - Jeremy Avigad and Solomon Feferman, 1998, chapter, Handbook of Proof Theory. A survey of the Dialectica interpretation, with its definition for Heyting arithmetic in all finite types, its extensions to classical and stronger theories, and the bounds it gives.

## Sources in the plan

Kohlenbach, Applied Proof Theory: Proof Interpretations and their Use in Mathematics (2008); Avigad and Feferman, Gödel's Functional ("Dialectica") Interpretation (Handbook of Proof Theory, 1998); Tao, Structure and Randomness (2008), for metastability.

### Recent research in the plan

The rates of metastability for ergodic averages of Avigad, Gerhardy and Towsner (2010); Kohlenbach's ICM address on proof-theoretic methods in nonlinear analysis (2018); quantitative results on Fejér monotone sequences (Kohlenbach, Leuştean and Nicolae, 2018); rates for Halpern-type iterations and for the proximal point algorithm in Hilbert and CAT(0) spaces; the use of proof mining in convex optimization and in the analysis of algorithms of machine learning; formalized functional interpretations, still small.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/Normed`, `Mathlib/Analysis/InnerProductSpace`, `Mathlib/Dynamics/Ergodic`, `Mathlib/Topology/MetricSpace`; `Mathlib/CategoryTheory/Dialectica` (the Dialectica category). The functional interpretation itself is new work in math3-lean.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
