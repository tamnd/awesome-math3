# D18 Random Graphs

[Awesome Math 3.0](../README.md) / [Discrete mathematics](../shelves/D-discrete-mathematics.md) / D18

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [D7 Extremal Combinatorics](../volumes/D7-extremal-combinatorics.md), [P4 Stochastic Processes](../volumes/P4-stochastic-processes.md).

## Why read it

A random graph is the simplest model of a large network, and it shows sharp phase transitions: a giant component, connectivity and Hamilton cycles all appear suddenly. This volume takes you from the classical thresholds to the questions of statistics and computing on random structures: when can you find hidden communities, and when does a random formula stop being satisfiable?

**Milestone.** The Kesten-Stigum threshold for the stochastic block model with two communities (Mossel, Neeman and Sly; Massoulié): the communities can be detected better than chance if and only if (a - b)^2 > 2(a + b).

## Chapters in the plan

1 G(n, p), G(n, m) and thresholds revisited; 2 Small subgraphs and Poisson approximation; 3 The giant component and branching processes; 4 Connectivity, hitting times and perfect matchings; 5 Hamilton cycles and Pósa rotations; 6 Spread measures and spanning structures at the expectation threshold; 7 The chromatic number of G(n, 1/2): concentration and non-concentration; 8 Random regular graphs and the configuration model; 9 Sharp thresholds and random k-SAT; 10 The cavity method and the satisfiability threshold for large k; 11 Belief propagation on trees and the reconstruction problem; 12 The stochastic block model and the Kesten-Stigum threshold.

## Sources in the plan

Janson, Łuczak and Ruciński, Random Graphs (2000); Frieze and Karoński, Introduction to Random Graphs (2016); Abbe, Community detection and stochastic block models (Found. Trends Commun. Inf. Theory, 2018).

### Recent research in the plan

Frankston, Kahn, Narayanan and Park (2021) proved the fractional expectation threshold conjecture, and Park and Pham (2022) proved the Kahn-Kalai conjecture and Talagrand's selector process conjecture. Ding, Sly and Sun (2015) determined the satisfiability threshold of random k-SAT for large k. Heckel (2021) proved that, for some n, the chromatic number of G(n, 1/2) is not concentrated on fewer than n^(1/4 - epsilon) values, and Heckel and Riordan raised this to n^(1/2 - epsilon). The detection threshold of the stochastic block model was settled between 2014 and 2018 by Mossel, Neeman and Sly and by Massoulié, and the case of more communities led to computational and statistical gaps. Bordenave (2020) gave a new proof of Friedman's theorem that random regular graphs are almost Ramanujan.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Probability/Combinatorics/BinomialRandomGraph` (the definition only); little support beyond it.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
