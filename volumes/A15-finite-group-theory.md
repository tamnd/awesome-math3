# A15 Finite Group Theory

[Awesome Math 3.0](../README.md) / [Algebra](../shelves/A-algebra.md) / A15

Graduate. Status: planned. Size: 400 pages.

## Before and after

Read first: [A8 Representations of Finite Groups](../volumes/A8-representations-of-finite-groups.md).

Read next: [A24 Asymptotic Group Theory](../volumes/A24-asymptotic-group-theory.md), [A26 Representations of Finite Groups of Lie Type](../volumes/A26-finite-groups-of-lie-type.md).

## Why read it

A3 classifies the groups of order at most 15. This volume gives you the tools with which group theorists took apart all finite groups: transfer, fusion, Frobenius groups, the generalized Fitting subgroup and the structure of primitive permutation groups. It ends with the classification of the finite simple groups and how it is used.

**Milestone.** The O'Nan-Scott theorem: a finite primitive permutation group is of affine, almost simple, diagonal, product or twisted wreath type.

## Chapters in the plan

1 Permutation groups, primitivity and multiple transitivity; 2 p-groups; 3 The Schur-Zassenhaus theorem and Hall subgroups of solvable groups; 4 Transfer and Burnside's normal p-complement theorem; 5 Fusion and Alperin's fusion theorem; 6 Frobenius groups and Frobenius's theorem by characters; 7 The Fitting subgroup and the generalized Fitting subgroup; 8 The linear groups $\mathrm{PSL}_n(q)$ and their simplicity; 9 The classical groups as groups of Lie type; 10 The O'Nan-Scott theorem; 11 The classification of the finite simple groups: statement, sporadic groups and uses.

## Sources in the plan

Isaacs, Finite Group Theory (2008); Kurzweil and Stellmacher, The Theory of Finite Groups (2004); Dixon and Mortimer, Permutation Groups (1996); Wilson, The Finite Simple Groups (2009).

### Recent research in the plan

The Ore conjecture, that every element of a finite non-abelian simple group is a commutator (Liebeck, O'Brien, Shalev and Tiep, 2010); the proof of the McKay conjecture (Cabanes and Späth, 2024) and of Brauer's height zero conjecture (Malle, Navarro, Schaeffer Fry and Tiep, 2024), both by reduction to simple groups (A26); Babai's quasipolynomial algorithm for graph isomorphism (announced 2015), built on permutation group theory; the second-generation proof of the classification by Gorenstein, Lyons and Solomon, still being published.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/GroupTheory` (`Sylow.lean`, `PGroup.lean`, `Transfer.lean`, `SchurZassenhaus.lean`, `Nilpotent`, `Solvable.lean`, `Perm`, `GroupAction/Primitive.lean`, `SpecificGroups`).

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
