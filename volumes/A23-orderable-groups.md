# A23 Orderable Groups

This page in Vietnamese: [Tiếng Việt](../vi/volumes/A23-orderable-groups.md).

[Awesome Math 3.0](../README.md) / [Algebra](../shelves/A-algebra.md) / A23

Research. Status: planned. Size: 300 pages.

## Before and after

Read first: [G18 Low-Dimensional Topology](../volumes/G18-low-dimensional-topology.md), [N10 Dynamical Systems](../volumes/N10-dynamical-systems.md).

## Why read it

A group is left-orderable when it acts faithfully by order-preserving maps on the real line. That one property links algebra (zero divisors in group rings), dynamics (actions on the line and the circle) and topology (foliations of 3-manifolds). This short volume takes you to the L-space conjecture, a live meeting point of these fields.

**Milestone.** Linnell's theorem (2011): the space of left orders of a group is either finite or uncountable.

## Start here

The books that most chapters of this volume cite.

- [Ordered Groups and Topology](https://doi.org/10.1090/gsm/176) - Adam Clay and Dale Rolfsen, 2016, book (free), American Mathematical Society. A graduate text on left orderable groups and their uses in topology, with braid groups, the space of orders and the orderability of 3-manifold groups.
- [Ordering Braids](https://doi.org/10.1090/surv/148) - Patrick Dehornoy, Ivan Dynnikov and others, 2008, book, American Mathematical Society. Gives many proofs that the braid groups are left orderable, with handle reduction, curve diagrams and the Nielsen-Thurston orders.

## Chapters in the plan

1 Left orders, bi-orders and positive cones; 2 Examples: free groups, braid groups and surface groups; 3 Dynamical realization: actions on the line; 4 Conradian orders and locally indicable groups; 5 The space of left orders; 6 Isolated orders and Linnell's theorem; 7 Orders and group rings: the zero divisor and unit conjectures; 8 Actions on the circle and rotation numbers; 9 Orderability of 3-manifold groups; 10 The L-space conjecture; 11 Lattices in higher rank and the failure of orderability.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Ordered Groups and Topology](https://doi.org/10.1090/gsm/176) - Adam Clay and Dale Rolfsen, 2016, book (free), American Mathematical Society. A graduate text on left orderable groups and their uses in topology, with braid groups, the space of orders and the orderability of 3-manifold groups.
- [Ordering Braids](https://doi.org/10.1090/surv/148) - Patrick Dehornoy, Ivan Dynnikov and others, 2008, book, American Mathematical Society. Gives many proofs that the braid groups are left orderable, with handle reduction, curve diagrams and the Nielsen-Thurston orders.
- [The space of left orders of a group is either finite or uncountable](https://doi.org/10.1112/blms/bdq099) - Peter A. Linnell, 2010, article, Bulletin of the London Mathematical Society. Proves that a group has finitely many or uncountably many left orders, a result on the topology of the space of orders.
- [Groups, Orders, and Dynamics](https://arxiv.org/abs/1408.5805) - Bertrand Deroin, Andrés Navas and others, 2014, preprint (free). A free monograph that studies orderable groups through their actions on the line, with Conradian orders, the space of orders and Witte Morris's theorem.

## Sources in the plan

Clay and Rolfsen, Ordered Groups and Topology (2016); Deroin, Navas and Rivas, Groups, Orders, and Dynamics (2014); Dehornoy, Dynnikov, Rolfsen and Wiest, Ordering Braids (2008).

## People

The people whose works this volume cites most, and the people chosen for it.

- **Dale Rolfsen** - Volumes: [A14](../volumes/A14-lattices-universal-algebra.md), [A23](../volumes/A23-orderable-groups.md), [G18](../volumes/G18-low-dimensional-topology.md). Cited works: 4.

## Recent research in the plan

Linnell's theorem on the space of orders (2011); the L-space conjecture of Boyer, Gordon and Watson (2013), which ties left-orderability, taut foliations and Heegaard Floer homology, and its proof for graph manifolds by Hanselman, Rasmussen, Rasmussen and Watson; Gardam's counterexample to the unit conjecture (2021) in a torsion-free group that is not left-orderable; the proof by Deroin and Hurtado that lattices in higher-rank simple Lie groups are not left-orderable; the dynamical approach to orders of Navas and Rivas.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support: `Mathlib/Algebra/Order/Group` for bi-ordered groups. Left orders and their spaces are not in Mathlib.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `90b7cc1`, 1 January 2027, release v0.1.98. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
