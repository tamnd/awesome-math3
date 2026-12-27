# C34 Mechanism Design

[Awesome Math 3.0](../README.md) / [Computation and applications](../shelves/C-computation-and-applications.md) / C34

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [C21 Game Theory](../volumes/C21-game-theory.md), [C7 Combinatorial Optimization](../volumes/C7-combinatorial-optimization.md).

## Why read it

Auctions, matching markets and voting rules are games that someone designs, and the designer wants good outcomes even when agents act in their own interest. This volume proves the classical theorems of mechanism design and the newer results that use duality, approximation and computation.

**Milestone.** The strong duality theorem of Daskalakis, Deckelbaum and Tzamos (2017) for optimal multi-item auctions, built on Myerson's theorem for one item.

## Chapters in the plan

1 The rules of a game; 2 Arrow and Gibbard-Satterthwaite; 3 The VCG mechanism; 4 The revelation principle and incentive compatibility; 5 Myerson's optimal auction; 6 Multi-item auctions and duality; 7 Simple versus optimal mechanisms and prophet inequalities; 8 Matching markets and stable matching; 9 The price of anarchy and smoothness; 10 Computational limits: PPAD and communication; 11 Information design; 12 Learning mechanisms from data.

## Sources in the plan

Nisan, Roughgarden, Tardos and Vazirani (editors), *Algorithmic Game Theory* (2007); Krishna, *Auction Theory* (2nd edition, 2010); Roughgarden, *Twenty Lectures on Algorithmic Game Theory* (2016); Hartline, *Mechanism Design and Approximation* (draft).

### Recent research in the plan

Daskalakis, Deckelbaum and Tzamos (2017) gave strong duality for multi-item auctions. Hart and Nisan showed that selling items separately can lose most of the revenue for correlated values. Babaioff, Immorlica, Lucier and Weinberg (2014) proved that the better of selling separately and as a bundle gets a constant fraction of the optimal revenue for additive buyers. Chawla, Hartline, Malec and Sivan (2010) linked posted prices to prophet inequalities. Roughgarden (2015) introduced smoothness to bound the price of anarchy. Milgrom and Segal (2020) described the design of the FCC incentive auction. Babichenko and Rubinstein (2017) proved communication lower bounds for approximate Nash equilibrium. Kamenica and Gentzkow (2011) founded Bayesian persuasion. Dütting, Feng, Narasimhan, Parkes and Ravindranath (2019) learned auctions with neural networks (RegretNet). The optimal auction for two items with independent values has no general description.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
