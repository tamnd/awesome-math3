# T18 The Riemann Zeta Function

This page in Vietnamese: [Tiếng Việt](../vi/volumes/T18-riemann-zeta-function.md).

[Awesome Math 3.0](../README.md) / [Number theory](../shelves/T-number-theory.md) / T18

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [T3 Analytic Number Theory](../volumes/T3-analytic-number-theory.md), [P9 Random Matrices](../volumes/P9-random-matrices.md).

## Why read it

As of December 2026 no refereed proof is known of the Riemann hypothesis, and a preprint of OpenAI of that month claims one. Much is known about the zeta function: how many zeros lie on the critical line, how large $|\zeta(1/2 + it)|$ can be, and why its zeros repel like the eigenvalues of random matrices. This volume brings you to the results of the last decade, which join analytic number theory with probability.

**Milestone.** Selberg's central limit theorem: as $t$ ranges over $[T, 2T]$, the quantity $\log|\zeta(1/2 + it)| / \sqrt{\tfrac{1}{2} \log\log T}$ tends in distribution to a standard Gaussian.

## Start here

The books that most chapters of this volume cite.

- **The Riemann Zeta-Function: Theory and Applications** - Aleksandar Ivić, 2003, book, Dover Publications. The Dover reprint of the book of 1985, which treats the zeros, mean values, power moments and the divisor problem with the methods of exponential sums.

## Chapters in the plan

1 The zeta function revisited; 2 Counting zeros and the Riemann-von Mangoldt formula; 3 Zeros on the critical line: Hardy, Selberg, Levinson; 4 Zero-density estimates; 5 Large values of Dirichlet polynomials and the Guth-Maynard bound; 6 Moments: Hardy-Littlewood, Ingham and the conjectures; 7 Random matrix models: Montgomery's pair correlation and Keating-Snaith; 8 Conditional bounds for moments; 9 Selberg's central limit theorem; 10 Maxima in short intervals and the Fyodorov-Hiary-Keating conjecture; 11 The de Bruijn-Newman constant; 12 Universality and the Lindelöf hypothesis.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- **The Riemann Zeta-Function: Theory and Applications** - Aleksandar Ivić, 2003, book, Dover Publications. The Dover reprint of the book of 1985, which treats the zeros, mean values, power moments and the divisor problem with the methods of exponential sums.
- [Moments of the Riemann zeta function](https://doi.org/10.4007/annals.2009.170.981) - Kannan Soundararajan, 2009, article, Annals of Mathematics. Assumes the Riemann hypothesis and gets upper bounds for all moments of the zeta function on the critical line that miss the conjectured order by a small power of log T.
- [Sharp conditional bounds for moments of the Riemann zeta function](https://arxiv.org/abs/1305.4618) - Adam J. Harper, 2013, preprint (free). Assumes the Riemann hypothesis and gets upper bounds for the moments of the zeta function of the conjectured order of magnitude.

## Sources in the plan

Titchmarsh, The Theory of the Riemann Zeta-Function (1986); Ivić, The Riemann Zeta-Function (1985); Montgomery and Vaughan, Multiplicative Number Theory I (2007).

### Recent research in the plan

A new large value estimate for Dirichlet polynomials and the improved zero-density bound of Guth and Maynard (2024); the proof that the de Bruijn-Newman constant is non-negative (Rodgers and Tao, 2020); sharp conditional bounds for moments (Soundararajan, 2009; Harper, 2013); the Fyodorov-Hiary-Keating conjecture on maxima in short intervals (Arguin, Bourgade and Radziwiłł); more than five twelfths of the zeros on the critical line (Pratt, Robles, Zaharescu and Zeindler, 2020); the verification of the Riemann hypothesis up to height $3 \cdot 10^{12}$ (Platt and Trudgian, 2021).

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/NumberTheory/LSeries` (`RiemannZeta.lean`, `HardyZ.lean`, `RiemannZetaLogDeriv.lean`, `ZetaZeros.lean`), `Mathlib/NumberTheory/ZetaValues.lean`. The theorems on zeros and moments have little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
