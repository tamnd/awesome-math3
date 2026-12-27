# C34 Mechanism Design

This page in Vietnamese: [Tiếng Việt](../vi/volumes/C34-mechanism-design.md).

[Awesome Math 3.0](../README.md) / [Computation and applications](../shelves/C-computation-and-applications.md) / C34

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [C21 Game Theory](../volumes/C21-game-theory.md), [C7 Combinatorial Optimization](../volumes/C7-combinatorial-optimization.md).

## Why read it

Auctions, matching markets and voting rules are games that someone designs, and the designer wants good outcomes even when agents act in their own interest. This volume proves the classical theorems of mechanism design and the newer results that use duality, approximation and computation.

**Milestone.** The strong duality theorem of Daskalakis, Deckelbaum and Tzamos (2017) for optimal multi-item auctions, built on Myerson's theorem for one item.

## Start here

The books that most chapters of this volume cite.

- [Twenty Lectures on Algorithmic Game Theory](https://doi.org/10.1017/CBO9781316779309) - Tim Roughgarden, 2016, book, Cambridge University Press. Short lectures on mechanism design, Myerson's lemma, revenue-maximizing auctions, spectrum auctions, the price of anarchy and smoothness, at the level of a first course.
- [Auction Theory](https://doi.org/10.1016/C2009-0-22474-3) - Vijay Krishna, 2010, book, Academic Press. A graduate text on auctions, with revenue equivalence, Myerson's optimal auction, interdependent values, multi-unit auctions and the efficiency of the English auction.
- [Algorithmic Game Theory](https://doi.org/10.1017/CBO9780511800481) - Noam Nisan, Tim Roughgarden and others, 2007, book, Cambridge University Press. An edited collection of survey chapters on equilibrium computation, algorithmic mechanism design, auctions, the price of anarchy and markets, written by the founders of the field.

## Chapters in the plan

1 The rules of a game; 2 Arrow and Gibbard-Satterthwaite; 3 The VCG mechanism; 4 The revelation principle and incentive compatibility; 5 Myerson's optimal auction; 6 Multi-item auctions and duality; 7 Simple versus optimal mechanisms and prophet inequalities; 8 Matching markets and stable matching; 9 The price of anarchy and smoothness; 10 Computational limits: PPAD and communication; 11 Information design; 12 Learning mechanisms from data.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Algorithmic Game Theory](https://doi.org/10.1017/CBO9780511800481) - Noam Nisan, Tim Roughgarden and others, 2007, book, Cambridge University Press. An edited collection of survey chapters on equilibrium computation, algorithmic mechanism design, auctions, the price of anarchy and markets, written by the founders of the field.
- [Auction Theory](https://doi.org/10.1016/C2009-0-22474-3) - Vijay Krishna, 2010, book, Academic Press. A graduate text on auctions, with revenue equivalence, Myerson's optimal auction, interdependent values, multi-unit auctions and the efficiency of the English auction.
- [Twenty Lectures on Algorithmic Game Theory](https://doi.org/10.1017/CBO9781316779309) - Tim Roughgarden, 2016, book, Cambridge University Press. Short lectures on mechanism design, Myerson's lemma, revenue-maximizing auctions, spectrum auctions, the price of anarchy and smoothness, at the level of a first course.
- [Mechanism Design and Approximation](https://jasonhartline.com/MDnA/) - Jason D. Hartline, 2025, lecture notes (free). A free book draft from a Northwestern graduate course that sets out Bayesian optimal mechanism design and the theory of approximately optimal mechanisms, such as posted prices and prior-independent auctions.

## Sources in the plan

Nisan, Roughgarden, Tardos and Vazirani (editors), *Algorithmic Game Theory* (2007); Krishna, *Auction Theory* (2nd edition, 2010); Roughgarden, *Twenty Lectures on Algorithmic Game Theory* (2016); Hartline, *Mechanism Design and Approximation* (draft).

## People

The people whose works this volume cites most, and the people chosen for it.

- **Tim Roughgarden** - Volumes: [C34](../volumes/C34-mechanism-design.md). Cited works: 2.

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [Mechanism Design and Approximation](https://jasonhartline.com/MDnA/) - Jason D. Hartline, 2025, lecture notes (free). A free book draft from a Northwestern graduate course that sets out Bayesian optimal mechanism design and the theory of approximately optimal mechanisms, such as posted prices and prior-independent auctions.

### Recent research in the plan

Daskalakis, Deckelbaum and Tzamos (2017) gave strong duality for multi-item auctions. Hart and Nisan showed that selling items separately can lose most of the revenue for correlated values. Babaioff, Immorlica, Lucier and Weinberg (2014) proved that the better of selling separately and as a bundle gets a constant fraction of the optimal revenue for additive buyers. Chawla, Hartline, Malec and Sivan (2010) linked posted prices to prophet inequalities. Roughgarden (2015) introduced smoothness to bound the price of anarchy. Milgrom and Segal (2020) described the design of the FCC incentive auction. Babichenko and Rubinstein (2017) proved communication lower bounds for approximate Nash equilibrium. Kamenica and Gentzkow (2011) founded Bayesian persuasion. Dütting, Feng, Narasimhan, Parkes and Ravindranath (2019) learned auctions with neural networks (RegretNet). The optimal auction for two items with independent values has no general description.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
