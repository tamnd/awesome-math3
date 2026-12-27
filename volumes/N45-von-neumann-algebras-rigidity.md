# N45 Von Neumann Algebras and Rigidity

[Awesome Math 3.0](../README.md) / [Analysis](../shelves/N-analysis.md) / N45

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [N14 Operator Algebras](../volumes/N14-operator-algebras.md), [N16 Ergodic Theory](../volumes/N16-ergodic-theory.md).

## Why read it

Connes proved that all injective II_1 factors with separable predual are isomorphic. Non-injective factors from groups and group actions behave in another way: Popa's deformation and rigidity theory shows that some of them remember the group or the action they came from. The volume ends with the Connes embedding problem and its negative answer from quantum complexity theory.

**Milestone.** The theorem of Ozawa and Popa (Annals of Mathematics, 2010): the free group factors L(F_n) are strongly solid, so they have no Cartan subalgebra.

## Chapters in the plan

1 II_1 factors from groups and actions; 2 The group measure space construction and orbit equivalence; 3 Bimodules and correspondences; 4 Popa's intertwining by bimodules; 5 Deformation and rigidity; 6 Cartan subalgebras and strong solidity; 7 W*-superrigidity; 8 Free probability and free group factors; 9 Subfactors and the Jones index; 10 Ultraproducts and the Connes embedding problem; 11 MIP* = RE and the negative answer; 12 Free group factors and Connes rigidity: what is proved and what is claimed.

## Sources in the plan

Anantharaman and Popa, *An Introduction to II_1 Factors* (book draft); Takesaki, *Theory of Operator Algebras* II and III (2003); Voiculescu, Dykema and Nica, *Free Random Variables* (1992).

### Recent research in the plan

Ozawa and Popa (Annals of Mathematics, 2010): strong solidity of free group factors. Ioana (Journal of the AMS, 2011): W*-superrigidity for Bernoulli actions of property (T) groups. Ioana, Popa and Vaes (Annals of Mathematics, 2013): W*-superrigid groups. Popa and Vaes (Acta Mathematica, 2014): unique Cartan decomposition for II_1 factors from actions of free groups. Ji, Natarajan, Vidick, Wright and Yuen (2020): MIP* = RE, which refutes the Connes embedding conjecture. Chifan, Ioana, Osin and Sun: property (T) groups whose group factors remember them. As of December 2026 no refereed proof settles whether L(F_2) and L(F_3) are isomorphic; a preprint of OpenAI of September 2026 claims that they are.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/VonNeumannAlgebra/Basic.lean` (definitions only); little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
