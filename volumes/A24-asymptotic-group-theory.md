# A24 Asymptotic Group Theory

This page in Vietnamese: [Tiếng Việt](../vi/volumes/A24-asymptotic-group-theory.md).

[Awesome Math 3.0](../README.md) / [Algebra](../shelves/A-algebra.md) / A24

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [A15 Finite Group Theory](../volumes/A15-finite-group-theory.md), [D8 Additive Combinatorics](../volumes/D8-additive-combinatorics.md).

## Why read it

Pick two random elements of a large finite simple group: they almost always generate it. Multiply a set by itself a few times: it grows fast unless it is close to a subgroup. This volume studies large groups by probability, counting and additive combinatorics, and ends with the expansion of Cayley graphs.

**Milestone.** The structure theorem for approximate groups (Breuillard, Green and Tao, 2012): every finite $K$-approximate group is covered by $O_K(1)$ translates of a coset nilprogression of bounded rank and step.

## Start here

The books that most chapters of this volume cite.

- [Expansion in Finite Simple Groups of Lie Type](https://doi.org/10.1090/gsm/164) - Terence Tao, 2015, book, American Mathematical Society. Lectures on expander graphs from finite simple groups, with product theorems, quasirandom groups and the Bourgain-Gamburd method.
- [Additive Combinatorics](https://doi.org/10.1017/CBO9780511755149) - Terence Tao and Van H. Vu, 2006, book, Cambridge University Press. Gives the sum set estimates and approximate group methods that the growth theorems in groups of Lie type use.
- [Subgroup Growth](https://doi.org/10.1007/978-3-0348-8965-0) - Alexander Lubotzky and Dan Segal, 2003, book, Birkhäuser Basel. Counts the subgroups of finite index of a group, with the characterization of groups of polynomial subgroup growth and many tools from finite and profinite groups.

## Chapters in the plan

1 Counting subgroups and subgroup growth; 2 Random generation of finite simple groups; 3 Character bounds and the Witten zeta function; 4 Word maps and Waring problems for groups; 5 Quasirandom groups; 6 Product theorems and Helfgott's theorem for $\mathrm{SL}_2(p)$; 7 Growth in groups of Lie type; 8 Approximate groups and the Breuillard-Green-Tao theorem; 9 Expansion and the Bourgain-Gamburd method; 10 Diameters of Cayley graphs and Babai's conjecture; 11 Random walks on finite groups and the cutoff phenomenon; 12 Random groups in Gromov's density model.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Subgroup Growth](https://doi.org/10.1007/978-3-0348-8965-0) - Alexander Lubotzky and Dan Segal, 2003, book, Birkhäuser Basel. Counts the subgroups of finite index of a group, with the characterization of groups of polynomial subgroup growth and many tools from finite and profinite groups.
- [Additive Combinatorics](https://doi.org/10.1017/CBO9780511755149) - Terence Tao and Van H. Vu, 2006, book, Cambridge University Press. Gives the sum set estimates and approximate group methods that the growth theorems in groups of Lie type use.
- [Expansion in Finite Simple Groups of Lie Type](https://doi.org/10.1090/gsm/164) - Terence Tao, 2015, book, American Mathematical Society. Lectures on expander graphs from finite simple groups, with product theorems, quasirandom groups and the Bourgain-Gamburd method.
- [Growth and generation in SL_2(Z/pZ)](https://doi.org/10.4007/annals.2008.167.601) - Harald A. Helfgott, 2008, article (free), Annals of Mathematics. Proves that every generating set of SL(2) over a prime field grows fast under multiplication, the first product theorem and the start of expansion in groups of Lie type.
- [The Ore conjecture](https://doi.org/10.4171/JEMS/220) - Martin W. Liebeck, E. A. O'Brien and others, 2010, article, Journal of the European Mathematical Society. Proves that every element of a finite nonabelian simple group is a commutator, with character methods and computer work for the groups of Lie type.

## Sources in the plan

Lubotzky and Segal, Subgroup Growth (2003); Tao, Expansion in Finite Simple Groups of Lie Type (2015); Tao and Vu, Additive Combinatorics (2006).

## People

The people whose works this volume cites most, and the people chosen for it.

- [Terence Tao](https://www.math.ucla.edu/~tao/) - Born 1975, Harmonic analysis, partial differential equations and combinatorics. Writes textbooks and lecture notes on real analysis, measure theory and harmonic analysis that the analysis volumes cite, and works on dispersive equations and additive combinatorics. Volumes: [S20](../volumes/S20-sequences-and-series.md), [F1](../volumes/F1-proofs.md), [F4](../volumes/F4-formal-mathematics.md), [F8](../volumes/F8-model-theory.md), [F22](../volumes/F22-proof-mining.md), [F24](../volumes/F24-large-scale-formalization.md), [A2](../volumes/A2-advanced-linear-algebra.md), [A24](../volumes/A24-asymptotic-group-theory.md) and 20 more. Cited works: 29.

## Recent research in the plan

Helfgott's product theorem for $\mathrm{SL}_2(p)$ (2008) and the expansion theorem of Bourgain and Gamburd (2008); the structure of approximate groups (Breuillard, Green and Tao, 2012); growth in groups of Lie type of bounded rank (Pyber and Szabó, 2016); the Waring problem for finite simple groups (Larsen, Shalev and Tiep, 2011); the Ore conjecture (Liebeck, O'Brien, Shalev and Tiep, 2010); the quasipolynomial diameter bound for symmetric groups (Helfgott and Seress, 2014); Babai's conjecture for classical groups of high rank with random generators (Eberhard and Jezernik).

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support: `Mathlib/Combinatorics/Additive` (`ApproximateSubgroup.lean`), `Mathlib/GroupTheory`.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `90b7cc1`, 1 January 2027, release v0.1.98. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
