# N37 Pointwise Convergence and Time-Frequency Analysis

[Awesome Math 3.0](../README.md) / [Analysis](../shelves/N-analysis.md) / N37

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [N13 Harmonic Analysis](../volumes/N13-harmonic-analysis.md), [N16 Ergodic Theory](../volumes/N16-ergodic-theory.md).

## Why read it

Does the Fourier series of a square-integrable function converge at almost every point? Carleson proved that it does in 1966. The proof cuts the time-frequency plane into tiles, and this method went on to bound the bilinear Hilbert transform, to prove pointwise ergodic theorems along polynomials, and to build the first large formal proof in harmonic analysis.

**Milestone.** Carleson's theorem: the Fourier series of a function in L^2 of the circle converges almost everywhere, with Hunt's extension to L^p for p > 1.

## Chapters in the plan

1 Pointwise convergence: Lusin's problem and Kolmogorov's counterexample; 2 Maximal operators and the Stein-Nikishin principle; 3 Wave packets and the time-frequency plane; 4 Carleson's theorem by Fefferman's method; 5 The proof of Lacey and Thiele; 6 The bilinear Hilbert transform; 7 Polynomial Carleson operators; 8 Variation and oscillation estimates; 9 Pointwise ergodic theorems along polynomials; 10 Discrete analogues and the circle method; 11 Sparse domination and the A_2 theorem; 12 A formal proof of Carleson's theorem.

## Sources in the plan

Thiele, *Wave Packet Analysis* (2006); Muscalu and Schlag, *Classical and Multilinear Harmonic Analysis* (2013); Grafakos, *Modern Fourier Analysis* (3rd edition, 2014).

### Recent research in the plan

Lie (2009 for the quadratic case, 2020 in general): the polynomial Carleson operator is bounded. Hytönen (Annals of Mathematics, 2012): the A_2 theorem. Lerner (2013): a short proof of the A_2 theorem by sparse domination. Oberlin, Seeger, Tao, Thiele and Wright: variation-norm Carleson theorems. Krause, Mirek and Tao (Annals of Mathematics, 2022): pointwise ergodic theorems for non-conventional bilinear polynomial averages. A Lean project led by Floris van Doorn completed a formal proof of Carleson's theorem in 2025. Kosz, Mirek, Peluse, Wan and Wright (preprint, 2024): pointwise convergence of multilinear polynomial ergodic averages for polynomials of distinct degrees. Open: the same for general polynomials. As of December 2026 no refereed proof is known of a bound for the triangular Hilbert transform; a preprint of OpenAI of September 2026 claims one from L^3 × L^3 to L^(3/2).

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/Fourier/AddCircle.lean`, `Mathlib/Dynamics/BirkhoffSum`; little support. The formal proof of Carleson's theorem lives in a separate Lean project, not in Mathlib.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
