# D15 Randomized Algorithms

[Awesome Math 3.0](../README.md) / [Discrete mathematics](../shelves/D-discrete-mathematics.md) / D15

Graduate. Status: planned. Size: 400 pages.

## Before and after

Read first: [D4 Probabilistic Method](../volumes/D4-probabilistic-method.md), [D12 Algorithms](../volumes/D12-algorithms.md), [P4 Stochastic Processes](../volumes/P4-stochastic-processes.md).

Read next: [D20 Linear Extensions and Order Dimension](../volumes/D20-linear-extensions-and-dimension.md), [D26 Fine-Grained Complexity](../volumes/D26-fine-grained-complexity.md).

## Why read it

Coin flips make many algorithms simpler and faster: hashing, sketching, testing identities, sampling. This volume teaches the probabilistic analysis of such algorithms and leads you to a problem where randomness is the only known road to an efficient answer: approximating the permanent.

**Milestone.** The fully polynomial randomized approximation scheme for the permanent of a nonnegative matrix (Jerrum, Sinclair and Vigoda, 2004), built on the equivalence of approximate counting and sampling and on canonical paths for a Markov chain on matchings.

## Chapters in the plan

1 Las Vegas and Monte Carlo: minimum cuts by contraction; 2 Balls into bins and the power of two choices; 3 Hashing: universal, perfect and cuckoo hashing; 4 Fingerprints and polynomial identity testing; 5 Random walks on graphs: hitting times, cover times and electrical networks; 6 Streaming and sketching; 7 Dimension reduction and nearest neighbour search; 8 The algorithmic local lemma (Moser and Tardos, 2010); 9 Markov chain Monte Carlo: the Metropolis rule and Glauber dynamics, with the coupling and conductance bounds of P4; 10 Approximate counting and its equivalence with sampling; 11 Canonical paths and the matching chain; 12 Approximating the permanent.

## Sources in the plan

Motwani and Raghavan, Randomized Algorithms (1995); Mitzenmacher and Upfal, Probability and Computing (2nd ed., 2017); Jerrum, Counting, Sampling and Integrating: Algorithms and Complexity (2003).

### Recent research in the plan

Moser and Tardos (2010) made the local lemma algorithmic. Anari, Liu and Oveis Gharan (2020) introduced spectral independence, which gave fast mixing of Glauber dynamics for the hardcore model up to the uniqueness threshold; Sly (2010) had shown that approximate counting is hard beyond it. Anari, Liu, Oveis Gharan and Vinzant (2019) proved the Mihail-Vazirani conjecture on the bases-exchange walk and counted bases of matroids approximately. Chen, Kyng, Liu, Peng, Probst Gutenberg and Sachdeva (2022) computed maximum flows in almost-linear time. Derandomizing polynomial identity testing is open.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Probability/ProbabilityMassFunction` (the monad of finite distributions, a base for randomized programs), `Mathlib/LinearAlgebra/Matrix/Permanent.lean`; the analysis of randomized algorithms has little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
