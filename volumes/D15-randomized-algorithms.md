# D15 Randomized Algorithms

This page in Vietnamese: [Tiếng Việt](../vi/volumes/D15-randomized-algorithms.md).

[Awesome Math 3.0](../README.md) / [Discrete mathematics](../shelves/D-discrete-mathematics.md) / D15

Graduate. Status: planned. Size: 400 pages.

## Before and after

Read first: [D4 Probabilistic Method](../volumes/D4-probabilistic-method.md), [D12 Algorithms](../volumes/D12-algorithms.md), [P4 Stochastic Processes](../volumes/P4-stochastic-processes.md).

Read next: [D20 Linear Extensions and Order Dimension](../volumes/D20-linear-extensions-and-dimension.md), [D26 Fine-Grained Complexity](../volumes/D26-fine-grained-complexity.md).

## Why read it

Coin flips make many algorithms simpler and faster: hashing, sketching, testing identities, sampling. This volume teaches the probabilistic analysis of such algorithms and leads you to a problem where randomness is the only known road to an efficient answer: approximating the permanent.

**Milestone.** The fully polynomial randomized approximation scheme for the permanent of a nonnegative matrix (Jerrum, Sinclair and Vigoda, 2004), built on the equivalence of approximate counting and sampling and on canonical paths for a Markov chain on matchings.

## Start here

The books that most chapters of this volume cite.

- [Probability and Computing: Randomized Algorithms and Probabilistic Analysis](https://doi.org/10.1017/cbo9780511813603) - Michael Mitzenmacher and Eli Upfal, 2005, book, Cambridge University Press. A first text on probability for computer science, with Chernoff bounds, balls and bins, the probabilistic method, Markov chains, coupling and martingales, with exercises.
- [Counting, Sampling and Integrating: Algorithms and Complexity](https://doi.org/10.1007/978-3-0348-8005-3) - Mark Jerrum, 2003, book, Birkhäuser. Short lectures on approximate counting by Markov chains, with canonical paths, coupling, matchings, the volume of convex bodies and the hardness of counting.
- [Randomized Algorithms](https://doi.org/10.1017/cbo9780511814075) - Rajeev Motwani and Prabhakar Raghavan, 1995, book, Cambridge University Press. A graduate text on randomized algorithms, with game tree evaluation, tail bounds, the probabilistic method, Markov chains, hashing, number theoretic and parallel algorithms.

## Chapters in the plan

1 Las Vegas and Monte Carlo: minimum cuts by contraction; 2 Balls into bins and the power of two choices; 3 Hashing: universal, perfect and cuckoo hashing; 4 Fingerprints and polynomial identity testing; 5 Random walks on graphs: hitting times, cover times and electrical networks; 6 Streaming and sketching; 7 Dimension reduction and nearest neighbour search; 8 The algorithmic local lemma (Moser and Tardos, 2010); 9 Markov chain Monte Carlo: the Metropolis rule and Glauber dynamics, with the coupling and conductance bounds of P4; 10 Approximate counting and its equivalence with sampling; 11 Canonical paths and the matching chain; 12 Approximating the permanent.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Randomized Algorithms](https://doi.org/10.1017/cbo9780511814075) - Rajeev Motwani and Prabhakar Raghavan, 1995, book, Cambridge University Press. A graduate text on randomized algorithms, with game tree evaluation, tail bounds, the probabilistic method, Markov chains, hashing, number theoretic and parallel algorithms.
- [Counting, Sampling and Integrating: Algorithms and Complexity](https://doi.org/10.1007/978-3-0348-8005-3) - Mark Jerrum, 2003, book, Birkhäuser. Short lectures on approximate counting by Markov chains, with canonical paths, coupling, matchings, the volume of convex bodies and the hardness of counting.
- [Probability and Computing: Randomized Algorithms and Probabilistic Analysis](https://doi.org/10.1017/cbo9780511813603) - Michael Mitzenmacher and Eli Upfal, 2005, book, Cambridge University Press. A first text on probability for computer science, with Chernoff bounds, balls and bins, the probabilistic method, Markov chains, coupling and martingales, with exercises.
- [Spectral Independence in High-Dimensional Expanders and Applications to the Hardcore Model](https://arxiv.org/abs/2001.00303) - Nima Anari, Kuikui Liu and others, 2020, paper (free), 2020 IEEE 61st Annual Symposium on Foundations of Computer Science (FOCS). [doi](https://doi.org/10.1109/focs46700.2020.00125). The paper that defines spectral independence and uses local spectral expanders to prove fast mixing of Glauber dynamics for the hardcore model up to the uniqueness threshold.
- [Computational transition at the uniqueness threshold](https://doi.org/10.1109/focs.2010.34) - Allan Sly, 2010, paper, 2010 IEEE 51st Annual Symposium on Foundations of Computer Science. Proves that approximate counting of independent sets in the hardcore model is hard past the uniqueness threshold, unless NP equals RP.
- [Log-concave polynomials II: High-dimensional walks and an FPRAS for counting bases of a matroid](https://doi.org/10.4007/annals.2024.199.1.4) - Nima Anari, Kuikui Liu and others, 2024, article, Annals of Mathematics. Proves that the bases-exchange walk of a matroid mixes fast, with log-concave polynomials, and so gives a randomized approximation scheme for the number of bases.

## Sources in the plan

Motwani and Raghavan, Randomized Algorithms (1995); Mitzenmacher and Upfal, Probability and Computing (2nd ed., 2017); Jerrum, Counting, Sampling and Integrating: Algorithms and Complexity (2003).

## People

The people whose works this volume cites most, and the people chosen for it.

- **Kuikui Liu** - Volumes: [D15](../volumes/D15-randomized-algorithms.md), [P14](../volumes/P14-mixing-times.md). Cited works: 2.
- **Nima Anari** - Volumes: [D15](../volumes/D15-randomized-algorithms.md), [P14](../volumes/P14-mixing-times.md). Cited works: 2.
- **Shayan Oveis Gharan** - Volumes: [D15](../volumes/D15-randomized-algorithms.md), [P14](../volumes/P14-mixing-times.md). Cited works: 2.

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [Log-concave polynomials II: High-dimensional walks and an FPRAS for counting bases of a matroid](https://doi.org/10.4007/annals.2024.199.1.4) - Nima Anari, Kuikui Liu and others, 2024, article, Annals of Mathematics. Proves that the bases-exchange walk of a matroid mixes fast, with log-concave polynomials, and so gives a randomized approximation scheme for the number of bases.
- [Spectral Independence in High-Dimensional Expanders and Applications to the Hardcore Model](https://arxiv.org/abs/2001.00303) - Nima Anari, Kuikui Liu and others, 2020, paper (free), 2020 IEEE 61st Annual Symposium on Foundations of Computer Science (FOCS). [doi](https://doi.org/10.1109/focs46700.2020.00125). The paper that defines spectral independence and uses local spectral expanders to prove fast mixing of Glauber dynamics for the hardcore model up to the uniqueness threshold.

### Recent research in the plan

Moser and Tardos (2010) made the local lemma algorithmic. Anari, Liu and Oveis Gharan (2020) introduced spectral independence, which gave fast mixing of Glauber dynamics for the hardcore model up to the uniqueness threshold; Sly (2010) had shown that approximate counting is hard beyond it. Anari, Liu, Oveis Gharan and Vinzant (2019) proved the Mihail-Vazirani conjecture on the bases-exchange walk and counted bases of matroids approximately. Chen, Kyng, Liu, Peng, Probst Gutenberg and Sachdeva (2022) computed maximum flows in almost-linear time. Derandomizing polynomial identity testing is open.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Probability/ProbabilityMassFunction` (the monad of finite distributions, a base for randomized programs), `Mathlib/LinearAlgebra/Matrix/Permanent.lean`; the analysis of randomized algorithms has little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
