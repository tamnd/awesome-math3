# N21 Optimal Transport

This page in Vietnamese: [Tiếng Việt](../vi/volumes/N21-optimal-transport.md).

[Awesome Math 3.0](../README.md) / [Analysis](../shelves/N-analysis.md) / N21

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [N17 Calculus of Variations](../volumes/N17-calculus-of-variations.md), [P3 Probability Theory](../volumes/P3-probability-theory.md), [G8 Riemannian Geometry](../volumes/G8-riemannian-geometry.md).

Read next: [N35 Mean Field Games](../volumes/N35-mean-field-games.md), [G41 Comparison Geometry](../volumes/G41-comparison-geometry.md), [C35 Model Uncertainty and Rough Volatility](../volumes/C35-model-uncertainty-and-rough-volatility.md).

## Why read it

How do you move a pile of sand into a hole of the same volume at least cost? The answer gives a distance between probability measures, and with it a calculus on the space of measures. Optimal transport now proves sharp inequalities, defines Ricci curvature on metric spaces, and gives algorithms in statistics and machine learning.

**Milestone.** Brenier's theorem on the existence and uniqueness of optimal maps for quadratic cost, with the theorem of Jordan, Kinderlehrer and Otto that the Fokker-Planck equation is the gradient flow of the entropy in the Wasserstein space.

## Start here

The books that most chapters of this volume cite.

- [Optimal Transport for Applied Mathematicians: Calculus of Variations, PDEs, and Modeling](https://doi.org/10.1007/978-3-319-20828-2) - Filippo Santambrogio, 2015, book, Birkhäuser. Treats the Monge and Kantorovich problems, the one-dimensional case, Wasserstein distances, numerical methods and gradient flows in the Wasserstein space, with exercises.
- [Optimal Transport: Old and New](https://doi.org/10.1007/978-3-540-71050-9) - Cédric Villani, 2009, book, Springer. A long reference text on optimal transport, from existence and regularity of optimal maps to transport on Riemannian manifolds and the synthetic treatment of Ricci curvature bounds.
- [Gradient Flows in Metric Spaces and in the Space of Probability Measures](https://doi.org/10.1007/978-3-7643-8722-8) - Luigi Ambrosio, Nicola Gigli and others, 2008, book, Birkhäuser. Builds gradient flows in metric spaces by minimizing movements and applies the theory to the Wasserstein space, where the heat and Fokker-Planck equations become gradient flows of entropy.
- [Topics in Optimal Transportation](https://doi.org/10.1090/gsm/058) - Cédric Villani, 2003, book, American Mathematical Society. A first graduate text on the Monge and Kantorovich problems, Kantorovich duality, the theorem of Brenier, displacement convexity and the uses of transport in functional inequalities.

## Chapters in the plan

1 The problems of Monge and Kantorovich; 2 Kantorovich duality; 3 Brenier's theorem and the Monge-Ampère equation; 4 Wasserstein spaces; 5 Displacement convexity; 6 Gradient flows in Wasserstein space and the JKO scheme; 7 Functional inequalities: Brunn-Minkowski, isoperimetric, log-Sobolev and Talagrand; 8 Regularity of optimal maps: Caffarelli's theory; 9 The Ma-Trudinger-Wang condition; 10 Ricci curvature lower bounds by transport: Lott, Sturm and Villani; 11 Entropic regularization and the Sinkhorn algorithm; 12 Computational optimal transport and applications.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Topics in Optimal Transportation](https://doi.org/10.1090/gsm/058) - Cédric Villani, 2003, book, American Mathematical Society. A first graduate text on the Monge and Kantorovich problems, Kantorovich duality, the theorem of Brenier, displacement convexity and the uses of transport in functional inequalities.
- [Gradient Flows in Metric Spaces and in the Space of Probability Measures](https://doi.org/10.1007/978-3-7643-8722-8) - Luigi Ambrosio, Nicola Gigli and others, 2008, book, Birkhäuser. Builds gradient flows in metric spaces by minimizing movements and applies the theory to the Wasserstein space, where the heat and Fokker-Planck equations become gradient flows of entropy.
- [Optimal Transport: Old and New](https://doi.org/10.1007/978-3-540-71050-9) - Cédric Villani, 2009, book, Springer. A long reference text on optimal transport, from existence and regularity of optimal maps to transport on Riemannian manifolds and the synthetic treatment of Ricci curvature bounds.
- [Optimal Transport for Applied Mathematicians: Calculus of Variations, PDEs, and Modeling](https://doi.org/10.1007/978-3-319-20828-2) - Filippo Santambrogio, 2015, book, Birkhäuser. Treats the Monge and Kantorovich problems, the one-dimensional case, Wasserstein distances, numerical methods and gradient flows in the Wasserstein space, with exercises.
- [Computational Optimal Transport with Applications to Data Sciences](https://arxiv.org/abs/1803.00567) - Gabriel Peyré and Marco Cuturi, 2019, article (free), Foundations and Trends in Machine Learning. [doi](https://doi.org/10.1561/2200000073). A free survey of the numerical methods of optimal transport, with linear programming, entropic regularization and the Sinkhorn algorithm, and their uses in data science.

## Sources in the plan

Villani, *Topics in Optimal Transportation* (2003) and *Optimal Transport: Old and New* (2009); Santambrogio, *Optimal Transport for Applied Mathematicians* (2015); Ambrosio, Gigli and Savaré, *Gradient Flows in Metric Spaces and in the Space of Probability Measures* (2nd edition, 2008); Peyré and Cuturi, *Computational Optimal Transport* (2019).

## People

The people whose works this volume cites most, and the people chosen for it.

- **Cédric Villani** - Volumes: [N21](../volumes/N21-optimal-transport.md), [N31](../volumes/N31-kinetic-theory.md), [P8](../volumes/P8-high-dimensional-probability.md). Cited works: 4.

### Recent research in the plan

Figalli, Maggi and Pratelli (Inventiones, 2010): a sharp quantitative Wulff inequality by transport. De Philippis and Figalli (Inventiones, 2013): W^{2,1} regularity for the Monge-Ampère equation. Ambrosio, Gigli and Savaré (Duke, 2014): metric measure spaces with Riemannian Ricci curvature bounded from below. Erbar, Kuwada and Sturm (Inventiones, 2015): the entropic curvature-dimension condition and Bochner's inequality. Cavalletti and Mondino (Inventiones, 2017): the sharp Lévy-Gromov isoperimetric inequality on spaces with Ricci curvature bounded below. Cuturi (2013): Sinkhorn distances for fast computation. Mei, Montanari and Nguyen, and Chizat and Bach (2018): training of wide neural networks as a Wasserstein gradient flow.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/MeasureTheory/Measure/LevyProkhorovMetric.lean`, `Mathlib/MeasureTheory/Measure/Prokhorov.lean`; little support for Wasserstein distances and optimal maps.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
