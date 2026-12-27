# T20 Arithmetic Statistics

[Awesome Math 3.0](../README.md) / [Number theory](../shelves/T-number-theory.md) / T20

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [T16 Arithmetic of Elliptic Curves](../volumes/T16-arithmetic-of-elliptic-curves.md), [P1 Probability](../volumes/P1-probability.md).

## Why read it

What is the average rank of an elliptic curve? How often is the class group of a quadratic field divisible by 3? How many number fields have a given Galois group and bounded discriminant? Bhargava's geometry-of-numbers methods answered questions of this kind that had been open for decades. This volume teaches the methods, the heuristics, and the inverse Galois problem.

**Milestone.** The theorem of Bhargava and Shankar (2015): the average size of the 2-Selmer group of elliptic curves over $\mathbb{Q}$, ordered by height, is 3; hence their average rank is less than 1.5.

## Chapters in the plan

1 Counting cubic fields: the Davenport-Heilbronn theorem; 2 Prehomogeneous vector spaces and the geometry of numbers; 3 Bhargava's parametrizations of rings of rank 3, 4 and 5; 4 Counting quartic and quintic fields; 5 The Cohen-Lenstra heuristics; 6 Function field analogues and Hurwitz spaces; 7 The average size of Selmer groups; 8 The Birch and Swinnerton-Dyer conjecture for a positive proportion of curves; 9 The Poonen-Rains model; 10 Hilbert's irreducibility theorem and the inverse Galois problem; 11 Malle's conjecture and its counterexample; 12 Open problems: the average rank and the minimalist conjecture.

## Sources in the plan

Serre, Topics in Galois Theory (2008); Malle and Matzat, Inverse Galois Theory (2018); Bhargava, Higher composition laws I to IV (2004 to 2008).

### Recent research in the plan

The average size of 2-Selmer, 3-Selmer and 5-Selmer groups (Bhargava and Shankar); the rank part of the Birch and Swinnerton-Dyer conjecture for a positive proportion of curves (Bhargava, Skinner and Zhang, 2014); the second main term in the Davenport-Heilbronn theorem (Bhargava, Shankar and Tsimerman, 2013); the Poonen-Rains model (2012); the Cohen-Lenstra heuristics over function fields by homological stability of Hurwitz spaces (Ellenberg, Venkatesh and Westerland, 2016); Klüners's counterexample to Malle's conjecture (2005); the inverse Galois problem for every finite group, open.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support: `Mathlib/NumberTheory/NumberField/Discriminant`, `Mathlib/MeasureTheory/Group/GeometryOfNumbers.lean`, `Mathlib/FieldTheory/Galois`.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
