# N52 Harmonic Measure and Rectifiability

This page in Vietnamese: [Tiếng Việt](../vi/volumes/N52-harmonic-measure-rectifiability.md).

[Awesome Math 3.0](../README.md) / [Analysis](../shelves/N-analysis.md) / N52

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [N20 Geometric Measure Theory](../volumes/N20-geometric-measure-theory.md), [N29 Geometric Function Theory](../volumes/N29-geometric-function-theory.md).

## Why read it

Which sets support the harmonic measure of a domain, and which sets are removable for bounded analytic functions? Both questions turn out to depend on rectifiability. The theory of singular integrals on rough sets, built by David and Semmes, answered Painlevé's problem and characterized when harmonic measure sees surface measure.

**Milestone.** Tolsa's theorem (Acta Mathematica, 2003): analytic capacity is semiadditive and comparable to a capacity defined by Menger curvature, which solves Painlevé's problem.

## Start here

The books that most chapters of this volume cite.

- [Analytic Capacity, the Cauchy Transform, and Non-homogeneous Calderón-Zygmund Theory](https://doi.org/10.1007/978-3-319-00596-6) - Xavier Tolsa, 2014, book, Birkhäuser. Gives the solution of the Painlevé problem, with curvature of measures, the T(b) theorem for non-doubling measures and the semiadditivity of analytic capacity.
- [Harmonic Measure](https://doi.org/10.1017/CBO9780511546617) - John B. Garnett and Donald E. Marshall, 2005, book, Cambridge University Press. A graduate text on harmonic measure in plane domains, with extremal distance, the theorems of Makarov and Jones and Wolff, and many exercises.

## Chapters in the plan

1 Harmonic measure in the plane and Makarov's theorem; 2 The dimension of harmonic measure; 3 Uniform rectifiability; 4 Singular integrals on rectifiable sets; 5 Analytic capacity and Painlevé's problem; 6 Menger curvature and Tolsa's theorem; 7 Jones's traveling salesman theorem; 8 The Riesz transform and rectifiability; 9 Rectifiability of harmonic measure; 10 Elliptic measure and A_∞; 11 The Dirichlet problem in rough domains; 12 The David-Semmes problem in higher codimension.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Harmonic Measure](https://doi.org/10.1017/CBO9780511546617) - John B. Garnett and Donald E. Marshall, 2005, book, Cambridge University Press. A graduate text on harmonic measure in plane domains, with extremal distance, the theorems of Makarov and Jones and Wolff, and many exercises.
- [Analytic Capacity, the Cauchy Transform, and Non-homogeneous Calderón-Zygmund Theory](https://doi.org/10.1007/978-3-319-00596-6) - Xavier Tolsa, 2014, book, Birkhäuser. Gives the solution of the Painlevé problem, with curvature of measures, the T(b) theorem for non-doubling measures and the semiadditivity of analytic capacity.
- [On the uniform rectifiability of AD-regular measures with bounded Riesz transform operator: the case of codimension 1](https://arxiv.org/abs/1212.5229) - Fedor Nazarov, Xavier Tolsa and others, 2014, article (free), Acta Mathematica. [doi](https://doi.org/10.1007/s11511-014-0120-7). Proves that an AD-regular measure of codimension 1 with a bounded Riesz transform is uniformly rectifiable, the codimension 1 case of the David-Semmes problem.
- [Rectifiability of harmonic measure](https://arxiv.org/abs/1509.06294) - Jonas Azzam, Steve Hofmann and others, 2016, article (free), Geometric and Functional Analysis. [doi](https://doi.org/10.1007/s00039-016-0371-x). Proves that harmonic measure is rectifiable on any boundary set where it is absolutely continuous with respect to Hausdorff measure, in all dimensions.

## Sources in the plan

Garnett and Marshall, *Harmonic Measure* (2005); David and Semmes, *Analysis of and on Uniformly Rectifiable Sets* (1993); Tolsa, *Analytic Capacity, the Cauchy Transform, and Non-homogeneous Calderón-Zygmund Theory* (2014); Mattila, *Geometry of Sets and Measures in Euclidean Spaces* (1995).

## People

The people whose works this volume cites most, and the people chosen for it.

- **Xavier Tolsa** - Volumes: [N20](../volumes/N20-geometric-measure-theory.md), [N52](../volumes/N52-harmonic-measure-rectifiability.md). Cited works: 5.
- **Alexander Volberg** - Volumes: [N52](../volumes/N52-harmonic-measure-rectifiability.md). Cited works: 2.

### Recent research in the plan

Hofmann and Martell (2014): uniform rectifiability and harmonic measure. Nazarov, Tolsa and Volberg (Acta Mathematica, 2014): boundedness of the Riesz transform implies rectifiability in codimension 1. Azzam, Hofmann, Martell, Mayboroda, Mourgoglou, Tolsa and Volberg (GAFA, 2016): rectifiability of harmonic measure. Azzam, Hofmann, Martell, Mourgoglou and Tolsa (Inventiones, 2020): a geometric characterization of the domains where harmonic measure satisfies A_∞. Hofmann, Martell, Mayboroda, Toro and Zhao: the converse to the Dahlberg-Kenig-Pipher theorem for elliptic measure. As of December 2026 no refereed proof is known for the David-Semmes problem in higher codimension; a preprint of OpenAI of September 2026 claims a positive answer for the Riesz transform.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/MeasureTheory/Measure/Hausdorff.lean`; little support for rectifiability and harmonic measure.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
