# A16 Cohen-Macaulay Rings

This page in Vietnamese: [Tiếng Việt](../vi/volumes/A16-cohen-macaulay-rings.md).

[Awesome Math 3.0](../README.md) / [Algebra](../shelves/A-algebra.md) / A16

Graduate. Status: planned. Size: 400 pages.

## Before and after

Read first: [A7 Commutative Algebra](../volumes/A7-commutative-algebra.md), [A10 Homological Algebra](../volumes/A10-homological-algebra.md).

Read next: [A27 The Homological Conjectures](../volumes/A27-homological-conjectures.md).

## Why read it

Regular rings are the rings of smooth points. Cohen-Macaulay and Gorenstein rings are the next best: their singularities still obey duality. This volume gives the homological tools that tell these classes apart, and uses them on rings of invariants, determinantal rings and the face rings of simplicial complexes.

**Milestone.** The theorem of Auslander, Buchsbaum and Serre: a Noetherian local ring is regular if and only if it has finite global dimension; hence every localization of a regular local ring is regular.

## Start here

The books that most chapters of this volume cite.

- [Twenty-Four Hours of Local Cohomology](https://doi.org/10.1090/gsm/087) - Srikanth B. Iyengar, Graham J. Leuschke and others, 2007, book, American Mathematical Society. Lectures that introduce local cohomology from many sides, with sheaves, D-modules, computation and applications to combinatorics.
- [Cohen-Macaulay Rings](https://doi.org/10.1017/CBO9780511608681) - Winfried Bruns and H. Jürgen Herzog, 1998, book, Cambridge University Press. A book on depth, Cohen-Macaulay and Gorenstein rings, canonical modules, Stanley-Reisner rings and Hilbert functions.

## Chapters in the plan

1 Regular sequences and depth; 2 Koszul complexes; 3 Projective dimension and the Auslander-Buchsbaum formula; 4 Regular local rings: Serre's theorem, and the Auslander-Buchsbaum theorem that they are unique factorization domains; 5 Cohen-Macaulay rings and modules; 6 Gorenstein rings and injective resolutions; 7 Canonical modules; 8 Local cohomology; 9 Local duality; 10 Hilbert functions and multiplicity; 11 Stanley-Reisner rings and the upper bound theorem; 12 Rings of invariants and the Hochster-Roberts theorem.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Cohen-Macaulay Rings](https://doi.org/10.1017/CBO9780511608681) - Winfried Bruns and H. Jürgen Herzog, 1998, book, Cambridge University Press. A book on depth, Cohen-Macaulay and Gorenstein rings, canonical modules, Stanley-Reisner rings and Hilbert functions.
- [Twenty-Four Hours of Local Cohomology](https://doi.org/10.1090/gsm/087) - Srikanth B. Iyengar, Graham J. Leuschke and others, 2007, book, American Mathematical Society. Lectures that introduce local cohomology from many sides, with sheaves, D-modules, computation and applications to combinatorics.
- [Betti numbers of graded modules and cohomology of vector bundles](https://doi.org/10.1090/S0894-0347-08-00620-6) - David Eisenbud and Frank-Olaf Schreyer, 2008, article (free), Journal of the American Mathematical Society. Proves the Boij-Söderberg conjectures on the cone of Betti tables of Cohen-Macaulay modules, and finds a duality with the cohomology tables of vector bundles.
- [Small subalgebras of polynomial rings and Stillman's Conjecture](https://doi.org/10.1090/jams/932) - Tigran Ananyan and Melvin Hochster, 2019, article (free), Journal of the American Mathematical Society. Proves Stillman's conjecture, a bound on the projective dimension of an ideal that depends only on the number and degrees of its generators.

## Sources in the plan

Bruns and Herzog, Cohen-Macaulay Rings (1998); Matsumura, Commutative Ring Theory (1986); Iyengar and others, Twenty-Four Hours of Local Cohomology (2007).

## Recent research in the plan

The direct summand theorem (André, 2018) and the Cohen-Macaulay property of the absolute integral closure in mixed characteristic (Bhatt, 2020), both by perfectoid methods (A27); the total rank conjecture on Betti numbers, proved outside characteristic 2 by Walker (2017); Stillman's conjecture on the projective dimension of ideals with a given number and degree of generators (Ananyan and Hochster, 2020); the Boij-Söderberg theory of Betti tables (Eisenbud and Schreyer, 2009); the g-conjecture for simplicial spheres by Adiprasito, and by Papadakis and Petrotou, through Lefschetz properties of face rings.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/RingTheory/Regular` (`RegularSequence.lean`, `ProjectiveDimension.lean`), `Mathlib/RingTheory/Depth`, `Mathlib/Algebra/Homology/LocalCohomology.lean`. Cohen-Macaulay and Gorenstein rings are not in Mathlib.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `185b47e`, 27 December 2026, release v0.1.62. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
