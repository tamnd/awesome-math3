# T11 Automorphic Forms

[Awesome Math 3.0](../README.md) / [Number theory](../shelves/T-number-theory.md) / T11

Graduate. Status: planned. Size: 500 pages.

## Before and after

Read first: [T6 Class Field Theory](../volumes/T6-class-field-theory.md), [T7 Modular Forms](../volumes/T7-modular-forms.md), [G12 Lie Groups](../volumes/G12-lie-groups.md), [N12 Spectral Theory](../volumes/N12-spectral-theory.md), [A21 Representations of p-adic Groups](../volumes/A21-representations-of-p-adic-groups.md).

Read next: [T17 Automorphic L-Functions](../volumes/T17-automorphic-l-functions.md), [X3 The Langlands Program](../volumes/X3-langlands-program.md), [X14 Arithmetic Quantum Chaos](../volumes/X14-arithmetic-quantum-chaos.md).

## Why read it

A modular form becomes, on the adeles, a representation of $\mathrm{GL}_2(\mathbb{A})$, and then the theory extends to $\mathrm{GL}_n$ and to every reductive group. This is the language of the Langlands program. This volume makes the translation, proves the first comparisons by the trace formula, and prepares you for X3.

**Milestone.** The Jacquet-Langlands correspondence: automorphic representations of the multiplicative group of a quaternion algebra correspond to those cuspidal automorphic representations of $\mathrm{GL}_2$ that are discrete series at the places where the algebra ramifies.

## Chapters in the plan

1 Tate's thesis; 2 Adelic groups and automorphic forms on $\mathrm{GL}_2$; 3 From modular forms to automorphic representations; 4 Local components and the tensor product theorem (recalled from A21); 5 Whittaker models and multiplicity one; 6 L-functions of $\mathrm{GL}_2$ and converse theorems; 7 Eisenstein series and the spectral decomposition; 8 The Selberg trace formula; 9 The Jacquet-Langlands correspondence; 10 Automorphic forms on $\mathrm{GL}_n$ and Godement-Jacquet L-functions; 11 Base change and automorphic induction, as statements; 12 The Arthur-Selberg trace formula: a first look.

## Sources in the plan

Bump, Automorphic Forms and Representations (1997); Gelbart, Automorphic Forms on Adele Groups (1975); Goldfeld and Hundley, Automorphic Representations and L-Functions for the General Linear Group (2011); Getz and Hahn, An Introduction to Automorphic Representations (2024).

### Recent research in the plan

Ngô's proof of the fundamental lemma (2010); Arthur's endoscopic classification for classical groups (2013); the Gan-Gross-Prasad conjecture for unitary groups (Beuzart-Plessis, Liu, Zhang and Zhu, 2021); symmetric power functoriality for holomorphic modular forms (Newton and Thorne, 2021) (T17); torsion classes in the cohomology of locally symmetric spaces and their Galois representations (Scholze, 2015) (T12).

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support: `Mathlib/NumberTheory/NumberField/AdeleRing.lean`, `Mathlib/NumberTheory/ModularForms`, `Mathlib/MeasureTheory/Measure/Haar`.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
