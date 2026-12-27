# A15 Finite Group Theory

This page in Vietnamese: [Tiếng Việt](../vi/volumes/A15-finite-group-theory.md).

[Awesome Math 3.0](../README.md) / [Algebra](../shelves/A-algebra.md) / A15

Graduate. Status: planned. Size: 400 pages.

## Before and after

Read first: [A8 Representations of Finite Groups](../volumes/A8-representations-of-finite-groups.md).

Read next: [A24 Asymptotic Group Theory](../volumes/A24-asymptotic-group-theory.md), [A26 Representations of Finite Groups of Lie Type](../volumes/A26-finite-groups-of-lie-type.md).

## Why read it

A3 classifies the groups of order at most 15. This volume gives you the tools with which group theorists took apart all finite groups: transfer, fusion, Frobenius groups, the generalized Fitting subgroup and the structure of primitive permutation groups. It ends with the classification of the finite simple groups and how it is used.

**Milestone.** The O'Nan-Scott theorem: a finite primitive permutation group is of affine, almost simple, diagonal, product or twisted wreath type.

## Start here

The books that most chapters of this volume cite.

- [Finite Group Theory](https://doi.org/10.1090/gsm/092) - I. Martin Isaacs, 2008, book, American Mathematical Society. A graduate course on Sylow theory, transfer, Frobenius groups and the subgroup structure of solvable groups, with proofs written for a first reading.
- [The Theory of Finite Groups: An Introduction](https://doi.org/10.1007/b97433) - Hans Kurzweil and Bernd Stellmacher, 2004, book, Springer. Goes from the basic theorems to the local methods of the classification, with p-groups, transfer and the theorems of Thompson and Glauberman.
- [Permutation Groups](https://doi.org/10.1007/978-1-4612-0731-3) - John D. Dixon and Brian Mortimer, 1996, book, Springer. Treats primitive permutation groups, the O'Nan-Scott theorem and the consequences of the classification for permutation groups.

## Chapters in the plan

1 Permutation groups, primitivity and multiple transitivity; 2 p-groups; 3 The Schur-Zassenhaus theorem and Hall subgroups of solvable groups; 4 Transfer and Burnside's normal p-complement theorem; 5 Fusion and Alperin's fusion theorem; 6 Frobenius groups and Frobenius's theorem by characters; 7 The Fitting subgroup and the generalized Fitting subgroup; 8 The linear groups $\mathrm{PSL}_n(q)$ and their simplicity; 9 The classical groups as groups of Lie type; 10 The O'Nan-Scott theorem; 11 The classification of the finite simple groups: statement, sporadic groups and uses.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Permutation Groups](https://doi.org/10.1007/978-1-4612-0731-3) - John D. Dixon and Brian Mortimer, 1996, book, Springer. Treats primitive permutation groups, the O'Nan-Scott theorem and the consequences of the classification for permutation groups.
- [The Theory of Finite Groups: An Introduction](https://doi.org/10.1007/b97433) - Hans Kurzweil and Bernd Stellmacher, 2004, book, Springer. Goes from the basic theorems to the local methods of the classification, with p-groups, transfer and the theorems of Thompson and Glauberman.
- [Finite Group Theory](https://doi.org/10.1090/gsm/092) - I. Martin Isaacs, 2008, book, American Mathematical Society. A graduate course on Sylow theory, transfer, Frobenius groups and the subgroup structure of solvable groups, with proofs written for a first reading.
- [The Ore conjecture](https://doi.org/10.4171/JEMS/220) - Martin W. Liebeck, E. A. O'Brien and others, 2010, article, Journal of the European Mathematical Society. Proves that every element of a finite nonabelian simple group is a commutator, with character methods and computer work for the groups of Lie type.

## Sources in the plan

Isaacs, Finite Group Theory (2008); Kurzweil and Stellmacher, The Theory of Finite Groups (2004); Dixon and Mortimer, Permutation Groups (1996); Wilson, The Finite Simple Groups (2009).

### Recent research in the plan

The Ore conjecture, that every element of a finite non-abelian simple group is a commutator (Liebeck, O'Brien, Shalev and Tiep, 2010); the proof of the McKay conjecture (Cabanes and Späth, 2024) and of Brauer's height zero conjecture (Malle, Navarro, Schaeffer Fry and Tiep, 2024), both by reduction to simple groups (A26); Babai's quasipolynomial algorithm for graph isomorphism (announced 2015), built on permutation group theory; the second-generation proof of the classification by Gorenstein, Lyons and Solomon, still being published.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/GroupTheory` (`Sylow.lean`, `PGroup.lean`, `Transfer.lean`, `SchurZassenhaus.lean`, `Nilpotent`, `Solvable.lean`, `Perm`, `GroupAction/Primitive.lean`, `SpecificGroups`).

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
