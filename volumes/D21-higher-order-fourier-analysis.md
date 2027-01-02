# D21 Higher-Order Fourier Analysis

This page in Vietnamese: [Tiếng Việt](../vi/volumes/D21-higher-order-fourier-analysis.md).

[Awesome Math 3.0](../README.md) / [Discrete mathematics](../shelves/D-discrete-mathematics.md) / D21

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [D8 Additive Combinatorics](../volumes/D8-additive-combinatorics.md).

## Why read it

Fourier analysis counts three-term progressions, but it cannot see four-term ones: for those you need quadratic and higher phases, which live on nilmanifolds. This volume builds that theory and uses it to count solutions of linear equations in the primes.

**Milestone.** Linear equations in primes (Green and Tao, 2010, with the inverse theorem of Green, Tao and Ziegler, 2012 and the Möbius-nilsequences theorem): every finite-complexity system of linear forms takes prime values at all coordinates the number of times predicted by the Hardy-Littlewood heuristic.

## Start here

The books that most chapters of this volume cite.

- [Higher Order Fourier Analysis](https://terrytao.wordpress.com/wp-content/uploads/2012/12/gsm-142-tao7-higher-book-05june2012.pdf) - Terence Tao, 2012, book (free), American Mathematical Society. [doi](https://doi.org/10.1090/gsm/142). An introduction to Gowers uniformity norms, equidistribution on nilmanifolds and the inverse conjecture, with the ergodic theory parallels in each chapter.
- [Nilpotent Structures in Ergodic Theory](https://doi.org/10.1090/surv/236) - Bernard Host and Bryna Kra, 2018, book, American Mathematical Society. The structure theory of multiple ergodic averages, with characteristic factors, nilsystems, cubic measures and the relation to Gowers norms in combinatorics.

## Chapters in the plan

1 Why linear Fourier analysis fails for four-term progressions; 2 Gowers norms and the generalized von Neumann theorem; 3 The U^3 inverse theorem and quadratic Fourier analysis; 4 Nilsequences and nilmanifolds; 5 The inverse theorem for all Gowers norms; 6 Arithmetic regularity and counting lemmas; 7 Quantitative bounds for Szemerédi's theorem; 8 Three-term progressions: the bounds of Bloom and Sisask and of Kelley and Meka; 9 Polynomial progressions; 10 Pseudorandom majorants, transference and the Green-Tao theorem; 11 The Möbius function and nilsequences; 12 Linear equations in primes.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Higher Order Fourier Analysis](https://terrytao.wordpress.com/wp-content/uploads/2012/12/gsm-142-tao7-higher-book-05june2012.pdf) - Terence Tao, 2012, book (free), American Mathematical Society. [doi](https://doi.org/10.1090/gsm/142). An introduction to Gowers uniformity norms, equidistribution on nilmanifolds and the inverse conjecture, with the ergodic theory parallels in each chapter.
- [Nilpotent Structures in Ergodic Theory](https://doi.org/10.1090/surv/236) - Bernard Host and Bryna Kra, 2018, book, American Mathematical Society. The structure theory of multiple ergodic averages, with characteristic factors, nilsystems, cubic measures and the relation to Gowers norms in combinatorics.
- [Linear equations in primes](https://doi.org/10.4007/annals.2010.171.1753) - Benjamin Green and Terence Tao, 2010, article (free), Annals of Mathematics. Counts the prime solutions of finite-complexity systems of linear forms with the Hardy-Littlewood asymptotics, conditional on the inverse and Möbius-nilsequences conjectures that later work proved.
- [An inverse theorem for the Gowers U^(s+1)\[N\]-norm](https://arxiv.org/abs/1009.3998) - Ben Green, Terence Tao and others, 2012, article (free), Annals of Mathematics. [doi](https://doi.org/10.4007/annals.2012.176.2.11). The proof that a bounded function with large Gowers norm correlates with a nilsequence, which completes the count of linear patterns in the primes.
- [Quantitative bounds in the inverse theorem for the Gowers U^(s+1)-norms over cyclic groups](https://arxiv.org/abs/1811.00718) - Frederick Manners, 2018, preprint (free). A new proof of the inverse theorem for all Gowers norms over cyclic groups of prime order, with double-exponential bounds and without regularity or non-standard analysis.
- [Improved bounds for Szemerédi's theorem](https://arxiv.org/abs/2402.17995) - James Leng, Ashwin Sah and others, 2024, preprint (free). Gives the first bounds of the form N times exp of a power of log log N for sets without k-term progressions, for every k at least 5.

## Sources in the plan

Tao, Higher Order Fourier Analysis (2012); Green and Tao, Linear equations in primes (Ann. of Math., 2010); Host and Kra, Nilpotent Structures in Ergodic Theory (2018).

## People

The people whose works this volume cites most, and the people chosen for it.

- [Terence Tao](https://www.math.ucla.edu/~tao/) - Born 1975, Harmonic analysis, partial differential equations and combinatorics. Writes textbooks and lecture notes on real analysis, measure theory and harmonic analysis that the analysis volumes cite, and works on dispersive equations and additive combinatorics. Volumes: [S20](../volumes/S20-sequences-and-series.md), [F1](../volumes/F1-proofs.md), [F4](../volumes/F4-formal-mathematics.md), [F8](../volumes/F8-model-theory.md), [F22](../volumes/F22-proof-mining.md), [F24](../volumes/F24-large-scale-formalization.md), [A2](../volumes/A2-advanced-linear-algebra.md), [A24](../volumes/A24-asymptotic-group-theory.md) and 20 more. Cited works: 29.

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [Improved bounds for Szemerédi's theorem](https://arxiv.org/abs/2402.17995) - James Leng, Ashwin Sah and others, 2024, preprint (free). Gives the first bounds of the form N times exp of a power of log log N for sets without k-term progressions, for every k at least 5.

## Recent research in the plan

Green, Tao and Ziegler (2012) proved the inverse theorem for all Gowers norms, which completed the program of linear equations in primes. Manners (2018) gave the first inverse theorem for all Gowers norms with explicit bounds, and Leng, Sah and Sawhney (2024) gave quasi-polynomial bounds and with them improved bounds for Szemerédi's theorem for all progression lengths. Kelley and Meka (2023) proved a quasi-polynomial bound for three-term progressions. Peluse (2020) proved power-saving bounds for polynomial progressions with distinct degrees. Tao (2016) proved the logarithmic Chowla conjecture for two-point correlations and with it the Erdős discrepancy problem. The right bounds for four-term progressions are open.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Combinatorics/Additive/AP`, `Mathlib/Combinatorics/Additive/Corner`; Gowers norms and nilsequences have little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `90b7cc1`, 1 January 2027, release v0.1.98. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
