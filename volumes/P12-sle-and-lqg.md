# P12 Schramm-Loewner Evolution and Liouville Quantum Gravity

This page in Vietnamese: [Tiếng Việt](../vi/volumes/P12-sle-and-lqg.md).

[Awesome Math 3.0](../README.md) / [Probability and statistics](../shelves/P-probability-and-statistics.md) / P12

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [P6 Stochastic Calculus](../volumes/P6-stochastic-calculus.md), [P10 Percolation and Lattice Models](../volumes/P10-percolation-and-lattice-models.md).

## Why read it

The scaling limits of critical planar models are random curves and random surfaces with conformal symmetry. Schramm-Loewner evolution describes the curves, and Liouville quantum gravity describes the surfaces. This volume builds both and shows that one random surface, the Brownian map, comes out of two different constructions.

**Milestone.** The equivalence of Liouville quantum gravity with gamma = sqrt(8/3) and the Brownian map (Miller and Sheffield, 2020 and 2021), with the LQG metric of Gwynne and Miller for all gamma in (0, 2).

## Start here

The books that most chapters of this volume cite.

- [Gaussian Free Field and Liouville Quantum Gravity](https://arxiv.org/abs/2404.16642) - Nathanaël Berestycki and Ellen Powell, 2025, book (free), Cambridge University Press. [doi](https://doi.org/10.1017/9781009405492). A graduate text, with a free preprint, that builds the Gaussian free field, Gaussian multiplicative chaos and the Liouville measure, and then explains the KPZ relation, quantum surfaces and the link to SLE.
- [Conformally Invariant Processes in the Plane](https://doi.org/10.1090/surv/114) - Gregory F. Lawler, 2005, book, American Mathematical Society. A graduate text that builds the Schramm Loewner evolution from Loewner chains and complex Brownian motion, and proves its locality and restriction properties and the link to intersection exponents.

## Chapters in the plan

1 Conformal maps and the Loewner equation; 2 SLE_kappa: definition and phases; 3 Locality and restriction; 4 SLE_6 and the interfaces of percolation; 5 Loop-erased random walk, uniform spanning trees and SLE_2 and SLE_8; 6 The Gaussian free field; 7 Level lines of the free field and imaginary geometry; 8 Liouville quantum gravity measures; 9 Random planar maps and the Brownian map; 10 Mating of trees; 11 The LQG metric; 12 LQG with gamma = sqrt(8/3) is the Brownian map.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Gaussian Free Field and Liouville Quantum Gravity](https://arxiv.org/abs/2404.16642) - Nathanaël Berestycki and Ellen Powell, 2025, book (free), Cambridge University Press. [doi](https://doi.org/10.1017/9781009405492). A graduate text, with a free preprint, that builds the Gaussian free field, Gaussian multiplicative chaos and the Liouville measure, and then explains the KPZ relation, quantum surfaces and the link to SLE.
- [Conformally Invariant Processes in the Plane](https://doi.org/10.1090/surv/114) - Gregory F. Lawler, 2005, book, American Mathematical Society. A graduate text that builds the Schramm Loewner evolution from Loewner chains and complex Brownian motion, and proves its locality and restriction properties and the link to intersection exponents.
- [Scaling limits of random trees and planar maps](https://arxiv.org/abs/1101.4856) - Jean-François Le Gall and Grégory Miermont, 2012, chapter (free). Lecture notes that go from discrete trees and the Brownian continuum random tree to the bijections for planar quadrangulations and the proof that random planar maps converge to the Brownian map.

## Sources in the plan

Lawler, Conformally Invariant Processes in the Plane (2005); Berestycki and Powell, Gaussian Free Field and Liouville Quantum Gravity (2025); Le Gall and Miermont, Scaling limits of random trees and planar maps (Clay Math. Proc., 2012).

### Recent research in the plan

Le Gall (2013) and Miermont (2013) proved that random quadrangulations converge to the Brownian map. Duplantier, Miller and Sheffield (2021) built the mating of trees bijection. Kupiainen, Rhodes and Vargas (2020) proved the DOZZ formula for Liouville conformal field theory, and Guillarmou, Kupiainen, Rhodes and Vargas proved the conformal bootstrap for it. Ding, Dubédat, Dunlap and Falconet (2020) proved tightness of Liouville first passage percolation, and Gwynne and Miller (2021) proved existence and uniqueness of the LQG metric. As of December 2026 no refereed proof is known that most natural random planar map models converge to LQG under conformal embedding. Preprints of OpenAI of September 2026 claim it for critical Fortuin-Kasteleyn maps with q at most 4.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
