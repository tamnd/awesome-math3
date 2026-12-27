# A24 Asymptotic Group Theory

[Awesome Math 3.0](../README.md) / [Algebra](../shelves/A-algebra.md) / A24

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [A15 Finite Group Theory](../volumes/A15-finite-group-theory.md), [D8 Additive Combinatorics](../volumes/D8-additive-combinatorics.md).

## Why read it

Pick two random elements of a large finite simple group: they almost always generate it. Multiply a set by itself a few times: it grows fast unless it is close to a subgroup. This volume studies large groups by probability, counting and additive combinatorics, and ends with the expansion of Cayley graphs.

**Milestone.** The structure theorem for approximate groups (Breuillard, Green and Tao, 2012): every finite $K$-approximate group is covered by $O_K(1)$ translates of a coset nilprogression of bounded rank and step.

## Chapters in the plan

1 Counting subgroups and subgroup growth; 2 Random generation of finite simple groups; 3 Character bounds and the Witten zeta function; 4 Word maps and Waring problems for groups; 5 Quasirandom groups; 6 Product theorems and Helfgott's theorem for $\mathrm{SL}_2(p)$; 7 Growth in groups of Lie type; 8 Approximate groups and the Breuillard-Green-Tao theorem; 9 Expansion and the Bourgain-Gamburd method; 10 Diameters of Cayley graphs and Babai's conjecture; 11 Random walks on finite groups and the cutoff phenomenon; 12 Random groups in Gromov's density model.

## Sources in the plan

Lubotzky and Segal, Subgroup Growth (2003); Tao, Expansion in Finite Simple Groups of Lie Type (2015); Tao and Vu, Additive Combinatorics (2006).

### Recent research in the plan

Helfgott's product theorem for $\mathrm{SL}_2(p)$ (2008) and the expansion theorem of Bourgain and Gamburd (2008); the structure of approximate groups (Breuillard, Green and Tao, 2012); growth in groups of Lie type of bounded rank (Pyber and Szabó, 2016); the Waring problem for finite simple groups (Larsen, Shalev and Tiep, 2011); the Ore conjecture (Liebeck, O'Brien, Shalev and Tiep, 2010); the quasipolynomial diameter bound for symmetric groups (Helfgott and Seress, 2014); Babai's conjecture for classical groups of high rank with random generators (Eberhard and Jezernik).

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support: `Mathlib/Combinatorics/Additive` (`ApproximateSubgroup.lean`), `Mathlib/GroupTheory`.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
