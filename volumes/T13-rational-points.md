# T13 Rational Points

This page in Vietnamese: [Tiếng Việt](../vi/volumes/T13-rational-points.md).

[Awesome Math 3.0](../README.md) / [Number theory](../shelves/T-number-theory.md) / T13

Research. Status: planned. Size: 450 pages.

## Before and after

Read first: [T10 Abelian Varieties](../volumes/T10-abelian-varieties.md), [T12 Galois Representations](../volumes/T12-galois-representations.md).

## Why read it

A curve of genus at least 2 has finitely many rational points: Faltings proved it in 1983. But how do you find them all, and why does the local-global principle fail? This volume gives the theory of heights, Faltings's theorem and its new proof by Lawrence and Venkatesh, and the methods that now find all rational points on curves that resisted for decades.

**Milestone.** Faltings's theorem (1983): a curve of genus at least 2 over a number field has only finitely many rational points.

## Start here

The books that most chapters of this volume cite.

- [Rational Points on Varieties](https://doi.org/10.1090/gsm/186) - Bjorn Poonen, 2017, book, American Mathematical Society. Rational points from the side of schemes, with descent, the Brauer-Manin obstruction and its limits, and the arithmetic of surfaces.
- [Diophantine Geometry: An Introduction](https://doi.org/10.1007/978-1-4612-1210-2) - Marc Hindry and Joseph H. Silverman, 2000, book, Springer. A graduate text that proves the Mordell-Weil theorem, Roth's theorem, Siegel's theorem on integral points and Faltings's theorem in the form of Vojta.

## Chapters in the plan

1 Heights on projective space and Northcott's theorem; 2 The Néron-Tate height; 3 The Mordell-Weil theorem for abelian varieties; 4 Néron models; 5 Faltings's theorem: the structure of the proof; 6 The Lawrence-Venkatesh proof of Mordell's conjecture; 7 The Chabauty-Coleman method; 8 Nonabelian and quadratic Chabauty; 9 The Birch and Swinnerton-Dyer conjecture and its known cases; 10 The local-global principle and the Brauer-Manin obstruction; 11 Integral points and Siegel's theorem; 12 The Tate conjecture and a first look at Arakelov theory.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Diophantine Geometry: An Introduction](https://doi.org/10.1007/978-1-4612-1210-2) - Marc Hindry and Joseph H. Silverman, 2000, book, Springer. A graduate text that proves the Mordell-Weil theorem, Roth's theorem, Siegel's theorem on integral points and Faltings's theorem in the form of Vojta.
- [Rational Points on Varieties](https://doi.org/10.1090/gsm/186) - Bjorn Poonen, 2017, book, American Mathematical Society. Rational points from the side of schemes, with descent, the Brauer-Manin obstruction and its limits, and the arithmetic of surfaces.
- [Endlichkeitssätze für abelsche Varietäten über Zahlkörpern](https://doi.org/10.1007/BF01388432) - Gerd Faltings, 1983, article, Inventiones Mathematicae. In German. The proof of the Mordell conjecture, the milestone of the volume, together with the Tate conjecture and the Shafarevich conjecture for abelian varieties.
- [Explicit Chabauty-Kim for the split Cartan modular curve of level 13](https://doi.org/10.4007/annals.2019.189.3.6) - Jennifer Balakrishnan, Netan Dogra and others, 2019, article, Annals of Mathematics. Finds all rational points on the cursed curve X_s(13) by the quadratic Chabauty method.
- [Diophantine problems and p-adic period mappings](https://doi.org/10.1007/s00222-020-00966-7) - Brian Lawrence and Akshay Venkatesh, 2020, article, Inventiones Mathematicae. A second proof of the Mordell conjecture through the variation of p-adic Galois representations in families.
- [Uniformity in Mordell-Lang for curves](https://doi.org/10.4007/annals.2021.194.1.4) - Vesselin Dimitrov, Ziyang Gao and others, 2021, article, Annals of Mathematics. Bounds the number of rational points of a curve of genus at least 2 by a constant that depends on the genus and the Mordell-Weil rank.

## Sources in the plan

Hindry and Silverman, Diophantine Geometry: An Introduction (2000); Bombieri and Gubler, Heights in Diophantine Geometry (2006); Poonen, Rational Points on Varieties (2017).

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [Uniformity in Mordell-Lang for curves](https://doi.org/10.4007/annals.2021.194.1.4) - Vesselin Dimitrov, Ziyang Gao and others, 2021, article, Annals of Mathematics. Bounds the number of rational points of a curve of genus at least 2 by a constant that depends on the genus and the Mordell-Weil rank.
- [Diophantine problems and p-adic period mappings](https://doi.org/10.1007/s00222-020-00966-7) - Brian Lawrence and Akshay Venkatesh, 2020, article, Inventiones Mathematicae. A second proof of the Mordell conjecture through the variation of p-adic Galois representations in families.

### Recent research in the plan

A new proof of Mordell's conjecture by p-adic period maps (Lawrence and Venkatesh, 2020); quadratic Chabauty and the rational points of the cursed curve $X_s(13)$ (Balakrishnan, Dogra, Müller, Tuitman and Vonk, 2019); uniform bounds on the number of rational points (Dimitrov, Gao and Habegger, 2021; Kühne, 2021) (T21); the insufficiency of the Brauer-Manin obstruction for étale covers (Poonen, 2010); the fibration method for rational points (Harpaz and Wittenberg, 2016); Smith's proof of Goldfeld's conjecture for the congruent number family.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support: `Mathlib/NumberTheory/Height`, `Mathlib/AlgebraicGeometry/EllipticCurve`.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
