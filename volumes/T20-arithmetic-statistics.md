# T20 Arithmetic Statistics

This page in Vietnamese: [Tiếng Việt](../vi/volumes/T20-arithmetic-statistics.md).

[Awesome Math 3.0](../README.md) / [Number theory](../shelves/T-number-theory.md) / T20

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [T16 Arithmetic of Elliptic Curves](../volumes/T16-arithmetic-of-elliptic-curves.md), [P1 Probability](../volumes/P1-probability.md).

## Why read it

What is the average rank of an elliptic curve? How often is the class group of a quadratic field divisible by 3? How many number fields have a given Galois group and bounded discriminant? Bhargava's geometry-of-numbers methods answered questions of this kind that had been open for decades. This volume teaches the methods, the heuristics, and the inverse Galois problem.

**Milestone.** The theorem of Bhargava and Shankar (2015): the average size of the 2-Selmer group of elliptic curves over $\mathbb{Q}$, ordered by height, is 3; hence their average rank is less than 1.5.

## Chapters in the plan

1 Counting cubic fields: the Davenport-Heilbronn theorem; 2 Prehomogeneous vector spaces and the geometry of numbers; 3 Bhargava's parametrizations of rings of rank 3, 4 and 5; 4 Counting quartic and quintic fields; 5 The Cohen-Lenstra heuristics; 6 Function field analogues and Hurwitz spaces; 7 The average size of Selmer groups; 8 The Birch and Swinnerton-Dyer conjecture for a positive proportion of curves; 9 The Poonen-Rains model; 10 Hilbert's irreducibility theorem and the inverse Galois problem; 11 Malle's conjecture and its counterexample; 12 Open problems: the average rank and the minimalist conjecture.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Higher composition laws I: A new view on Gauss composition, and quadratic generalizations](https://doi.org/10.4007/annals.2004.159.217) - Manjul Bhargava, 2004, article, Annals of Mathematics. Recovers Gauss composition of binary quadratic forms from 2 x 2 x 2 cubes of integers and finds new composition laws of the same kind.
- [Higher composition laws II: On cubic analogues of Gauss composition](https://doi.org/10.4007/annals.2004.159.865) - Manjul Bhargava, 2004, article, Annals of Mathematics. Gives composition laws for binary cubic forms and pairs of forms, and links them to the class groups of cubic rings.
- [Higher composition laws III: The parametrization of quartic rings](https://doi.org/10.4007/annals.2004.159.1329) - Manjul Bhargava, 2004, article, Annals of Mathematics. Parametrizes quartic rings and their cubic resolvent rings by pairs of ternary quadratic forms, the input for counting quartic fields.
- [Higher composition laws IV: The parametrization of quintic rings](https://doi.org/10.4007/annals.2008.167.53) - Manjul Bhargava, 2008, article, Annals of Mathematics. Parametrizes quintic rings by quadruples of alternating forms, the input for counting quintic fields by discriminant.
- [Random maximal isotropic subspaces and Selmer groups](https://doi.org/10.1090/S0894-0347-2011-00710-8) - Bjorn Poonen and Eric Rains, 2012, article, Journal of the American Mathematical Society. Models the p-Selmer group of an elliptic curve as the intersection of two random maximal isotropic subspaces, and predicts its distribution.
- [Homological stability for Hurwitz spaces and the Cohen-Lenstra conjecture over function fields](https://doi.org/10.4007/annals.2016.183.3.1) - Jordan Ellenberg, Akshay Venkatesh and others, 2016, article, Annals of Mathematics. Proves a form of the Cohen-Lenstra heuristics over function fields from the homological stability of Hurwitz spaces.
- [A majority of elliptic curves over Q satisfy the Birch and Swinnerton-Dyer conjecture](https://arxiv.org/abs/1407.1826) - Manjul Bhargava, Christopher Skinner and others, 2014, preprint (free). Joins the average size of Selmer groups with Iwasawa main conjectures to prove the rank part of the Birch and Swinnerton-Dyer conjecture for most elliptic curves.

## Sources in the plan

Serre, Topics in Galois Theory (2008); Malle and Matzat, Inverse Galois Theory (2018); Bhargava, Higher composition laws I to IV (2004 to 2008).

## People

The people whose works this volume cites most, and the people chosen for it.

- **Manjul Bhargava** - Volumes: [T4](../volumes/T4-elliptic-curves.md), [T16](../volumes/T16-arithmetic-of-elliptic-curves.md), [T20](../volumes/T20-arithmetic-statistics.md). Cited works: 6.

### Recent research in the plan

The average size of 2-Selmer, 3-Selmer and 5-Selmer groups (Bhargava and Shankar); the rank part of the Birch and Swinnerton-Dyer conjecture for a positive proportion of curves (Bhargava, Skinner and Zhang, 2014); the second main term in the Davenport-Heilbronn theorem (Bhargava, Shankar and Tsimerman, 2013); the Poonen-Rains model (2012); the Cohen-Lenstra heuristics over function fields by homological stability of Hurwitz spaces (Ellenberg, Venkatesh and Westerland, 2016); Klüners's counterexample to Malle's conjecture (2005); the inverse Galois problem for every finite group, open.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support: `Mathlib/NumberTheory/NumberField/Discriminant`, `Mathlib/MeasureTheory/Group/GeometryOfNumbers.lean`, `Mathlib/FieldTheory/Galois`.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
