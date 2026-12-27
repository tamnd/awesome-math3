# P14 Mixing Times

[Awesome Math 3.0](../README.md) / [Probability and statistics](../shelves/P-probability-and-statistics.md) / P14

Research. Status: planned. Size: 350 pages.

## Before and after

Read first: [P4 Stochastic Processes](../volumes/P4-stochastic-processes.md), [D3 Graph Theory](../volumes/D3-graph-theory.md).

## Why read it

How many shuffles mix a deck of cards? How long must a sampler run before its output is close to the target law? This volume gives the methods that answer such questions, and it ends with the cutoff phenomenon: many chains go from unmixed to mixed in a window much shorter than the mixing time.

**Milestone.** Cutoff for the random walk on random regular graphs (Lubetzky and Sly, 2010), after cutoff for the riffle shuffle at (3/2) log_2 n shuffles (Bayer and Diaconis, 1992).

## Chapters in the plan

1 Total variation, coupling and strong stationary times; 2 Spectral gap and relaxation time; 3 Conductance and bottlenecks; 4 Comparison of Dirichlet forms; 5 Log-Sobolev and modified log-Sobolev inequalities; 6 Glauber dynamics for the Ising model at high temperature; 7 Path coupling and colourings; 8 Spectral independence and local-to-global arguments; 9 Lower bounds: Wilson's method; 10 Cutoff for the hypercube and the riffle shuffle; 11 Cutoff on random regular graphs.

## Sources in the plan

Levin and Peres, Markov Chains and Mixing Times (2nd ed., 2017); Aldous and Fill, Reversible Markov Chains and Random Walks on Graphs (book draft, 2002); Montenegro and Tetali, Mathematical aspects of mixing times in Markov chains (Found. Trends Theor. Comput. Sci., 2006).

### Recent research in the plan

Lubetzky and Sly proved cutoff on random regular graphs (2010) and for the Ising model on the lattice at high temperature (2013). Anari, Liu and Oveis Gharan (2020) introduced spectral independence, and Chen, Liu and Vigoda (2021) proved optimal mixing of Glauber dynamics up to the uniqueness threshold. Salez proved cutoff for non-negatively curved Markov chains (2024). Whether Glauber dynamics for proper q-colourings mixes fast for all q at least Delta + 2 is open. Carlson and Vigoda (preprint, 2024) proved it for q at least 1.809 Delta when Delta is at least 125, below the older bound 11 Delta / 6.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Probability/Kernel/Irreducible.lean`; mixing times have little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
