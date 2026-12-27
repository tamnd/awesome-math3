# N36 Restriction, Kakeya and Decoupling

[Awesome Math 3.0](../README.md) / [Analysis](../shelves/N-analysis.md) / N36

Research. Status: planned. Size: 450 pages.

## Before and after

Read first: [N13 Harmonic Analysis](../volumes/N13-harmonic-analysis.md).

## Why read it

How large is a set that contains a unit segment in every direction? How do the Fourier coefficients of a function on a curved surface add up? These questions turned out to control estimates for PDE and counts in number theory. Since 2010, polynomial methods and decoupling have solved old problems, and in 2025 Wang and Zahl proved the Kakeya conjecture in ℝ^3.

**Milestone.** The l^2 decoupling theorem of Bourgain and Demeter (Annals of Mathematics, 2015), with its use by Bourgain, Demeter and Guth (Annals of Mathematics, 2016) to prove the main conjecture of Vinogradov's mean value theorem.

## Chapters in the plan

1 The restriction problem and the Stein-Tomas theorem; 2 Kakeya sets: Besicovitch's construction and Wolff's hairbrush; 3 Kakeya over finite fields and the polynomial method; 4 Polynomial partitioning and the Guth-Katz theorem; 5 Bilinear and multilinear restriction; 6 Multilinear Kakeya and the Bourgain-Guth method; 7 Decoupling for the paraboloid and the cone; 8 Vinogradov's mean value theorem; 9 Polynomial partitioning for restriction; 10 Local smoothing for the wave equation; 11 Falconer's distance problem; 12 Furstenberg sets and projection theorems; 13 The Kakeya conjecture in ℝ^3.

## Sources in the plan

Demeter, *Fourier Restriction, Decoupling, and Applications* (2020); Guth, *Polynomial Methods in Combinatorics* (2016); Mattila, *Fourier Analysis and Hausdorff Dimension* (2015); Stein, *Harmonic Analysis* (1993).

### Recent research in the plan

Dvir (2009): the Kakeya conjecture over finite fields. Guth and Katz (Annals of Mathematics, 2015): the Erdős distinct distances problem in the plane. Bourgain and Demeter (2015): l^2 decoupling. Bourgain, Demeter and Guth (2016): Vinogradov's mean value theorem. Guth (2016, 2018): restriction estimates by polynomial partitioning. Du and Zhang (Annals of Mathematics, 2019): sharp L^2 estimates for the Schrödinger maximal function. Guth, Wang and Zhang (Annals of Mathematics, 2020): the sharp local smoothing conjecture in 2+1 dimensions. Guth, Iosevich, Ou and Wang (2020): Falconer's problem in the plane. Ren and Wang (2023): the Furstenberg set conjecture in the plane. Wang and Zahl (2025): the Kakeya set conjecture in ℝ^3. As of December 2026 no refereed proof is known of the restriction and Bochner-Riesz conjectures in dimensions 3 and higher, or of the Kakeya set conjecture in dimensions 4 and higher. A preprint of OpenAI, dated October 25, 2026, claims proofs from local smoothing for the wave equation (`openai2026aj`). For restriction it leaves out the end line. It is not refereed, and no plan here uses it.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Topology/MetricSpace/HausdorffDimension.lean`; little support for restriction and Kakeya.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
