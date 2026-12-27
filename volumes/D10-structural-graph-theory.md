# D10 Structural Graph Theory

[Awesome Math 3.0](../README.md) / [Discrete mathematics](../shelves/D-discrete-mathematics.md) / D10

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [D7 Extremal Combinatorics](../volumes/D7-extremal-combinatorics.md), [G5 Algebraic Topology](../volumes/G5-algebraic-topology.md).

## Why read it

Which graphs are excluded is a strong hint about what a graph looks like. This volume follows the two great structure programs, for induced subgraphs (perfect graphs, chi-boundedness, Erdős-Hajnal) and for minors (treewidth, surfaces, the structure theorem), to the point where you can read the papers of 2020 to 2026.

**Milestone.** The Robertson-Seymour theorem: finite graphs are well-quasi-ordered by the minor relation, so every minor-closed class is defined by finitely many excluded minors; the structure of the proof is given from the graph minor structure theorem.

## Chapters in the plan

1 Perfect graphs and the weak perfect graph theorem; 2 The strong perfect graph theorem, in outline; 3 Chi-boundedness; 4 The Erdős-Hajnal conjecture; 5 Tree decompositions and treewidth; 6 Brambles and the excluded grid theorem; 7 Graphs on surfaces; 8 The graph minor structure theorem; 9 Hadwiger's conjecture and the bounds on it; 10 Algorithms from structure: Courcelle's theorem, twin-width and minor testing; 11 Well-quasi-ordering and the Robertson-Seymour theorem.

## Sources in the plan

Diestel, Graph Theory (5th ed., 2017), chapters 7 and 12; Scott and Seymour, A survey of chi-boundedness (J. Graph Theory, 2020); Robertson and Seymour, Graph Minors I to XXIII (J. Combin. Theory Ser. B, 1983 to 2012).

### Recent research in the plan

Chekuri and Chuzhoy (2016) proved the excluded grid theorem with polynomial bounds. Norin, Postle and Song (2019) broke the t sqrt(log t) barrier for Hadwiger's conjecture, and Delcourt and Postle (2021) improved the bound to O(t log log t). Bonnet, Kim, Thomassé and Watrigant (2020) introduced twin-width, which unifies many tractable classes. Dujmović, Joret, Micek, Morin, Ueckerdt and Wood (2020) proved the product structure theorem for planar graphs and solved the queue number problem with it. Nguyen, Scott and Seymour proved the Erdős-Hajnal conjecture for graphs with no induced five-vertex path (2023). Briański, Davies and Walczak (2023) found chi-bounded classes that are not polynomially chi-bounded. An almost-linear-time algorithm for minor testing appeared in 2024. The Erdős-Hajnal conjecture is open. As of December 2026 no refereed proof settles Hadwiger's conjecture; a preprint of OpenAI of September 2026 claims counterexamples.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support: `Mathlib/Combinatorics/SimpleGraph` has colourings, cliques and subgraphs but no minors or tree decompositions.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
