# N51 Amenability and Property (T)

This page in Vietnamese: [Tiếng Việt](../vi/volumes/N51-amenability-property-t.md).

[Awesome Math 3.0](../README.md) / [Analysis](../shelves/N-analysis.md) / N51

Research. Status: planned. Size: 350 pages.

## Before and after

Read first: [N26 Abstract Harmonic Analysis](../volumes/N26-abstract-harmonic-analysis.md).

## Why read it

Amenable groups admit invariant means; groups with property (T) are as far from amenable as possible. Between them lie the Haagerup property and weak amenability. These properties decide questions in operator algebras, ergodic theory and expander graphs, and since 2016 computers have proved property (T) for groups where human methods failed.

**Milestone.** Property (T) for Aut(F_n), n ≥ 5, proved by Kaluba, Nowak and Ozawa for n = 5 and by Kaluba, Kielak and Nowak for n ≥ 6 with Ozawa's semidefinite criterion.

## Start here

The books that most chapters of this volume cite.

- [Amenability of Discrete Groups by Examples](https://doi.org/10.1090/surv/266) - Kate Juschenko, 2022, book, American Mathematical Society. Teaches amenability through examples, from paradoxical decompositions and Følner sets to elementary amenable groups, groups of interval exchanges and a criterion of amenability through actions.
- [C*-Algebras and Finite-Dimensional Approximations](https://doi.org/10.1090/gsm/088) - Nathanial P. Brown and Narutaka Ozawa, 2008, book, American Mathematical Society. Treats nuclear and exact C*-algebras, amenable groups and their group algebras, and quasidiagonality, with the approximation methods that the recent work on classification uses.

## Chapters in the plan

1 Amenable groups: Følner sets, invariant means and paradoxical decompositions; 2 Amenable actions and exactness; 3 Property (T): definitions and examples; 4 Expanders from property (T); 5 The Haagerup property; 6 Weak amenability and the Cowling-Haagerup constant; 7 Approximation properties of group von Neumann algebras; 8 Strong property (T); 9 Ozawa's semidefinite criterion; 10 Property (T) for Aut(F_n); 11 Topological full groups: the theorem of Juschenko and Monod; 12 Monod's piecewise projective groups; 13 Thompson's group F and sofic groups: what is proved and what is claimed.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [C*-Algebras and Finite-Dimensional Approximations](https://doi.org/10.1090/gsm/088) - Nathanial P. Brown and Narutaka Ozawa, 2008, book, American Mathematical Society. Treats nuclear and exact C*-algebras, amenable groups and their group algebras, and quasidiagonality, with the approximation methods that the recent work on classification uses.
- [Amenability of Discrete Groups by Examples](https://doi.org/10.1090/surv/266) - Kate Juschenko, 2022, book, American Mathematical Society. Teaches amenability through examples, from paradoxical decompositions and Følner sets to elementary amenable groups, groups of interval exchanges and a criterion of amenability through actions.
- [Cantor systems, piecewise translations and simple amenable groups](https://arxiv.org/abs/1204.2132) - Kate Juschenko and Nicolas Monod, 2013, article (free), Annals of Mathematics. [doi](https://doi.org/10.4007/annals.2013.178.2.7). Gives the first finitely generated infinite simple amenable groups, through invariant states for piecewise translations of the integers.

## Sources in the plan

Juschenko, *Amenability of Discrete Groups by Examples* (2022); Bekka, de la Harpe and Valette, *Kazhdan's Property (T)* (2008); Brown and Ozawa, *C*-Algebras and Finite-Dimensional Approximations* (2008).

## People

The people whose works this volume cites most, and the people chosen for it.

- **Kate Juschenko** - Volumes: [N51](../volumes/N51-amenability-property-t.md), [G17](../volumes/G17-geometric-group-theory.md). Cited works: 3.

### Recent research in the plan

Lafforgue (2008): strong property (T) for SL(3,ℝ). Lafforgue and de la Salle (2011): noncommutative L^p spaces without the approximation property. Haagerup and de Laat (2013): simple Lie groups without the approximation property. Juschenko and Monod (Annals of Mathematics, 2013): simple finitely generated infinite amenable groups. Monod (2013): nonamenable groups of piecewise projective homeomorphisms without free subgroups. Ozawa (2016): the semidefinite characterization of property (T). Kaluba, Nowak and Ozawa (2019): Aut(F_5) has property (T). Kaluba, Kielak and Nowak (Annals of Mathematics, 2021): Aut(F_n) has property (T) for n ≥ 6. As of December 2026 no refereed proof settles whether Thompson's group F is amenable or whether all groups are sofic. Preprints of OpenAI of September 2026 claim that F is not amenable (`openai2026thompson`) and that a nonsofic group exists.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/MeasureTheory/Group/FoelnerFilter.lean`; little support for amenability and property (T).

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
