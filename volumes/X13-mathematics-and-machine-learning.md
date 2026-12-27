# X13 Mathematics and Machine Learning

[Awesome Math 3.0](../README.md) / [Frontiers](../shelves/X-frontiers.md) / X13

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [F24 Large-Scale Formalization](../volumes/F24-large-scale-formalization.md), [C12 Mathematics of Machine Learning](../volumes/C12-mathematics-of-machine-learning.md), [D7 Extremal Combinatorics](../volumes/D7-extremal-combinatorics.md).

## Why read it

Since 2021 machine learning has found counterexamples in graph theory, new constructions in combinatorics, faster matrix multiplication schemes and formal proofs of olympiad problems. This volume teaches what these systems did, how their results were checked, and where the claims stop, so that you can use them and judge them.

**Milestone.** The search-and-verify method: a learning system proposes candidates (constructions, programs, proofs) and an exact checker (a program or the Lean kernel) accepts or rejects them; with two worked cases, the cap set constructions of FunSearch and the formal solutions of AlphaProof at the 2024 International Mathematical Olympiad.

## Chapters in the plan

1 What a machine can contribute to mathematics; 2 Learning as a source of conjectures: knots and Kazhdan-Lusztig polynomials; 3 Reinforcement learning for counterexamples in graph theory; 4 Program search with language models: FunSearch and cap sets; 5 Evolutionary search for algorithms: AlphaTensor and AlphaEvolve; 6 Language models for formal proof: premise selection and tactic prediction; 7 Benchmarks: miniF2F, PutnamBench and their limits; 8 AlphaGeometry and synthetic data; 9 Formal olympiad proofs: AlphaProof and later systems; 10 Autoformalization; 11 How to judge a machine result: verification, reproducibility and credit; 12 Open problems.

## Sources in the plan

Williamson, Is deep learning a useful tool for the pure mathematician?, Bull. AMS (2024); Shalev-Shwartz and Ben-David, Understanding Machine Learning (2014); Avigad, Mathematics and the formal turn, Bull. AMS (2024).

### Recent research in the plan

The use of learned models to find conjectures in knot theory and representation theory (Davies and others, Nature, 2021); counterexamples to conjectures in graph theory by reinforcement learning (Wagner, 2021); matrix multiplication schemes found by AlphaTensor (Fawzi and others, 2022); larger cap sets found by FunSearch (Romera-Paredes and others, Nature, 2023); AlphaGeometry (Trinh and others, Nature, 2024); AlphaProof's formal solutions to four of the six problems of the 2024 International Mathematical Olympiad, a silver-medal score; natural-language solutions to five of the six problems of the 2025 Olympiad by systems from Google DeepMind and OpenAI; AlphaEvolve's scheme for $4 \times 4$ complex matrices with 48 multiplications (2025); the LeanDojo toolkit and the benchmarks miniF2F and PutnamBench.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Mathlib is both the training data and the checker of the systems in chapters 6 to 10: `Mathlib/Tactic` for the automation, `Mathlib/Combinatorics/Additive` and `Mathlib/Combinatorics/SimpleGraph` for the worked cases.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
