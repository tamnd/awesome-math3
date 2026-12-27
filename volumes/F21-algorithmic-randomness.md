# F21 Algorithmic Randomness

[Awesome Math 3.0](../README.md) / [Foundations](../shelves/F-foundations.md) / F21

Research. Status: planned. Size: 350 pages.

## Before and after

Read first: [F5 Computability](../volumes/F5-computability.md), [P3 Probability Theory](../volumes/P3-probability-theory.md).

## Why read it

A sequence of coin flips is random when no algorithm can compress it, predict it or win money betting on it, and these three ideas give the same notion. That notion now proves classical theorems: theorems of analysis hold exactly at random points, and the dimension of a set reduces to the complexity of its points.

**Milestone.** The point-to-set principle of J. Lutz and N. Lutz (2018): the Hausdorff dimension of a set in $\mathbb{R}^n$ is the least, over all oracles, of the supremum of the effective dimensions of its points; with its first use, a new proof that every Kakeya set in the plane has Hausdorff dimension 2.

## Chapters in the plan

1 Tests, compression and betting; 2 Prefix-free Kolmogorov complexity and the coding theorem; 3 Martin-Löf randomness and Schnorr's theorem; 4 Chaitin's Ω and left-c.e. reals; 5 Relative randomness and van Lambalgen's theorem; 6 Lowness and K-triviality; 7 Randomness and analysis: differentiability and density; 8 Randomness and ergodic theory: effective Birkhoff theorems; 9 Effective Hausdorff dimension and the point-to-set principle; 10 Kakeya and Furstenberg sets in the plane.

## Sources in the plan

Downey and Hirschfeldt, Algorithmic Randomness and Complexity (2010); Nies, Computability and Randomness (2009); Li and Vitányi, An Introduction to Kolmogorov Complexity and Its Applications (2019).

### Recent research in the plan

Randomness and differentiability (Brattka, Miller and Nies, 2016); the effective Birkhoff ergodic theorem for Martin-Löf random points (Bienvenu, Day, Hoyrup, Mezhirov and Shen, 2012); the solution of the covering problem for K-trivial sets through density randomness (Day and Miller, 2015); the point-to-set principle (J. Lutz and N. Lutz, 2018) and its uses for projection and Furstenberg-type theorems by N. Lutz, Stull and others; the books of Nies (2009) and Downey and Hirschfeldt (2010), which fixed the field.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Computability` (`Partrec.lean`, `RE.lean`, `TuringDegree.lean`), `Mathlib/MeasureTheory/Measure/Hausdorff.lean`, `Mathlib/Topology/MetricSpace/HausdorffDimension.lean`. Kolmogorov complexity and randomness are new work in math3-lean.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
