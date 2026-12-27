# N37 Pointwise Convergence and Time-Frequency Analysis

This page in Vietnamese: [Tiếng Việt](../vi/volumes/N37-pointwise-convergence-time-frequency.md).

[Awesome Math 3.0](../README.md) / [Analysis](../shelves/N-analysis.md) / N37

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [N13 Harmonic Analysis](../volumes/N13-harmonic-analysis.md), [N16 Ergodic Theory](../volumes/N16-ergodic-theory.md).

## Why read it

Does the Fourier series of a square-integrable function converge at almost every point? Carleson proved that it does in 1966. The proof cuts the time-frequency plane into tiles, and this method went on to bound the bilinear Hilbert transform, to prove pointwise ergodic theorems along polynomials, and to build the first large formal proof in harmonic analysis.

**Milestone.** Carleson's theorem: the Fourier series of a function in L^2 of the circle converges almost everywhere, with Hunt's extension to L^p for p > 1.

## Start here

The books that most chapters of this volume cite.

- [Classical and Multilinear Harmonic Analysis](https://doi.org/10.1017/cbo9781139047081) - Camil Muscalu and Wilhelm Schlag, 2013, book, Cambridge University Press. Volume I covers Fourier series, Calderón-Zygmund theory, Littlewood-Paley theory, BMO and Hardy spaces, oscillatory integrals and restriction, with many exercises.
- [Classical and Multilinear Harmonic Analysis](https://doi.org/10.1017/cbo9781139410397) - Camil Muscalu and Wilhelm Schlag, 2013, book, Cambridge University Press. Volume II treats multilinear operators, the bilinear Hilbert transform, Carleson's theorem by time-frequency analysis, and the Calderón commutators.
- [Wave Packet Analysis](https://doi.org/10.1090/cbms/105) - Christoph Thiele, 2006, book, American Mathematical Society. Short lectures on time-frequency analysis that prove the boundedness of the bilinear Hilbert transform and Carleson's theorem with wave packets and tree selection.

## Chapters in the plan

1 Pointwise convergence: Lusin's problem and Kolmogorov's counterexample; 2 Maximal operators and the Stein-Nikishin principle; 3 Wave packets and the time-frequency plane; 4 Carleson's theorem by Fefferman's method; 5 The proof of Lacey and Thiele; 6 The bilinear Hilbert transform; 7 Polynomial Carleson operators; 8 Variation and oscillation estimates; 9 Pointwise ergodic theorems along polynomials; 10 Discrete analogues and the circle method; 11 Sparse domination and the A_2 theorem; 12 A formal proof of Carleson's theorem.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Wave Packet Analysis](https://doi.org/10.1090/cbms/105) - Christoph Thiele, 2006, book, American Mathematical Society. Short lectures on time-frequency analysis that prove the boundedness of the bilinear Hilbert transform and Carleson's theorem with wave packets and tree selection.
- [Classical and Multilinear Harmonic Analysis](https://doi.org/10.1017/cbo9781139047081) - Camil Muscalu and Wilhelm Schlag, 2013, book, Cambridge University Press. Volume I covers Fourier series, Calderón-Zygmund theory, Littlewood-Paley theory, BMO and Hardy spaces, oscillatory integrals and restriction, with many exercises.
- [Classical and Multilinear Harmonic Analysis](https://doi.org/10.1017/cbo9781139410397) - Camil Muscalu and Wilhelm Schlag, 2013, book, Cambridge University Press. Volume II treats multilinear operators, the bilinear Hilbert transform, Carleson's theorem by time-frequency analysis, and the Calderón commutators.
- [The Polynomial Carleson operator](https://arxiv.org/abs/1105.4504) - Victor Lie, 2020, article (free), Annals of Mathematics. [doi](https://doi.org/10.4007/annals.2020.192.1.2). Proves that the Carleson operator with polynomial phases of any degree is bounded on L^p for 1 < p < infinity, which answers a question of Stein.
- [Pointwise ergodic theorems for non-conventional bilinear polynomial averages](https://arxiv.org/abs/2008.00857) - Ben Krause, Mariusz Mirek and others, 2022, article (free), Annals of Mathematics. [doi](https://doi.org/10.4007/annals.2022.195.3.4). Proves pointwise convergence of the bilinear averages along x and a polynomial of degree at least 2, with time-frequency methods and inverse theorems.

## Sources in the plan

Thiele, *Wave Packet Analysis* (2006); Muscalu and Schlag, *Classical and Multilinear Harmonic Analysis* (2013); Grafakos, *Modern Fourier Analysis* (3rd edition, 2014).

## People

The people whose works this volume cites most, and the people chosen for it.

- **Camil Muscalu** - Volumes: [N37](../volumes/N37-pointwise-convergence-time-frequency.md). Cited works: 2.
- **Wilhelm Schlag** - Volumes: [N37](../volumes/N37-pointwise-convergence-time-frequency.md). Cited works: 2.

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [Pointwise ergodic theorems for non-conventional bilinear polynomial averages](https://arxiv.org/abs/2008.00857) - Ben Krause, Mariusz Mirek and others, 2022, article (free), Annals of Mathematics. [doi](https://doi.org/10.4007/annals.2022.195.3.4). Proves pointwise convergence of the bilinear averages along x and a polynomial of degree at least 2, with time-frequency methods and inverse theorems.
- [The Polynomial Carleson operator](https://arxiv.org/abs/1105.4504) - Victor Lie, 2020, article (free), Annals of Mathematics. [doi](https://doi.org/10.4007/annals.2020.192.1.2). Proves that the Carleson operator with polynomial phases of any degree is bounded on L^p for 1 < p < infinity, which answers a question of Stein.

### Recent research in the plan

Lie (2009 for the quadratic case, 2020 in general): the polynomial Carleson operator is bounded. Hytönen (Annals of Mathematics, 2012): the A_2 theorem. Lerner (2013): a short proof of the A_2 theorem by sparse domination. Oberlin, Seeger, Tao, Thiele and Wright: variation-norm Carleson theorems. Krause, Mirek and Tao (Annals of Mathematics, 2022): pointwise ergodic theorems for non-conventional bilinear polynomial averages. A Lean project led by Floris van Doorn completed a formal proof of Carleson's theorem in 2025. Kosz, Mirek, Peluse, Wan and Wright (preprint, 2024): pointwise convergence of multilinear polynomial ergodic averages for polynomials of distinct degrees. Open: the same for general polynomials. As of December 2026 no refereed proof is known of a bound for the triangular Hilbert transform; a preprint of OpenAI of September 2026 claims one from L^3 × L^3 to L^(3/2).

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/Fourier/AddCircle.lean`, `Mathlib/Dynamics/BirkhoffSum`; little support. The formal proof of Carleson's theorem lives in a separate Lean project, not in Mathlib.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
