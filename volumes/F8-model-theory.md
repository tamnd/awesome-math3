# F8 Model Theory

This page in Vietnamese: [Tiếng Việt](../vi/volumes/F8-model-theory.md).

[Awesome Math 3.0](../README.md) / [Foundations](../shelves/F-foundations.md) / F8

Graduate. Status: being written. Size: 450 pages. 0 of 13 chapters written.

## Read it

- [Read online](https://math3.tamnd.com/read/f8/) - The handbook volume on the website, chapter by chapter.

## Before and after

Read first: [F2 Logic](../volumes/F2-logic.md), [F3 Set Theory](../volumes/F3-set-theory.md), [A5 Galois Theory](../volumes/A5-galois-theory.md).

Read next: [F18 O-Minimality and Diophantine Geometry](../volumes/F18-o-minimality.md), [F19 Stability and Neostability](../volumes/F19-neostability.md).

## Why read it

Model theory studies the sets that a first-order formula can define, and from that it proves theorems in algebra and geometry: an injective polynomial map from $\mathbb{C}^n$ to itself is onto, and every first-order fact about $\mathbb{C}$ is true in algebraically closed fields of large characteristic. It opens the research fields F18 and F19.

**Milestone.** Morley's categoricity theorem: a countable theory that has exactly one model of some uncountable size has exactly one model of every uncountable size.

## Start here

The books that most chapters of this volume cite.

- [A Course in Model Theory](https://doi.org/10.1017/CBO9781139015417) - Katrin Tent and Martin Ziegler, 2012, book, Cambridge University Press. A short graduate course that covers the basics of model theory and then goes on to stability, forking and Morley rank, for both F8 and F19.
- [Model Theory: An Introduction](https://doi.org/10.1007/b98860) - David Marker, 2002, book, Springer. A first graduate text that goes from compactness and quantifier elimination for algebraically closed and real closed fields to types, countable models and Morley's categoricity theorem.
- [Model Theory](https://doi.org/10.1017/CBO9780511551574) - Wilfrid Hodges, 1993, book, Cambridge University Press. A large reference book on model theory, with full proofs of the constructions of models such as ultraproducts, back and forth, and saturated models.

## Chapters in the plan

1 Structures, theories and elementary maps; 2 Compactness and its first uses; 3 Ultraproducts and Łoś's theorem; 4 Quantifier elimination; 5 Algebraically closed fields, the Lefschetz principle and the Ax-Grothendieck theorem; 6 Real closed fields and Tarski's theorem; 7 Types, saturation and homogeneous models; 8 Omitting types and countable models; 9 Fraïssé limits and the random graph; 10 Morley rank and totally transcendental theories; 11 Morley's categoricity theorem; 12 Stability and forking; 13 O-minimal structures and cell decomposition.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Model Theory](https://doi.org/10.1017/CBO9780511551574) - Wilfrid Hodges, 1993, book, Cambridge University Press. A large reference book on model theory, with full proofs of the constructions of models such as ultraproducts, back and forth, and saturated models.
- [Model Theory: An Introduction](https://doi.org/10.1007/b98860) - David Marker, 2002, book, Springer. A first graduate text that goes from compactness and quantifier elimination for algebraically closed and real closed fields to types, countable models and Morley's categoricity theorem.
- [A Course in Model Theory](https://doi.org/10.1017/CBO9781139015417) - Katrin Tent and Martin Ziegler, 2012, book, Cambridge University Press. A short graduate course that covers the basics of model theory and then goes on to stability, forking and Morley rank, for both F8 and F19.

## Sources in the plan

Marker, Model Theory: An Introduction (2002); Tent and Ziegler, A Course in Model Theory (2012); Hodges, Model Theory (1993).

## Courses

- [C1.1 Model Theory](https://courses.maths.ox.ac.uk/course/view.php?id=6128) - University of Oxford, Jamshid Derakhshan, Michaelmas 2025, notes, problems (free). Lecture notes and four problem sheets on compactness, ultraproducts, types and saturation, omitting types, the Ryll-Nardzewski theorem, model completeness and quantifier elimination, with algebraically and real closed fields as the main examples.

## Recent research in the plan

Hrushovski's model-theoretic study of approximate subgroups (2012), which led to the structure theorem for approximate groups of Breuillard, Green and Tao (2012); Pila's proof of the André-Oort conjecture for products of modular curves through o-minimality (2011); the Ax-Schanuel theorem for Shimura varieties of Mok, Pila and Tsimerman (2019); the stable regularity lemma of Malliaris and Shelah (2014) and the distal regularity lemma of Chernikov and Starchenko; the non-archimedean tame topology of Hrushovski and Loeser (2016); the library of first-order logic in Mathlib, with compactness, ultraproducts, Fraïssé limits and the Lefschetz principle. F18 and F19 take these further.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/ModelTheory` (`Ultraproducts.lean`, `Satisfiability.lean`, `ElementaryMaps.lean`, `ElementarySubstructures.lean`, `Types.lean`, `Fraisse.lean`, `Algebra/Field/IsAlgClosed.lean` with the Lefschetz principle), `Mathlib/FieldTheory/AxGrothendieck.lean`. Morley rank and stability are not in Mathlib; they are stated with proofs where the library allows.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
