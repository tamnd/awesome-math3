# T15 Iwasawa Theory

This page in Vietnamese: [Tiếng Việt](../vi/volumes/T15-iwasawa-theory.md).

[Awesome Math 3.0](../README.md) / [Number theory](../shelves/T-number-theory.md) / T15

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [T12 Galois Representations](../volumes/T12-galois-representations.md), [T16 Arithmetic of Elliptic Curves](../volumes/T16-arithmetic-of-elliptic-curves.md).

## Why read it

Class numbers in a tower of cyclotomic fields grow by a strict rule, and their p-parts are controlled by a p-adic L-function. The main conjecture says that an algebraic object, a Selmer group, and an analytic one, a p-adic L-function, carry the same information. This volume proves it for $\mathbb{Q}$ and takes you to the Euler systems that attack the Birch and Swinnerton-Dyer conjecture.

**Milestone.** The main conjecture of Iwasawa theory for $\mathbb{Q}$ (Mazur and Wiles, 1984): the characteristic ideal of the unramified Iwasawa module equals the ideal of the Kubota-Leopoldt p-adic L-function.

## Start here

The books that most chapters of this volume cite.

- [Cyclotomic Fields and Zeta Values](https://doi.org/10.1007/978-3-540-33069-1) - John Coates and R. Sujatha, 2006, book, Springer. A short text that proves the main conjecture for the cyclotomic field of p-th roots of unity, with the Euler system of cyclotomic units.
- [Euler Systems](https://doi.org/10.1515/9781400865208) - Karl Rubin, 2000, book, Princeton University Press. The general theory of Euler systems and how they bound Selmer groups, with the cyclotomic units, Stickelberger elements and Heegner points as examples.

## Chapters in the plan

1 $\mathbb{Z}_p$-extensions; 2 The Iwasawa algebra and its modules; 3 Iwasawa's growth formula for class numbers; 4 The Kubota-Leopoldt p-adic L-function; 5 The main conjecture; 6 The proof of Mazur and Wiles, in outline; 7 Euler systems (Kolyvagin, Rubin); 8 Iwasawa theory of elliptic curves; 9 The Ferrero-Washington theorem; 10 The main conjecture for elliptic curves (Kato; Skinner and Urban).

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Euler Systems](https://doi.org/10.1515/9781400865208) - Karl Rubin, 2000, book, Princeton University Press. The general theory of Euler systems and how they bound Selmer groups, with the cyclotomic units, Stickelberger elements and Heegner points as examples.
- [Cyclotomic Fields and Zeta Values](https://doi.org/10.1007/978-3-540-33069-1) - John Coates and R. Sujatha, 2006, book, Springer. A short text that proves the main conjecture for the cyclotomic field of p-th roots of unity, with the Euler system of cyclotomic units.
- [Class fields of abelian extensions of Q](https://doi.org/10.1007/BF01388599) - B. Mazur and A. Wiles, 1984, article, Inventiones Mathematicae. The proof of the main conjecture of Iwasawa theory for Q, the milestone of the volume, by the geometry of modular curves.
- [The Iwasawa Main Conjectures for GL2](https://doi.org/10.1007/s00222-013-0448-1) - Christopher Skinner and Eric Urban, 2014, article, Inventiones Mathematicae. Proves the main conjecture for modular forms of good ordinary reduction through Eisenstein congruences on the unitary group U(2,2).
- [On the Gross-Stark conjecture](https://doi.org/10.4007/annals.2018.188.3.3) - Samit Dasgupta, Mahesh Kakde and others, 2018, article, Annals of Mathematics. Proves the Gross-Stark conjecture on the leading term of p-adic L-functions of totally real fields at s = 0.

## Sources in the plan

Washington, Introduction to Cyclotomic Fields (1997); Coates and Sujatha, Cyclotomic Fields and Zeta Values (2006); Rubin, Euler Systems (2000).

### Recent research in the plan

The Iwasawa main conjecture for $\mathrm{GL}_2$ (Skinner and Urban, 2014); Euler systems for Rankin-Selberg convolutions (Kings, Loeffler and Zerbes, 2017) and for $\mathrm{GSp}_4$ (Loeffler and Zerbes), with new cases of the Birch and Swinnerton-Dyer conjecture for abelian surfaces; the Gross-Stark conjecture (Dasgupta, Kakde and Ventullo, 2018); Bhargava, Skinner and Zhang's use of the main conjecture to prove BSD for a positive proportion of curves (2014); the vanishing of the $\mu$-invariant for elliptic curves, open.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support: `Mathlib/NumberTheory/Cyclotomic`, `Mathlib/NumberTheory/Padics`, `Mathlib/RingTheory/PowerSeries`.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
