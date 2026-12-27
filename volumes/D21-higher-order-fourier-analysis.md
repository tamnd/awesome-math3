# D21 Higher-Order Fourier Analysis

[Awesome Math 3.0](../README.md) / [Discrete mathematics](../shelves/D-discrete-mathematics.md) / D21

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [D8 Additive Combinatorics](../volumes/D8-additive-combinatorics.md).

## Why read it

Fourier analysis counts three-term progressions, but it cannot see four-term ones: for those you need quadratic and higher phases, which live on nilmanifolds. This volume builds that theory and uses it to count solutions of linear equations in the primes.

**Milestone.** Linear equations in primes (Green and Tao, 2010, with the inverse theorem of Green, Tao and Ziegler, 2012 and the Möbius-nilsequences theorem): every finite-complexity system of linear forms takes prime values at all coordinates the number of times predicted by the Hardy-Littlewood heuristic.

## Chapters in the plan

1 Why linear Fourier analysis fails for four-term progressions; 2 Gowers norms and the generalized von Neumann theorem; 3 The U^3 inverse theorem and quadratic Fourier analysis; 4 Nilsequences and nilmanifolds; 5 The inverse theorem for all Gowers norms; 6 Arithmetic regularity and counting lemmas; 7 Quantitative bounds for Szemerédi's theorem; 8 Three-term progressions: the bounds of Bloom and Sisask and of Kelley and Meka; 9 Polynomial progressions; 10 Pseudorandom majorants, transference and the Green-Tao theorem; 11 The Möbius function and nilsequences; 12 Linear equations in primes.

## Sources in the plan

Tao, Higher Order Fourier Analysis (2012); Green and Tao, Linear equations in primes (Ann. of Math., 2010); Host and Kra, Nilpotent Structures in Ergodic Theory (2018).

### Recent research in the plan

Green, Tao and Ziegler (2012) proved the inverse theorem for all Gowers norms, which completed the program of linear equations in primes. Manners (2018) gave the first inverse theorem for all Gowers norms with explicit bounds, and Leng, Sah and Sawhney (2024) gave quasi-polynomial bounds and with them improved bounds for Szemerédi's theorem for all progression lengths. Kelley and Meka (2023) proved a quasi-polynomial bound for three-term progressions. Peluse (2020) proved power-saving bounds for polynomial progressions with distinct degrees. Tao (2016) proved the logarithmic Chowla conjecture for two-point correlations and with it the Erdős discrepancy problem. The right bounds for four-term progressions are open.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Combinatorics/Additive/AP`, `Mathlib/Combinatorics/Additive/Corner`; Gowers norms and nilsequences have little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
