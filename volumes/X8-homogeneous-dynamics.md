# X8 Homogeneous Dynamics

[Awesome Math 3.0](../README.md) / [Frontiers](../shelves/X-frontiers.md) / X8

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [N16 Ergodic Theory](../volumes/N16-ergodic-theory.md), [G12 Lie Groups](../volumes/G12-lie-groups.md), [T8 Diophantine Approximation](../volumes/T8-diophantine-approximation.md).

Read next: [G30 Lattices and Rigidity](../volumes/G30-lattices-and-rigidity.md), [X14 Arithmetic Quantum Chaos](../volumes/X14-arithmetic-quantum-chaos.md).

## Why read it

A question about the values of a quadratic form at integer points, or about how well a pair of reals can be approximated by rationals, becomes a question about orbits of a group on a space of lattices. The rigidity of those orbits then answers it. This volume joins ergodic theory, Lie groups and number theory.

**Milestone.** Ratner's measure classification theorem (1991): every ergodic invariant probability measure for a unipotent flow on $G/\Gamma$ is algebraic; with Margulis's proof of the Oppenheim conjecture as the first use.

## Chapters in the plan

1 Lattices and homogeneous spaces; 2 The Mautner phenomenon and the Howe-Moore theorem; 3 The horocycle flow; 4 Ratner's theorems; 5 Margulis's proof of the Oppenheim conjecture; 6 Equidistribution of unipotent orbits; 7 The Littlewood conjecture and the theorem of Einsiedler, Katok and Lindenstrauss; 8 Measure rigidity for diagonal actions; 9 Counting lattice points; 10 Stationary measures and the work of Benoist and Quint; 11 Teichmüller dynamics: the theorems of Eskin, Mirzakhani and Mohammadi; 12 Effective equidistribution.

## Sources in the plan

Einsiedler and Ward, Ergodic Theory with a View towards Number Theory (2011); Morris, Ratner's Theorems on Unipotent Flows (2005); Einsiedler, Lindenstrauss and Ward, Entropy in Ergodic Theory and Homogeneous Dynamics (online).

### Recent research in the plan

The classification of stationary measures for random walks on homogeneous spaces (Benoist and Quint, 2011); the classification of invariant measures and orbit closures for the $\mathrm{SL}_2(\mathbb{R})$ action on moduli spaces of translation surfaces (Eskin and Mirzakhani, 2018; Eskin, Mirzakhani and Mohammadi, 2015); Mirzakhani's Fields Medal (2014) and Lindenstrauss's (2010); effective equidistribution of unipotent orbits with polynomial rates, by Lindenstrauss, Mohammadi, Wang and coauthors; the Littlewood conjecture, still open, with the set of exceptions of Hausdorff dimension zero (Einsiedler, Katok and Lindenstrauss, 2006).

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Dynamics/Ergodic`, `Mathlib/MeasureTheory/Group/FundamentalDomain.lean`, `Mathlib/LinearAlgebra/Matrix/SpecialLinearGroup.lean`, `Mathlib/Analysis/Complex/UpperHalfPlane`. Ratner's theorems are not in Mathlib; they are stated where the library has the Haar measure on $G/\Gamma$.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
