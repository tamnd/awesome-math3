# P14 Mixing Times

This page in Vietnamese: [Tiếng Việt](../vi/volumes/P14-mixing-times.md).

[Awesome Math 3.0](../README.md) / [Probability and statistics](../shelves/P-probability-and-statistics.md) / P14

Research. Status: planned. Size: 350 pages.

## Before and after

Read first: [P4 Stochastic Processes](../volumes/P4-stochastic-processes.md), [D3 Graph Theory](../volumes/D3-graph-theory.md).

## Why read it

How many shuffles mix a deck of cards? How long must a sampler run before its output is close to the target law? This volume gives the methods that answer such questions, and it ends with the cutoff phenomenon: many chains go from unmixed to mixed in a window much shorter than the mixing time.

**Milestone.** Cutoff for the random walk on random regular graphs (Lubetzky and Sly, 2010), after cutoff for the riffle shuffle at (3/2) log_2 n shuffles (Bayer and Diaconis, 1992).

## Start here

The books that most chapters of this volume cite.

- [Reversible Markov Chains and Random Walks on Graphs](https://www.stat.berkeley.edu/~aldous/RWG/book.html) - David Aldous and James Allen Fill, 2002, book (free). A free draft book on reversible Markov chains and random walks on graphs, with hitting times, electrical networks, cover times, mixing times and many worked examples on special graphs.

## Chapters in the plan

1 Total variation, coupling and strong stationary times; 2 Spectral gap and relaxation time; 3 Conductance and bottlenecks; 4 Comparison of Dirichlet forms; 5 Log-Sobolev and modified log-Sobolev inequalities; 6 Glauber dynamics for the Ising model at high temperature; 7 Path coupling and colourings; 8 Spectral independence and local-to-global arguments; 9 Lower bounds: Wilson's method; 10 Cutoff for the hypercube and the riffle shuffle; 11 Cutoff on random regular graphs.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Reversible Markov Chains and Random Walks on Graphs](https://www.stat.berkeley.edu/~aldous/RWG/book.html) - David Aldous and James Allen Fill, 2002, book (free). A free draft book on reversible Markov chains and random walks on graphs, with hitting times, electrical networks, cover times, mixing times and many worked examples on special graphs.
- [Cutoff phenomena for random walks on random regular graphs](https://arxiv.org/abs/0812.0060) - Eyal Lubetzky and Allan Sly, 2010, article (free), Duke Mathematical Journal. [doi](https://doi.org/10.1215/00127094-2010-029). The paper that proves cutoff for the simple and the nonbacktracking random walk on a random regular graph, and finds the cutoff location and the window of the transition.
- [Spectral independence in high-dimensional expanders and applications to the hardcore model](https://arxiv.org/abs/2001.00303) - Nima Anari, Kuikui Liu and others, 2020, paper (free), Proceedings of the 61st Annual IEEE Symposium on Foundations of Computer Science (FOCS 2020). [doi](https://doi.org/10.1109/focs46700.2020.00125). Introduces spectral independence and proves that Glauber dynamics for the hardcore model mixes in polynomial time for every λ below the uniqueness threshold.
- [Mathematical Aspects of Mixing Times in Markov Chains](https://doi.org/10.1561/0400000003) - Ravi Montenegro and Prasad Tetali, 2006, article, Foundations and Trends in Theoretical Computer Science. A survey of the analytic methods that bound the mixing time of a Markov chain, with spectral gap, conductance, log-Sobolev and Nash inequalities, evolving sets and their use for walks on groups and graphs.

## Sources in the plan

Levin and Peres, Markov Chains and Mixing Times (2nd ed., 2017); Aldous and Fill, Reversible Markov Chains and Random Walks on Graphs (book draft, 2002); Montenegro and Tetali, Mathematical aspects of mixing times in Markov chains (Found. Trends Theor. Comput. Sci., 2006).

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [Spectral independence in high-dimensional expanders and applications to the hardcore model](https://arxiv.org/abs/2001.00303) - Nima Anari, Kuikui Liu and others, 2020, paper (free), Proceedings of the 61st Annual IEEE Symposium on Foundations of Computer Science (FOCS 2020). [doi](https://doi.org/10.1109/focs46700.2020.00125). Introduces spectral independence and proves that Glauber dynamics for the hardcore model mixes in polynomial time for every λ below the uniqueness threshold.

## Recent research in the plan

Lubetzky and Sly proved cutoff on random regular graphs (2010) and for the Ising model on the lattice at high temperature (2013). Anari, Liu and Oveis Gharan (2020) introduced spectral independence, and Chen, Liu and Vigoda (2021) proved optimal mixing of Glauber dynamics up to the uniqueness threshold. Salez proved cutoff for non-negatively curved Markov chains (2024). Whether Glauber dynamics for proper q-colourings mixes fast for all q at least Delta + 2 is open. Carlson and Vigoda (preprint, 2024) proved it for q at least 1.809 Delta when Delta is at least 125, below the older bound 11 Delta / 6.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Probability/Kernel/Irreducible.lean`; mixing times have little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `90b7cc1`, 1 January 2027, release v0.1.98. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
