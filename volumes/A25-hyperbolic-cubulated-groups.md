# A25 Hyperbolic and Cubulated Groups

[Awesome Math 3.0](../README.md) / [Algebra](../shelves/A-algebra.md) / A25

Research. Status: planned. Size: 450 pages.

## Before and after

Read first: [G17 Geometric Group Theory](../volumes/G17-geometric-group-theory.md).

## Why read it

In 2013 Agol proved the virtual Haken conjecture: every closed hyperbolic 3-manifold has a finite cover that contains an embedded incompressible surface. The proof is group theory, built on Wise's theory of special cube complexes. G17 states the result; this volume proves it and goes on to the theory of groups that act on hyperbolic spaces.

**Milestone.** Agol's theorem (2013): a hyperbolic group that acts properly and cocompactly on a CAT(0) cube complex is virtually special; hence every closed hyperbolic 3-manifold is virtually Haken and virtually fibred.

## Chapters in the plan

1 Hyperbolic groups and CAT(0) cube complexes recalled from G17; 2 Small cancellation theory; 3 Sageev's construction: cubulating a group from codimension-one subgroups; 4 Special cube complexes; 5 Separability and virtual retractions; 6 Relatively hyperbolic groups and group-theoretic Dehn filling; 7 Wise's malnormal special quotient theorem; 8 Hierarchies and the quasiconvex hierarchy theorem; 9 Agol's theorem; 10 Surface subgroups of 3-manifolds (Kahn and Markovic); 11 Virtual Haken and virtual fibring; 12 Acylindrically hyperbolic groups; 13 Residual finiteness and hyperbolic groups.

## Sources in the plan

Wise, The Structure of Groups with a Quasiconvex Hierarchy (2021); Bridson and Haefliger, Metric Spaces of Non-Positive Curvature (1999); Aschenbrenner, Friedl and Wilton, 3-Manifold Groups (2015).

### Recent research in the plan

Agol's virtual Haken theorem (2013) with Groves and Manning; the surface subgroup theorem (Kahn and Markovic, 2012); Wise's structure theory of groups with a quasiconvex hierarchy (2021); acylindrically hyperbolic groups (Osin, 2016) and hyperbolically embedded subgroups (Dahmani, Guirardel and Osin, 2017); hierarchically hyperbolic spaces (Behrstock, Hagen and Sisto, 2017). As of December 2026 no refereed answer is known to the question of whether every hyperbolic group is residually finite; a preprint of OpenAI of September 2026 claims a counterexample.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support: `Mathlib/GroupTheory` (`FreeGroup`, `PresentedGroup.lean`, `HNNExtension.lean`, `PushoutI.lean`, `ResiduallyFinite.lean`), `Mathlib/Geometry/Group`.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
