# G43 Set-Theoretic Topology

This page in Vietnamese: [Tiếng Việt](../vi/volumes/G43-set-theoretic-topology.md).

[Awesome Math 3.0](../README.md) / [Geometry and topology](../shelves/G-geometry-and-topology.md) / G43

Research. Status: planned. Size: 350 pages.

## Before and after

Read first: [F9 Forcing](../volumes/F9-forcing.md), [G27 Dimension and Continua](../volumes/G27-dimension-and-continua.md).

## Why read it

Some plain questions about topological spaces have no answer in the usual axioms of mathematics: whether every normal Moore space is metrizable is one. This volume teaches you to decide such questions with forcing and with axioms such as Martin's axiom, and to find the rare cases where an answer exists in plain ZFC.

**Milestone.** Moore's solution of the L-space problem (2006): in ZFC there is a regular hereditarily Lindelöf space that is not separable.

## Start here

The books that most chapters of this volume cite.

- **Encyclopedia of General Topology** - Klaas Pieter Hart, Jun-iti Nagata and others, 2004, book, Elsevier. A reference work, edited by Hart, Nagata and Vaughan, with short articles on all parts of general topology, among them the consistency results, cardinal invariants and special spaces that the volume treats.
- [Partition Problems in Topology](https://doi.org/10.1090/conm/084) - Stevo Todorčević, 1989, book, American Mathematical Society. Applies partition calculus and forcing axioms to the S and L problems, the Souslin hypothesis and compact spaces, and shows that S and L are different, the methods of chapters 3, 6 and 10.
- **Handbook of Set-Theoretic Topology** - Kenneth Kunen and Jerry E. Vaughan, 1984, book, North-Holland. Survey chapters, edited by Kunen and Vaughan, on cardinal functions, S and L spaces, Dowker spaces, the normal Moore space conjecture, βω, Martin's axiom and the proper forcing axiom.

## Chapters in the plan

1 Cardinal functions; 2 Martin's axiom and its topology; 3 Suslin's problem and Suslin lines; 4 The normal Moore space problem; 5 Dowker spaces; 6 S-spaces and L-spaces; 7 Moore's L-space; 8 The remainder ω* and Parovičenko's theorem; 9 Automorphisms of P(ω)/fin: trivial automorphisms and the open colouring axiom; 10 The proper forcing axiom in topology; 11 Efimov's problem and other open problems.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- **Handbook of Set-Theoretic Topology** - Kenneth Kunen and Jerry E. Vaughan, 1984, book, North-Holland. Survey chapters, edited by Kunen and Vaughan, on cardinal functions, S and L spaces, Dowker spaces, the normal Moore space conjecture, βω, Martin's axiom and the proper forcing axiom.
- [Partition Problems in Topology](https://doi.org/10.1090/conm/084) - Stevo Todorčević, 1989, book, American Mathematical Society. Applies partition calculus and forcing axioms to the S and L problems, the Souslin hypothesis and compact spaces, and shows that S and L are different, the methods of chapters 3, 6 and 10.
- **Encyclopedia of General Topology** - Klaas Pieter Hart, Jun-iti Nagata and others, 2004, book, Elsevier. A reference work, edited by Hart, Nagata and Vaughan, with short articles on all parts of general topology, among them the consistency results, cardinal invariants and special spaces that the volume treats.

## Sources in the plan

Kunen and Vaughan (eds.), Handbook of Set-Theoretic Topology (1984); Hart, Nagata and Vaughan (eds.), Encyclopedia of General Topology (2004); Todorcevic, Partition Problems in Topology (1989); Engelking, General Topology (1989).

## People

The people whose works this volume cites most, and the people chosen for it.

- **Jerry E. Vaughan** - Volumes: [G43](../volumes/G43-set-theoretic-topology.md). Cited works: 2.

### Recent research in the plan

A ZFC L-space (Moore, 2006). A five-element basis for the uncountable linear orders under the proper forcing axiom (Moore, 2006). Outer automorphisms of the Calkin algebra under the continuum hypothesis (Phillips and Weaver, 2007), and under the open colouring axiom all its automorphisms are inner (Farah, 2011). Open: Efimov's problem in ZFC, the Katowice problem, and whether a Dowker space of size ℵ_1 exists in ZFC.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Topology/Compactification/StoneCech.lean`, `Mathlib/SetTheory/Cardinal`, `Mathlib/Order/Filter/Ultrafilter`. Little support: there is no forcing and no Martin's axiom.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
