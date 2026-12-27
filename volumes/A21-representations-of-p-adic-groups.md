# A21 Representations of p-adic Groups

[Awesome Math 3.0](../README.md) / [Algebra](../shelves/A-algebra.md) / A21

Graduate. Status: planned. Size: 450 pages.

## Before and after

Read first: [A11 Algebraic Groups](../volumes/A11-algebraic-groups.md), [T5 Local Fields](../volumes/T5-local-fields.md).

Read next: [T11 Automorphic Forms](../volumes/T11-automorphic-forms.md).

## Why read it

An automorphic form is a product of local pieces, one for each prime, and each piece is a representation of a group such as $\mathrm{GL}_n(\mathbb{Q}_p)$. This volume is the local theory: smooth representations, their construction by induction, and their classification for $\mathrm{GL}_2$. It is the bridge from A11 to the automorphic forms of T11 and the Langlands program of X3.

**Milestone.** The Satake isomorphism: the spherical Hecke algebra of a split reductive group over a p-adic field is isomorphic to the Weyl group invariants in the group algebra of the dual torus; hence unramified representations are parametrized by semisimple classes in the dual group.

## Chapters in the plan

1 Locally profinite groups and smooth representations; 2 Haar measure and the Hecke algebra; 3 Induction and compact induction; 4 The Jacquet functor and Jacquet's lemma; 5 The principal series of $\mathrm{GL}_2(F)$; 6 Supercuspidal representations by compact induction; 7 The classification for $\mathrm{GL}_2(F)$; 8 The Bruhat-Tits tree and buildings; 9 Iwahori-Hecke algebras and unramified representations; 10 The Satake isomorphism; 11 The Bernstein-Zelevinsky classification for $\mathrm{GL}_n$; 12 The local Langlands correspondence for $\mathrm{GL}_n$: statement.

## Sources in the plan

Bushnell and Henniart, The Local Langlands Conjecture for GL(2) (2006); Bump, Automorphic Forms and Representations (1997); Renard, Représentations des groupes réductifs p-adiques (2010).

### Recent research in the plan

A new proof of the local Langlands correspondence for $\mathrm{GL}_n$ (Scholze, 2013); the local Langlands correspondence for $\mathrm{GSp}_4$ (Gan and Takeda, 2011); the construction of regular supercuspidal representations (Kaletha, 2019) and the exhaustion results of Fintzen for tame groups; the geometrization of local Langlands by Fargues and Scholze (2021); Bruhat-Tits theory in the new form of Kaletha and Prasad (2023).

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support: `Mathlib/NumberTheory/Padics`, `Mathlib/MeasureTheory/Measure/Haar`, `Mathlib/RepresentationTheory`. Smooth representations are not in Mathlib.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
