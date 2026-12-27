# N36 Restriction, Kakeya and Decoupling

This page in Vietnamese: [Tiếng Việt](../vi/volumes/N36-restriction-kakeya-decoupling.md).

[Awesome Math 3.0](../README.md) / [Analysis](../shelves/N-analysis.md) / N36

Research. Status: planned. Size: 450 pages.

## Before and after

Read first: [N13 Harmonic Analysis](../volumes/N13-harmonic-analysis.md).

## Why read it

How large is a set that contains a unit segment in every direction? How do the Fourier coefficients of a function on a curved surface add up? These questions turned out to control estimates for PDE and counts in number theory. Since 2010, polynomial methods and decoupling have solved old problems, and in 2025 Wang and Zahl proved the Kakeya conjecture in ℝ^3.

**Milestone.** The l^2 decoupling theorem of Bourgain and Demeter (Annals of Mathematics, 2015), with its use by Bourgain, Demeter and Guth (Annals of Mathematics, 2016) to prove the main conjecture of Vinogradov's mean value theorem.

## Start here

The books that most chapters of this volume cite.

- [Polynomial Methods in Combinatorics](https://doi.org/10.1090/ulect/064) - Larry Guth, 2016, book, American Mathematical Society. Teaches the polynomial method from the finite field Kakeya problem to polynomial partitioning and the distinct distances problem, with exercises.

## Chapters in the plan

1 The restriction problem and the Stein-Tomas theorem; 2 Kakeya sets: Besicovitch's construction and Wolff's hairbrush; 3 Kakeya over finite fields and the polynomial method; 4 Polynomial partitioning and the Guth-Katz theorem; 5 Bilinear and multilinear restriction; 6 Multilinear Kakeya and the Bourgain-Guth method; 7 Decoupling for the paraboloid and the cone; 8 Vinogradov's mean value theorem; 9 Polynomial partitioning for restriction; 10 Local smoothing for the wave equation; 11 Falconer's distance problem; 12 Furstenberg sets and projection theorems; 13 The Kakeya conjecture in ℝ^3.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Polynomial Methods in Combinatorics](https://doi.org/10.1090/ulect/064) - Larry Guth, 2016, book, American Mathematical Society. Teaches the polynomial method from the finite field Kakeya problem to polynomial partitioning and the distinct distances problem, with exercises.
- [On the Erdős distinct distances problem in the plane](https://arxiv.org/abs/1011.4105) - Larry Guth and Nets Hawk Katz, 2015, article (free), Annals of Mathematics. [doi](https://doi.org/10.4007/annals.2015.181.1.2). Proves that N points in the plane give at least cN/log N distinct distances, with polynomial partitioning and a count of lines in three dimensions.
- [Sharp L^2 estimates of the Schrödinger maximal function in higher dimensions](https://arxiv.org/abs/1805.02775) - Xiumin Du and Ruixiang Zhang, 2019, article (free), Annals of Mathematics. [doi](https://doi.org/10.4007/annals.2019.189.3.4). Finds the sharp Sobolev exponent for pointwise convergence of solutions of the Schrödinger equation in all dimensions, with broad-narrow analysis and multilinear refined Strichartz estimates.
- [A sharp square function estimate for the cone in R^3](https://arxiv.org/abs/1909.10693) - Larry Guth, Hong Wang and others, 2020, article (free), Annals of Mathematics. [doi](https://doi.org/10.4007/annals.2020.192.2.6). Proves the sharp square function estimate for the cone in three dimensions and gets from it the local smoothing conjecture for the wave equation in 2+1 dimensions.

## Sources in the plan

Demeter, *Fourier Restriction, Decoupling, and Applications* (2020); Guth, *Polynomial Methods in Combinatorics* (2016); Mattila, *Fourier Analysis and Hausdorff Dimension* (2015); Stein, *Harmonic Analysis* (1993).

## People

The people whose works this volume cites most, and the people chosen for it.

- **Larry Guth** - Volumes: [N13](../volumes/N13-harmonic-analysis.md), [N20](../volumes/N20-geometric-measure-theory.md), [N36](../volumes/N36-restriction-kakeya-decoupling.md), [D23](../volumes/D23-polynomial-method.md). Cited works: 6.
- **Ruixiang Zhang** - Volumes: [N36](../volumes/N36-restriction-kakeya-decoupling.md). Cited works: 2.

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [A sharp square function estimate for the cone in R^3](https://arxiv.org/abs/1909.10693) - Larry Guth, Hong Wang and others, 2020, article (free), Annals of Mathematics. [doi](https://doi.org/10.4007/annals.2020.192.2.6). Proves the sharp square function estimate for the cone in three dimensions and gets from it the local smoothing conjecture for the wave equation in 2+1 dimensions.

### Recent research in the plan

Dvir (2009): the Kakeya conjecture over finite fields. Guth and Katz (Annals of Mathematics, 2015): the Erdős distinct distances problem in the plane. Bourgain and Demeter (2015): l^2 decoupling. Bourgain, Demeter and Guth (2016): Vinogradov's mean value theorem. Guth (2016, 2018): restriction estimates by polynomial partitioning. Du and Zhang (Annals of Mathematics, 2019): sharp L^2 estimates for the Schrödinger maximal function. Guth, Wang and Zhang (Annals of Mathematics, 2020): the sharp local smoothing conjecture in 2+1 dimensions. Guth, Iosevich, Ou and Wang (2020): Falconer's problem in the plane. Ren and Wang (2023): the Furstenberg set conjecture in the plane. Wang and Zahl (2025): the Kakeya set conjecture in ℝ^3. As of December 2026 no refereed proof is known of the restriction and Bochner-Riesz conjectures in dimensions 3 and higher, or of the Kakeya set conjecture in dimensions 4 and higher. A preprint of OpenAI, dated October 25, 2026, claims proofs from local smoothing for the wave equation (`openai2026aj`). For restriction it leaves out the end line. It is not refereed, and no plan here uses it.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Topology/MetricSpace/HausdorffDimension.lean`; little support for restriction and Kakeya.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
