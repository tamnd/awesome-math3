# T17 Automorphic L-Functions

This page in Vietnamese: [Tiếng Việt](../vi/volumes/T17-automorphic-l-functions.md).

[Awesome Math 3.0](../README.md) / [Number theory](../shelves/T-number-theory.md) / T17

Research. Status: planned. Size: 450 pages.

## Before and after

Read first: [T11 Automorphic Forms](../volumes/T11-automorphic-forms.md).

## Why read it

Every automorphic representation has an L-function, and almost every open problem of the Langlands program is a statement about one: its analytic continuation, its size on the critical line, the location of its zeros. This volume builds the methods that construct these L-functions and the methods that bound them, from Rankin-Selberg to the subconvexity bounds of the last fifteen years.

**Milestone.** The subconvexity theorem of Michel and Venkatesh (2010): the L-functions of automorphic representations of $\mathrm{GL}_2$ and of $\mathrm{GL}_2 \times \mathrm{GL}_2$ over a number field satisfy a bound strictly below the convexity bound, uniformly in all aspects.

## Start here

The books that most chapters of this volume cite.

- [Automorphic Representations and L-Functions for the General Linear Group](https://doi.org/10.1017/CBO9780511973628) - Dorian Goldfeld and Joseph Hundley, 2011, book, Cambridge University Press. A graduate text that builds automorphic representations of the general linear group over the adeles, starting from GL(1), and their L-functions.
- [Eisenstein Series and Automorphic L-Functions](https://doi.org/10.1090/coll/058) - Freydoon Shahidi, 2010, book, American Mathematical Society. The Langlands-Shahidi method, which gets the analytic properties of automorphic L-functions from the constant terms of Eisenstein series.
- [Lectures on Automorphic L-functions](https://doi.org/10.1090/fim/020) - James W. Cogdell, Henry H. Kim and others, 2009, book, American Mathematical Society. Three sets of lectures on L-functions of GL(n), on the Langlands-Shahidi method and on the analytic use of automorphic L-functions.

## Chapters in the plan

1 L-functions of automorphic representations: what is expected; 2 Rankin-Selberg integrals for $\mathrm{GL}_n \times \mathrm{GL}_m$; 3 The Langlands-Shahidi method; 4 Converse theorems of Cogdell and Piatetski-Shapiro; 5 Functoriality: symmetric square, cube and fourth power; 6 Bounds toward the Ramanujan conjecture; 7 The convexity bound and the subconvexity problem; 8 Amplification and moments; 9 Subconvexity for $\mathrm{GL}_2$ by periods; 10 Subconvexity for $\mathrm{GL}_3$ and $\mathrm{GL}_n$; 11 Symmetric power functoriality for modular forms; 12 Quantum unique ergodicity and open problems.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Lectures on Automorphic L-functions](https://doi.org/10.1090/fim/020) - James W. Cogdell, Henry H. Kim and others, 2009, book, American Mathematical Society. Three sets of lectures on L-functions of GL(n), on the Langlands-Shahidi method and on the analytic use of automorphic L-functions.
- [Eisenstein Series and Automorphic L-Functions](https://doi.org/10.1090/coll/058) - Freydoon Shahidi, 2010, book, American Mathematical Society. The Langlands-Shahidi method, which gets the analytic properties of automorphic L-functions from the constant terms of Eisenstein series.
- [Automorphic Representations and L-Functions for the General Linear Group](https://doi.org/10.1017/CBO9780511973628) - Dorian Goldfeld and Joseph Hundley, 2011, book, Cambridge University Press. A graduate text that builds automorphic representations of the general linear group over the adeles, starting from GL(1), and their L-functions.
- [Mass equidistribution for Hecke eigenforms](https://doi.org/10.4007/annals.2010.172.1517) - Roman Holowinsky and Kannan Soundararajan, 2010, article, Annals of Mathematics. Proves quantum unique ergodicity for holomorphic Hecke eigenforms by two methods that cover each other's failures.
- [The subconvexity problem for GL2](https://doi.org/10.1007/s10240-010-0025-8) - Philippe Michel and Akshay Venkatesh, 2010, article, Publications Mathématiques de l'IHÉS. The subconvexity bound for L-functions of GL(2) over any number field, uniform in all aspects, which is the milestone of the volume.
- [Symmetric power functoriality for holomorphic modular forms](https://doi.org/10.1007/s10240-021-00127-3) - James Newton and Jack A. Thorne, 2021, article, Publications Mathématiques de l'IHÉS. Proves that each symmetric power of a level one holomorphic newform is automorphic.

## Sources in the plan

Iwaniec and Kowalski, Analytic Number Theory (2004); Cogdell, Kim and Murty, Lectures on Automorphic L-functions (2004); Shahidi, Eisenstein Series and Automorphic L-Functions (2010).

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [Symmetric power functoriality for holomorphic modular forms](https://doi.org/10.1007/s10240-021-00127-3) - James Newton and Jack A. Thorne, 2021, article, Publications Mathématiques de l'IHÉS. Proves that each symmetric power of a level one holomorphic newform is automorphic.

### Recent research in the plan

Subconvexity for $\mathrm{GL}_2$ over number fields (Michel and Venkatesh, 2010); quantum unique ergodicity for holomorphic Hecke eigenforms (Holowinsky and Soundararajan, 2010); subconvexity for $\mathrm{GL}_3$ by the delta method (Munshi) and for standard L-functions of $\mathrm{GL}_n$ in the spectral aspect (Nelson); symmetric power functoriality for holomorphic modular forms (Newton and Thorne, 2021); the bound 7/64 toward Ramanujan (Kim and Sarnak), still the best for $\mathrm{GL}_2$ over $\mathbb{Q}$; functoriality beyond endoscopy, open.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support: `Mathlib/NumberTheory/LSeries`, `Mathlib/NumberTheory/ModularForms/LFunction.lean`.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
