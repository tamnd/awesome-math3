# X3 The Langlands Program

This page in Vietnamese: [Tiếng Việt](../vi/volumes/X3-langlands-program.md).

[Awesome Math 3.0](../README.md) / [Frontiers](../shelves/X-frontiers.md) / X3

Research. Status: planned. Size: 500 pages.

## Before and after

Read first: [T11 Automorphic Forms](../volumes/T11-automorphic-forms.md), [T12 Galois Representations](../volumes/T12-galois-representations.md).

Read next: [X4 Geometric Langlands](../volumes/X4-geometric-langlands.md).

## Why read it

The Langlands program predicts that Galois representations, which carry arithmetic, match automorphic representations, which carry analysis, and that the match respects every natural operation. It contains class field theory, the modularity theorem behind Fermat's Last Theorem and the Sato-Tate conjecture as special cases, and it joins number theory, representation theory and algebraic geometry as no other program does.

**Milestone.** The local Langlands correspondence for $\mathrm{GL}_n$ over a $p$-adic field (Harris and Taylor, 2001; Henniart, 2000): a unique family of bijections between irreducible smooth representations of $\mathrm{GL}_n(F)$ and $n$-dimensional Frobenius-semisimple Weil-Deligne representations of $F$, which matches the $L$-factors and $\varepsilon$-factors of pairs.

## Start here

The books that most chapters of this volume cite.

- [The Geometry and Cohomology of Some Simple Shimura Varieties](https://doi.org/10.1515/9781400837205) - Michael Harris and Richard Taylor, 2001, book, Princeton University Press. Proves the local Langlands correspondence for GL(n) over a p-adic field through the cohomology of some simple Shimura varieties, which is the milestone of the volume and the subject of chapters 3 and 8.
- [Automorphic Forms and Representations](https://doi.org/10.1017/CBO9780511609572) - Daniel Bump, 1997, book, Cambridge University Press. The first text on automorphic forms on GL(2) that goes from classical modular forms to the representations of the adele group, with the local theory at each place.

## Chapters in the plan

1 Reciprocity from quadratic reciprocity to class field theory; 2 L-groups and functoriality; 3 The local Langlands correspondence for $\mathrm{GL}_n$ (Harris-Taylor; Henniart); 4 Langlands-Tunnell and base change; 5 The trace formula and endoscopy; 6 The fundamental lemma (Ngô); 7 Function fields: Drinfeld for $\mathrm{GL}_2$, L. Lafforgue for $\mathrm{GL}_n$, V. Lafforgue's automorphic to Galois direction for general reductive groups; 8 Shimura varieties and their cohomology; 9 Modularity lifting and potential automorphy; 10 The geometrization of local Langlands (Fargues-Scholze); 11 Open problems: functoriality, the Ramanujan conjecture, Artin's conjecture.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Automorphic Forms and Representations](https://doi.org/10.1017/CBO9780511609572) - Daniel Bump, 1997, book, Cambridge University Press. The first text on automorphic forms on GL(2) that goes from classical modular forms to the representations of the adele group, with the local theory at each place.
- [The Geometry and Cohomology of Some Simple Shimura Varieties](https://doi.org/10.1515/9781400837205) - Michael Harris and Richard Taylor, 2001, book, Princeton University Press. Proves the local Langlands correspondence for GL(n) over a p-adic field through the cohomology of some simple Shimura varieties, which is the milestone of the volume and the subject of chapters 3 and 8.
- [An Introduction to the Trace Formula](https://www.claymath.org/library/cw/arthur/pdf/62.pdf) - James Arthur, 2005, chapter (free), Harmonic Analysis, the Trace Formula, and Shimura Varieties. Lecture notes by the main author of the trace formula that go from the Selberg trace formula to the invariant and stable trace formulas, and give the material of chapter 5 on the trace formula and endoscopy.
- [An elementary introduction to the Langlands program](https://doi.org/10.1090/S0273-0979-1984-15237-6) - Stephen Gelbart, 1984, article, Bulletin of the American Mathematical Society. A survey that goes from reciprocity laws and Hecke theory to automorphic representations, L-groups and functoriality, and is a first reading for chapters 1 and 2.

## Sources in the plan

Bump, Automorphic Forms and Representations (1997); Gelbart, An elementary introduction to the Langlands program, Bull. AMS (1984); Harris and Taylor, The Geometry and Cohomology of Some Simple Shimura Varieties (2001).

## Courses

- [Geometrization of the local Langlands correspondence](https://people.mpim-bonn.mpg.de/scholze/Geometrization/) - Universität Bonn, Peter Scholze, Winter 2020/21, notes (free). Notes of 27 lectures on the approach of Fargues and Scholze, which treats the local Langlands correspondence as geometric Langlands on the Fargues-Fontaine curve.

### Recent research in the plan

Ngô's proof of the fundamental lemma (2010); V. Lafforgue's construction of the automorphic to Galois direction for reductive groups over function fields (2018); Scholze's construction of Galois representations attached to torsion classes (2015) and the theorem of Harris, Lan, Taylor and Thorne (2016); the geometrization of the local Langlands correspondence by Fargues and Scholze (2021); the proof of the Sato-Tate conjecture for elliptic curves over totally real fields (Barnet-Lamb, Geraghty, Harris and Taylor, 2011); the modularity of elliptic curves over imaginary quadratic fields in many cases, from the ten-author paper on potential automorphy (2023); the symmetric power functoriality for holomorphic modular forms of Newton and Thorne (2021); the modularity of abelian surfaces in many cases (Boxer, Calegari, Gee and Pilloni, 2021).

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/NumberTheory/ModularForms` (congruence subgroups, Eisenstein series, $q$-expansions), `Mathlib/NumberTheory/LSeries`, `Mathlib/RepresentationTheory`, `Mathlib/LinearAlgebra/Matrix/SpecialLinearGroup.lean`. Automorphic representations and the correspondences are not in Mathlib; the FLT project of Buzzard builds part of what chapter 9 needs.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
