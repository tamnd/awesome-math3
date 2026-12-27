# C36 Mathematics of Evolution

[Awesome Math 3.0](../README.md) / [Computation and applications](../shelves/C-computation-and-applications.md) / C36

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [C23 Mathematical Biology](../volumes/C23-mathematical-biology.md), [P6 Stochastic Calculus](../volumes/P6-stochastic-calculus.md).

## Why read it

Evolution is a random process acting on populations, and its mathematics joins Markov chains, diffusions, coalescents and PDEs. This volume treats the models of population genetics, the genealogies they produce, evolution in space, and the algebra of phylogenetic trees.

**Milestone.** The universality of Kingman's coalescent for many population models, and the classification of exchangeable coalescents with multiple mergers (Pitman 1999; Sagitov 1999).

## Chapters in the plan

1 Darwin and Mendel in mathematical form; 2 The Wright-Fisher and Moran models; 3 Diffusion limits and Kimura's formulas; 4 Kingman's coalescent; 5 Λ-coalescents; 6 Selection and the ancestral selection graph; 7 Evolution in space: stepping stones and the spatial Λ-Fleming-Viot process; 8 Travelling waves and rapidly adapting populations; 9 Replicator equations and adaptive dynamics; 10 Evolution on graphs; 11 Phylogenetics and algebraic statistics; 12 Open problems.

## Sources in the plan

Etheridge, *Some Mathematical Models from Population Genetics* (2011); Durrett, *Probability Models for DNA Sequence Evolution* (2nd edition, 2008); Berestycki, *Recent Progress in Coalescent Theory* (2009); Hofbauer and Sigmund, *Evolutionary Games and Population Dynamics* (1998).

### Recent research in the plan

Barton, Etheridge and Véber (2010) introduced the spatial Λ-Fleming-Viot process. Berestycki, Berestycki and Schweinsberg (2013) proved that the genealogy of branching Brownian motion with absorption is the Bolthausen-Sznitman coalescent. Schweinsberg proved similar results for rapidly adapting populations. Galanis, Göbel, Goldberg, Lapinskas and Richerby (2017) built strong amplifiers of selection on graphs. Friedland and Gross (2012) and Bates and Oeding (2011) proved the set-theoretic salmon conjecture on phylogenetic invariants. Champagnat (2006) derived the canonical equation of adaptive dynamics from individual-based models.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Probability/Kernel`; little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
