# F19 Stability and Neostability

This page in Vietnamese: [Tiếng Việt](../vi/volumes/F19-neostability.md).

[Awesome Math 3.0](../README.md) / [Foundations](../shelves/F-foundations.md) / F19

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [F8 Model Theory](../volumes/F8-model-theory.md), [D7 Extremal Combinatorics](../volumes/D7-extremal-combinatorics.md).

## Why read it

Shelah's dividing lines sort first-order theories by how wild their definable sets can be, and each tame class has a theory of independence. Since 2010 these classes have explained regularity lemmas in graph theory and the structure of approximate groups, so this volume is the meeting point of model theory and combinatorics.

**Milestone.** The stable regularity lemma of Malliaris and Shelah (2014): a finite graph with no induced half-graph of size $k$ has an $\varepsilon$-regular partition with no irregular pairs, into a number of parts polynomial in $1/\varepsilon$.

## Start here

The books that most chapters of this volume cite.

- [A Guide to NIP Theories](https://doi.org/10.1017/CBO9781107415133) - Pierre Simon, 2015, book (free), Cambridge University Press. An introduction to NIP (dependent) theories, with indiscernible sequences, honest definitions, invariant types, dp-rank and distal theories; the arXiv preprint is free.
- [A Course in Model Theory](https://doi.org/10.1017/CBO9781139015417) - Katrin Tent and Martin Ziegler, 2012, book, Cambridge University Press. A short graduate course that covers the basics of model theory and then goes on to stability, forking and Morley rank, for both F8 and F19.
- [Geometric Stability Theory](https://doi.org/10.1093/oso/9780198534372.001.0001) - Anand Pillay, 1996, book, Oxford University Press. A monograph on stable theories after Shelah, with forking, stable groups, regular types and the geometry of minimal types in the sense of Zilber and Hrushovski.

## Chapters in the plan

1 Shelah's dividing lines: stable, simple, NIP and NSOP1 theories; 2 Stable theories: forking, definability of types and stable groups; 3 Geometric stability: Zilber's trichotomy and Hrushovski's counterexamples; 4 Simple theories and the independence theorem; 5 NIP theories: VC dimension, honest definitions and Keisler measures; 6 Distal theories; 7 NSOP1 theories and Kim-independence; 8 Approximate subgroups through model theory; 9 Regularity lemmas for stable, NIP and distal graphs; 10 Valued fields and the tame topology of Hrushovski and Loeser; 11 Keisler's order; 12 Open problems.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [A Guide to NIP Theories](https://doi.org/10.1017/CBO9781107415133) - Pierre Simon, 2015, book (free), Cambridge University Press. An introduction to NIP (dependent) theories, with indiscernible sequences, honest definitions, invariant types, dp-rank and distal theories; the arXiv preprint is free.
- [Geometric Stability Theory](https://doi.org/10.1093/oso/9780198534372.001.0001) - Anand Pillay, 1996, book, Oxford University Press. A monograph on stable theories after Shelah, with forking, stable groups, regular types and the geometry of minimal types in the sense of Zilber and Hrushovski.
- [A Course in Model Theory](https://doi.org/10.1017/CBO9781139015417) - Katrin Tent and Martin Ziegler, 2012, book, Cambridge University Press. A short graduate course that covers the basics of model theory and then goes on to stability, forking and Morley rank, for both F8 and F19.
- [Stable group theory and approximate subgroups](https://doi.org/10.1090/S0894-0347-2011-00708-X) - Ehud Hrushovski, 2012, article (free), Journal of the American Mathematical Society. Proves the stabilizer theorem in a general first-order setting and uses it to show that approximate subgroups are close to finite subgroups or nilpotent-by-finite groups.

## Sources in the plan

Tent and Ziegler, A Course in Model Theory (2012); Simon, A Guide to NIP Theories (2015); Pillay, Geometric Stability Theory (1996).

### Recent research in the plan

Hrushovski's model theory of approximate subgroups (2012) and the structure theorem of Breuillard, Green and Tao (2012); the regularity lemma for stable graphs (Malliaris and Shelah, 2014) and for distal structures (Chernikov and Starchenko); Kim-independence in NSOP1 theories (Kaplan and Ramsey, 2020); the theorems of Malliaris and Shelah on Keisler's order, including that SOP2 theories are maximal (2016); the non-archimedean tame topology of Hrushovski and Loeser (2016); the question whether every NIP group has a good theory of generic types, open in general.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/ModelTheory`, `Mathlib/Combinatorics/SimpleGraph/Regularity` (Szemerédi's regularity lemma), `Mathlib/Combinatorics/Additive/ApproximateSubgroup.lean`. Stability and forking are not in Mathlib.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
