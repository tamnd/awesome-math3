# T9 Sieve Methods

This page in Vietnamese: [Tiếng Việt](../vi/volumes/T9-sieve-methods.md).

[Awesome Math 3.0](../README.md) / [Number theory](../shelves/T-number-theory.md) / T9

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [T3 Analytic Number Theory](../volumes/T3-analytic-number-theory.md).

## Why read it

Are there infinitely many pairs of primes at bounded distance? In 2013 Zhang proved the answer is yes, with distance at most 70 million; within a year Maynard and the Polymath project brought it to 246. This volume teaches the sieve methods behind that story, the parity barrier that still blocks the twin prime conjecture, and the new tools that pass around it.

**Milestone.** Maynard's theorem (2015): for every $m$ there is a constant $C_m$ such that infinitely many intervals of length $C_m$ contain $m + 1$ primes.

## Start here

The books that most chapters of this volume cite.

- [Opera de Cribro](https://doi.org/10.1090/coll/057) - John Friedlander and Henryk Iwaniec, 2010, book, American Mathematical Society. A full treatment of sieve methods, from the combinatorial and Selberg sieves to the parity problem and primes of the form x^2 + y^4.
- **Sieve Methods** - H. Halberstam and H.-E. Richert, 1974, book, Academic Press. The classical text on the sieves of Brun and Selberg and on the weighted sieve, with the proof of Chen's theorem.

## Chapters in the plan

1 The sieves of Eratosthenes and Legendre; 2 Brun's sieve and the twin primes; 3 The Selberg sieve; 4 The large sieve revisited; 5 The parity problem; 6 Chen's theorem; 7 The Goldston-Pintz-Yıldırım method; 8 Zhang's theorem: primes in progressions to smooth moduli beyond $x^{1/2}$; 9 The Maynard-Tao multidimensional sieve; 10 The Polymath bounds and the limits of the method; 11 Large gaps between primes; 12 Beyond parity: primes of special forms and the Chowla conjecture.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- **Sieve Methods** - H. Halberstam and H.-E. Richert, 1974, book, Academic Press. The classical text on the sieves of Brun and Selberg and on the weighted sieve, with the proof of Chen's theorem.
- [Opera de Cribro](https://doi.org/10.1090/coll/057) - John Friedlander and Henryk Iwaniec, 2010, book, American Mathematical Society. A full treatment of sieve methods, from the combinatorial and Selberg sieves to the parity problem and primes of the form x^2 + y^4.
- [Variants of the Selberg sieve, and bounded intervals containing many primes](https://doi.org/10.1186/s40687-014-0012-7) - D. H. J. Polymath, 2014, article (free), Research in the Mathematical Sciences. The Polymath8b paper, which brings the bound on gaps between primes down to 246 with the multidimensional sieve.
- [Primes in intervals of bounded length](https://doi.org/10.1090/S0273-0979-2015-01480-1) - Andrew Granville, 2015, article (free), Bulletin of the American Mathematical Society. A survey that explains the proofs of Zhang and of Maynard on bounded gaps between primes, step by step and with the sieve weights written out.
- [Long gaps between primes](https://doi.org/10.1090/jams/876) - Kevin Ford, Ben Green and others, 2018, article, Journal of the American Mathematical Society. Proves the lower bound for large gaps between consecutive primes that Erdős asked for, with sieve weights of Maynard type.

## Sources in the plan

Friedlander and Iwaniec, Opera de Cribro (2010); Halberstam and Richert, Sieve Methods (1974); Granville, Primes in intervals of bounded length (2015).

### Recent research in the plan

Zhang's bounded gaps theorem (2013); the multidimensional sieve of Maynard (2015) and of Tao; the Polymath8 project, which brought the bound to 246; large gaps between primes (Ford, Green, Konyagin, Maynard and Tao, 2018); primes with a missing digit (Maynard, 2019); multiplicative functions in short intervals (Matomäki and Radziwiłł, 2016) and the logarithmic two-point Chowla conjecture (Tao, 2016); the twin prime conjecture, open, and the parity barrier that blocks it.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/NumberTheory/SelbergSieve.lean`, `Mathlib/NumberTheory/SmoothNumbers.lean`, `Mathlib/NumberTheory/PrimeCounting.lean`; the main theorems have little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
