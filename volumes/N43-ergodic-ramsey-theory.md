# N43 Ergodic Ramsey Theory

This page in Vietnamese: [Tiếng Việt](../vi/volumes/N43-ergodic-ramsey-theory.md).

[Awesome Math 3.0](../README.md) / [Analysis](../shelves/N-analysis.md) / N43

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [N16 Ergodic Theory](../volumes/N16-ergodic-theory.md).

## Why read it

Furstenberg turned Szemerédi's theorem into a statement about recurrence in a measure-preserving system. That bridge carries structure theory from dynamics to combinatorics and number theory: nilsystems, Gowers norms and the Green-Tao theorem. The field now attacks sumset problems and the Chowla and Sarnak conjectures.

**Milestone.** The theorem of Host and Kra (Annals of Mathematics, 2005): multiple ergodic averages converge in L^2, with their characteristic factors given by nilsystems.

## Start here

The books that most chapters of this volume cite.

- [Higher Order Fourier Analysis](https://terrytao.wordpress.com/wp-content/uploads/2012/12/gsm-142-tao7-higher-book-05june2012.pdf) - Terence Tao, 2012, book (free), American Mathematical Society. [doi](https://doi.org/10.1090/gsm/142). An introduction to Gowers uniformity norms, equidistribution on nilmanifolds and the inverse conjecture, with the ergodic theory parallels in each chapter.
- [Nilpotent Structures in Ergodic Theory](https://doi.org/10.1090/surv/236) - Bernard Host and Bryna Kra, 2018, book, American Mathematical Society. The structure theory of multiple ergodic averages, with characteristic factors, nilsystems, cubic measures and the relation to Gowers norms in combinatorics.

## Chapters in the plan

1 The Furstenberg correspondence principle; 2 Multiple recurrence and Szemerédi's theorem; 3 Multidimensional and polynomial Szemerédi theorems; 4 Characteristic factors; 5 Host-Kra structure theory and nilsystems; 6 Nilsequences; 7 Gowers norms and the inverse theorem; 8 The Green-Tao theorem; 9 Möbius disjointness and Sarnak's conjecture; 10 Logarithmic Chowla and the Erdős discrepancy problem; 11 Sumsets in sets of positive density; 12 Infinite sumsets.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Higher Order Fourier Analysis](https://terrytao.wordpress.com/wp-content/uploads/2012/12/gsm-142-tao7-higher-book-05june2012.pdf) - Terence Tao, 2012, book (free), American Mathematical Society. [doi](https://doi.org/10.1090/gsm/142). An introduction to Gowers uniformity norms, equidistribution on nilmanifolds and the inverse conjecture, with the ergodic theory parallels in each chapter.
- [Nilpotent Structures in Ergodic Theory](https://doi.org/10.1090/surv/236) - Bernard Host and Bryna Kra, 2018, book, American Mathematical Society. The structure theory of multiple ergodic averages, with characteristic factors, nilsystems, cubic measures and the relation to Gowers norms in combinatorics.
- [Universal characteristic factors and Furstenberg averages](https://arxiv.org/abs/math/0403212) - Tamar Ziegler, 2007, article (free), Journal of the American Mathematical Society. [doi](https://doi.org/10.1090/s0894-0347-06-00532-7). The proof that nilsystems are characteristic factors for multiple ergodic averages, found independently of Host and Kra, with the convergence of Furstenberg averages in L^2.
- [An inverse theorem for the Gowers U^(s+1)\[N\]-norm](https://arxiv.org/abs/1009.3998) - Ben Green, Terence Tao and others, 2012, article (free), Annals of Mathematics. [doi](https://doi.org/10.4007/annals.2012.176.2.11). The proof that a bounded function with large Gowers norm correlates with a nilsequence, which completes the count of linear patterns in the primes.

## Sources in the plan

Furstenberg, *Recurrence in Ergodic Theory and Combinatorial Number Theory* (1981); Host and Kra, *Nilpotent Structures in Ergodic Theory* (2018); Tao, *Higher Order Fourier Analysis* (2012).

## People

The people whose works this volume cites most, and the people chosen for it.

- **Tamar Ziegler** - Volumes: [N43](../volumes/N43-ergodic-ramsey-theory.md), [D21](../volumes/D21-higher-order-fourier-analysis.md). Cited works: 2.
- [Terence Tao](https://www.math.ucla.edu/~tao/) - Born 1975, Harmonic analysis, partial differential equations and combinatorics. Writes textbooks and lecture notes on real analysis, measure theory and harmonic analysis that the analysis volumes cite, and works on dispersive equations and additive combinatorics. Volumes: [S20](../volumes/S20-sequences-and-series.md), [F1](../volumes/F1-proofs.md), [F4](../volumes/F4-formal-mathematics.md), [F8](../volumes/F8-model-theory.md), [F22](../volumes/F22-proof-mining.md), [F24](../volumes/F24-large-scale-formalization.md), [A2](../volumes/A2-advanced-linear-algebra.md), [A24](../volumes/A24-asymptotic-group-theory.md) and 20 more. Cited works: 29.

## Recent research in the plan

Ziegler (Journal of the AMS, 2007): universal characteristic factors. Green and Tao (Annals of Mathematics, 2008): the primes contain arbitrarily long arithmetic progressions. Green, Tao and Ziegler (Annals of Mathematics, 2012): the inverse theorem for the Gowers norms. Tao (2016): the logarithmic Chowla conjecture for two-point correlations, and the Erdős discrepancy problem. Moreira, Richter and Robertson (Annals of Mathematics, 2019): sets of positive density contain B ⊕ B for an infinite set B. Kra, Moreira, Richter and Robertson: infinite sumsets B + B + t in sets of positive density. Leng, Sah and Sawhney (2024): quasipolynomial bounds in Szemerédi's theorem. Open: Sarnak's conjecture.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Dynamics/Ergodic`, `Mathlib/Combinatorics/Additive`; little support for multiple recurrence.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `90b7cc1`, 1 January 2027, release v0.1.98. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
