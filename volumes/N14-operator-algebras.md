# N14 Operator Algebras

[Awesome Math 3.0](../README.md) / [Analysis](../shelves/N-analysis.md) / N14

Graduate. Status: planned. Size: 450 pages.

## Before and after

Read first: [N12 Spectral Theory](../volumes/N12-spectral-theory.md).

Read next: [N26 Abstract Harmonic Analysis](../volumes/N26-abstract-harmonic-analysis.md), [N44 Classification of C*-Algebras](../volumes/N44-classification-c-star-algebras.md), [N45 Von Neumann Algebras and Rigidity](../volumes/N45-von-neumann-algebras-rigidity.md), [N49 Noncommutative Geometry](../volumes/N49-noncommutative-geometry.md), [C39 Quantum Many-Body Systems](../volumes/C39-quantum-many-body-systems.md).

## Why read it

Algebras of operators on Hilbert space are the noncommutative form of spaces of functions: a commutative C*-algebra is the algebra of continuous functions on a space, and a commutative von Neumann algebra is an L^∞ space. This volume builds both theories, which serve quantum physics, group theory and noncommutative geometry.

**Milestone.** The Tomita-Takesaki theorem: for a von Neumann algebra M with a cyclic and separating vector, the modular operator Δ and the conjugation J satisfy Δ^{it} M Δ^{-it} = M and J M J = M′.

## Chapters in the plan

1 C*-algebras and the commutative Gelfand-Naimark theorem; 2 Positivity, states and the GNS construction; 3 The continuous functional calculus; 4 Von Neumann algebras and the bicommutant theorem; 5 The Kaplansky density theorem and normal states; 6 Projections and the type classification; 7 Traces, factors and the hyperfinite II_1 factor; 8 Group algebras and crossed products; 9 Tensor products and nuclearity; 10 Completely positive maps and the Stinespring theorem; 11 K-theory of C*-algebras; 12 Tomita-Takesaki theory; 13 Injectivity and Connes' classification of injective factors.

## Sources in the plan

Murphy, *C*-Algebras and Operator Theory* (1990); Takesaki, *Theory of Operator Algebras I* (1979); Kadison and Ringrose, *Fundamentals of the Theory of Operator Algebras* (1983, 1986); Brown and Ozawa, *C*-Algebras and Finite-Dimensional Approximations* (2008).

### Recent research in the plan

Ji, Natarajan, Vidick, Wright and Yuen (2020) proved MIP* = RE, which gives a negative answer to the Connes embedding problem. Tikuisis, White and Winter (Annals of Mathematics, 2017) proved that faithful traces on separable nuclear C*-algebras in the UCT class are quasidiagonal. Elliott, Gong, Lin and Niu (2015) completed a large part of the classification of simple nuclear C*-algebras. Ioana, Popa and Vaes (Annals of Mathematics, 2013) found groups that their group von Neumann algebras remember.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/CStarAlgebra` (`GelfandDuality.lean`, `GelfandNaimarkSegal.lean`, `ContinuousFunctionalCalculus`, `CompletelyPositiveMap.lean`), `Mathlib/Analysis/VonNeumannAlgebra/Basic.lean` (definitions only); little support for von Neumann algebra theory.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
