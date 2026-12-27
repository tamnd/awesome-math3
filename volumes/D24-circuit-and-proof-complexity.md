# D24 Circuit and Proof Complexity

[Awesome Math 3.0](../README.md) / [Discrete mathematics](../shelves/D-discrete-mathematics.md) / D24

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [D9 Boolean Functions](../volumes/D9-boolean-functions.md), [D14 Computational Complexity](../volumes/D14-computational-complexity.md).

## Why read it

To prove P different from NP you must show that some function needs large circuits, and after 70 years the best general lower bound is linear. This volume shows what we can prove (lower bounds for restricted circuits, formulas and proof systems), why the known methods stop (the barriers), and the route that gave the strongest results since 2010: turning faster algorithms into lower bounds.

**Milestone.** Williams's theorem (2011): NEXP does not have polynomial-size ACC^0 circuits, proved from a faster-than-brute-force algorithm for ACC^0 satisfiability.

## Chapters in the plan

1 Boolean circuits and Shannon's counting bound; 2 Formula lower bounds: Subbotovskaya, Khrapchenko and Andreev; 3 Constant-depth circuits and Håstad's switching lemma; 4 Razborov-Smolensky: lower bounds for AC^0 with parity gates; 5 Monotone circuits and Razborov's clique bound; 6 Communication complexity and the Karchmer-Wigderson game; 7 Proof systems: resolution and the Cook-Reckhow program; 8 Lower bounds for resolution and cutting planes; 9 Algebraic circuits: VP, VNP and Valiant's conjecture; 10 Lower bounds for constant-depth algebraic circuits; 11 Natural proofs and the other barriers; 12 From algorithms to lower bounds: NEXP is not in ACC^0.

## Sources in the plan

Jukna, Boolean Function Complexity (2012); Krajíček, Proof Complexity (2019); Saptharishi and others, A selection of lower bounds for arithmetic circuits (online survey, updated to 2021).

### Recent research in the plan

Williams (2011) proved NEXP not in ACC^0, and Murray and Williams (2018) extended it to NQP. Limaye, Srinivasan and Tavenas (2021) proved the first superpolynomial lower bounds for constant-depth algebraic circuits over fields of characteristic zero. Chen, Hirahara and Ren, and then Li (2023), proved that symmetric exponential time needs circuits of near-maximum size. Atserias and Müller (2019) proved that automating resolution is NP-hard. Oliveira and Santhanam (2018) found hardness magnification: weak lower bounds for some problems would imply strong ones. Superpolynomial lower bounds for general Boolean circuits, and for Frege proofs, are open. As of December 2026 no refereed proof is known of Valiant's conjecture that VP and VNP differ; a preprint of OpenAI of November 2026 claims one over every field.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support: `Mathlib/Computability` has Turing machines but no circuits or proof systems.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
