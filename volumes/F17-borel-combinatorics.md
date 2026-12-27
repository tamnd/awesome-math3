# F17 Descriptive Set Theory and Borel Combinatorics

[Awesome Math 3.0](../README.md) / [Foundations](../shelves/F-foundations.md) / F17

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [F9 Forcing](../volumes/F9-forcing.md), [D3 Graph Theory](../volumes/D3-graph-theory.md), [N16 Ergodic Theory](../volumes/N16-ergodic-theory.md).

## Why read it

A theorem of finite combinatorics often fails when you ask for a solution that is Borel or measurable: the Banach-Tarski paradox is the old example. Borel combinatorics asks which theorems of graph theory survive, with answers from determinacy, from ergodic theory and, since 2020, from distributed algorithms.

**Milestone.** Marks's theorem (2016): for each $d \geq 3$ there is a $d$-regular acyclic Borel graph with Borel chromatic number $d + 1$, so the Borel form of Brooks's theorem fails.

## Chapters in the plan

1 Polish spaces and the Borel hierarchy; 2 Analytic sets and the separation theorems; 3 Baire category and measure on Polish spaces; 4 Borel determinacy and its uses; 5 Borel graphs and Borel chromatic numbers; 6 Marks's determinacy method; 7 Borel matchings and the Borel circle squaring; 8 Measurable combinatorics and the Lovász local lemma; 9 Distributed algorithms and descriptive combinatorics; 10 Countable Borel equivalence relations and hyperfiniteness; 11 Orbit equivalence and cost; 12 Open problems: Weiss's question and Martin's conjecture.

## Sources in the plan

Kechris, Classical Descriptive Set Theory (1995); Kechris and Marks, Descriptive Graph Combinatorics (survey); Pikhurko, Borel Combinatorics of Locally Finite Graphs (survey, 2021).

### Recent research in the plan

Marks's determinacy approach to Borel combinatorics (2016); the Borel circle squaring of Marks and Unger (2017) and the measurable one of Grabowski, Máthé and Pikhurko (2017); Bernshteyn's bridge between the LOCAL model of distributed computing and descriptive combinatorics; the proof that Borel actions of groups of polynomial growth give hyperfinite equivalence relations, through Borel asymptotic dimension (Conley, Jackson, Marks, Seward and Tucker-Drob); Weiss's question whether every Borel action of a countable amenable group is hyperfinite, open; Martin's conjecture on Turing invariant functions, open, with partial results since 2020.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Topology/MetricSpace/Polish.lean`, `Mathlib/MeasureTheory/Constructions/Polish` (the Lusin-Souslin theorem), `Mathlib/Topology/Baire`, `Mathlib/SetTheory/Descriptive/Tree.lean`, `Mathlib/Combinatorics/SimpleGraph`. Borel determinacy and Borel chromatic numbers are new work.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
