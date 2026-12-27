# D25 Probabilistically Checkable Proofs

[Awesome Math 3.0](../README.md) / [Discrete mathematics](../shelves/D-discrete-mathematics.md) / D25

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [D9 Boolean Functions](../volumes/D9-boolean-functions.md), [D16 Pseudorandomness](../volumes/D16-pseudorandomness.md).

## Why read it

A proof can be written so that a verifier who reads three random bits of it catches any error with good probability. This fact, the PCP theorem, explains why so many optimization problems are hard to approximate. This volume builds PCPs from codes, tests and expanders and brings you to the 2-to-2 games theorem and the Unique Games Conjecture.

**Milestone.** The 2-to-2 games theorem (Khot, Minzer and Safra, 2018, after Dinur, Khot, Kindler and Minzer): it is NP-hard to tell a 2-to-2 game of value near 1 from one of value near 0, which is the imperfect-completeness form of the 2-to-2 conjecture, proved by expansion of the Grassmann graph.

## Chapters in the plan

1 Proofs, verifiers and constraint satisfaction; 2 Linearity testing and the Hadamard PCP; 3 Low-degree testing and the Reed-Muller PCP; 4 Composition of proofs; 5 Gap amplification; 6 Locally testable codes with constant rate, distance and locality; 7 Parallel repetition; 8 The long code and Håstad's 3-bit PCP; 9 Label cover and hardness of approximation; 10 The Unique Games Conjecture; 11 Semidefinite programs and Raghavendra's theorem; 12 The 2-to-2 games theorem.

## Sources in the plan

Arora and Barak, Computational Complexity (2009), chapters 11, 18 and 22; Dinur, The PCP theorem by gap amplification (J. ACM, 2007); Khot, On the Unique Games Conjecture (Proc. CCC, 2010).

### Recent research in the plan

Arora, Barak and Steurer (2010) gave a subexponential algorithm for Unique Games. Khot, Minzer and Safra (2018) proved the 2-to-2 games theorem. Ji, Natarajan, Vidick, Wright and Yuen (2020) proved MIP* = RE. Dinur, Evra, Livne, Lubotzky and Mozes, and Panteleev and Kalachev (2022), built locally testable codes with constant rate, distance and locality. Gap-ETH gave tight inapproximability results in parameterized complexity. PCPs of linear size with constant queries are open. As of December 2026 no refereed proof is known of the Unique Games Conjecture; a preprint of OpenAI of September 2026 claims one.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
