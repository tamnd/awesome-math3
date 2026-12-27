# T9 Sieve Methods

[Awesome Math 3.0](../README.md) / [Number theory](../shelves/T-number-theory.md) / T9

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [T3 Analytic Number Theory](../volumes/T3-analytic-number-theory.md).

## Why read it

Are there infinitely many pairs of primes at bounded distance? In 2013 Zhang proved the answer is yes, with distance at most 70 million; within a year Maynard and the Polymath project brought it to 246. This volume teaches the sieve methods behind that story, the parity barrier that still blocks the twin prime conjecture, and the new tools that pass around it.

**Milestone.** Maynard's theorem (2015): for every $m$ there is a constant $C_m$ such that infinitely many intervals of length $C_m$ contain $m + 1$ primes.

## Chapters in the plan

1 The sieves of Eratosthenes and Legendre; 2 Brun's sieve and the twin primes; 3 The Selberg sieve; 4 The large sieve revisited; 5 The parity problem; 6 Chen's theorem; 7 The Goldston-Pintz-Yıldırım method; 8 Zhang's theorem: primes in progressions to smooth moduli beyond $x^{1/2}$; 9 The Maynard-Tao multidimensional sieve; 10 The Polymath bounds and the limits of the method; 11 Large gaps between primes; 12 Beyond parity: primes of special forms and the Chowla conjecture.

## Sources in the plan

Friedlander and Iwaniec, Opera de Cribro (2010); Halberstam and Richert, Sieve Methods (1974); Granville, Primes in intervals of bounded length (2015).

### Recent research in the plan

Zhang's bounded gaps theorem (2013); the multidimensional sieve of Maynard (2015) and of Tao; the Polymath8 project, which brought the bound to 246; large gaps between primes (Ford, Green, Konyagin, Maynard and Tao, 2018); primes with a missing digit (Maynard, 2019); multiplicative functions in short intervals (Matomäki and Radziwiłł, 2016) and the logarithmic two-point Chowla conjecture (Tao, 2016); the twin prime conjecture, open, and the parity barrier that blocks it.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/NumberTheory/SelbergSieve.lean`, `Mathlib/NumberTheory/SmoothNumbers.lean`, `Mathlib/NumberTheory/PrimeCounting.lean`; the main theorems have little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
