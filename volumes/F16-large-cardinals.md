# F16 Large Cardinals and Inner Models

This page in Vietnamese: [Tiếng Việt](../vi/volumes/F16-large-cardinals.md).

[Awesome Math 3.0](../README.md) / [Foundations](../shelves/F-foundations.md) / F16

Research. Status: planned. Size: 450 pages.

## Before and after

Read first: [F9 Forcing](../volumes/F9-forcing.md).

## Why read it

Large cardinal axioms are the strongest axioms that set theorists use, and they form a single scale of strength on which almost every natural theory sits. They decide questions that ZFC leaves open, such as the determinacy of projective games, and the inner model program builds for each of them a canonical universe like L.

**Milestone.** The theorem of Martin and Steel: if there are infinitely many Woodin cardinals, then every projective set of reals is determined, and so every projective set is Lebesgue measurable.

## Start here

The books that most chapters of this volume cite.

- [Handbook of Set Theory](https://doi.org/10.1007/978-1-4020-5764-9) - 2010, book, Springer. Three volumes of surveys by the researchers of the field, with long chapters on large cardinals, determinacy, forcing axioms and inner models.

## Chapters in the plan

1 Measurable cardinals and elementary embeddings; 2 Kunen's inconsistency and the top of the hierarchy; 3 Strong and supercompact cardinals; 4 Indestructibility and forcing axioms: PFA and Martin's maximum; 5 Inner models: L[U] and the Dodd-Jensen core model; 6 Fine structure and mice; 7 Woodin cardinals and projective determinacy; 8 The core model induction; 9 Woodin's HOD dichotomy and the Ultimate L program; 10 The Ultrapower Axiom; 11 Forcing axioms and the size of the continuum; 12 Open problems: inner models for a supercompact cardinal and the HOD conjecture.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Handbook of Set Theory](https://doi.org/10.1007/978-1-4020-5764-9) - 2010, book, Springer. Three volumes of surveys by the researchers of the field, with long chapters on large cardinals, determinacy, forcing axioms and inner models.
- [An Outline of Inner Model Theory](https://doi.org/10.1007/978-1-4020-5764-9_20) - John R. Steel, 2010, chapter, Handbook of Set Theory. The survey of fine structure, iteration trees and mice that the plan of F16 calls the map of inner model theory.

## Sources in the plan

Kanamori, The Higher Infinite (2003); Foreman and Kanamori (eds.), Handbook of Set Theory (2010); Jech, Set Theory (2003).

### Recent research in the plan

The theorem of Asperó and Schindler (2021) that Martin's maximum ++ implies Woodin's axiom (*); Woodin's HOD dichotomy theorem and his HOD conjecture, open; the Ultimate L program and its axiom V = Ultimate L, proposed by Woodin; Goldberg's Ultrapower Axiom and its consequences for the order of supercompact cardinals (his book, 2022); Sargsyan's work on the core model induction and hod mice; the equiconsistency of PFA with a supercompact cardinal, open in one direction; Steel's handbook outline of inner model theory (2010), still the map of the field.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/SetTheory/Cardinal` (`Regular.lean`, `Cofinality`), `Mathlib/Order/Filter/Ultrafilter`. An elementary embedding of the universe is a class map, which Lean can state for `ZFSet` only as a schema; math3-lean states measurable cardinals through ultrafilters, and the other large cardinal axioms are stated with a written reason.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
