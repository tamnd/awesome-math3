# C21 Game Theory

[Awesome Math 3.0](../README.md) / [Computation and applications](../shelves/C-computation-and-applications.md) / C21

Graduate. Status: planned. Size: 400 pages.

## Before and after

Read first: [C4 Optimization](../volumes/C4-optimization.md), [P3 Probability Theory](../volumes/P3-probability-theory.md).

Read next: [C34 Mechanism Design](../volumes/C34-mechanism-design.md).

## Why read it

Game theory is the mathematics of decisions that depend on the decisions of others, and it underlies modern economics. This volume proves the existence theorems for equilibria, studies their computation, and treats cooperative games, social choice and general equilibrium.

**Milestone.** The Arrow-Debreu theorem: an exchange economy with continuous, convex and monotone preferences has a competitive equilibrium, proved by Kakutani's fixed point theorem.

## Chapters in the plan

1 Games in strategic form; 2 Zero-sum games and the minimax theorem; 3 Nash equilibrium by fixed points: Brouwer, Kakutani and Sperner; 4 Computing equilibria: Lemke-Howson and PPAD; 5 Extensive games and backward induction; 6 Bayesian games; 7 Repeated games and the folk theorem; 8 Correlated equilibrium and no-regret learning; 9 Cooperative games, the Shapley value and bargaining; 10 Social choice and Arrow's theorem; 11 Evolutionary games and the replicator equation; 12 General equilibrium and the Arrow-Debreu theorem.

## Sources in the plan

Maschler, Solan and Zamir, *Game Theory* (2013); Osborne and Rubinstein, *A Course in Game Theory* (1994); Mas-Colell, Whinston and Green, *Microeconomic Theory* (1995).

### Recent research in the plan

Daskalakis, Goldberg and Papadimitriou (2009) and Chen, Deng and Teng (2009) proved that computing a Nash equilibrium is PPAD-complete, and Rubinstein (2016) extended hardness to approximate equilibria. Aziz and Mackenzie (2016) gave a bounded protocol for envy-free cake cutting. Chaudhury, Garg and Mehlhorn (2020) proved that EFX allocations exist for three agents. Roth and Shapley (2012) and Milgrom and Wilson (2020) received the Nobel Prize for matching and auction theory.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Topology/Sion.lean`, `Mathlib/Order/SaddlePoint.lean`, `Mathlib/Analysis/Convex/StdSimplex.lean`; no Brouwer or Kakutani fixed point theorem.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
