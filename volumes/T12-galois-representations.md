# T12 Galois Representations

[Awesome Math 3.0](../README.md) / [Number theory](../shelves/T-number-theory.md) / T12

Research. Status: planned. Size: 450 pages.

## Before and after

Read first: [T4 Elliptic Curves](../volumes/T4-elliptic-curves.md), [T6 Class Field Theory](../volumes/T6-class-field-theory.md), [T7 Modular Forms](../volumes/T7-modular-forms.md), [G19 Étale Cohomology](../volumes/G19-etale-cohomology.md).

Read next: [T13 Rational Points](../volumes/T13-rational-points.md), [T14 p-adic Hodge Theory](../volumes/T14-p-adic-hodge-theory.md), [T15 Iwasawa Theory](../volumes/T15-iwasawa-theory.md), [X3 The Langlands Program](../volumes/X3-langlands-program.md).

## Why read it

Wiles proved Fermat's Last Theorem by showing that the Galois representations of certain elliptic curves come from modular forms. His method, modularity lifting, now proves the modularity of elliptic curves over many fields, of abelian surfaces, and of symmetric powers. This volume teaches the method and takes you to its present frontier.

**Milestone.** The modularity lifting theorem of Wiles and of Taylor and Wiles (1995), and its corollary: Fermat's Last Theorem.

## Chapters in the plan

1 Profinite groups and l-adic representations; 2 The representations attached to elliptic curves and modular forms; 3 Weil-Deligne representations and local conditions; 4 Mazur's deformation theory; 5 Hecke algebras and Taylor-Wiles patching; 6 Fermat's Last Theorem; 7 The modularity theorem (Breuil, Conrad, Diamond and Taylor, 2001); 8 Serre's modularity conjecture (Khare and Wintenberger); 9 Potential modularity and the Sato-Tate conjecture; 10 Galois representations attached to automorphic forms: an overview; 11 Modularity over totally real and CM fields; 12 Open problems: the Fontaine-Mazur conjecture.

## Sources in the plan

Cornell, Silverman and Stevens (editors), Modular Forms and Fermat's Last Theorem (1997); Darmon, Diamond and Taylor, Fermat's Last Theorem (1997); Gee, Modularity lifting theorems (2022).

### Recent research in the plan

The proof of Serre's modularity conjecture (Khare and Wintenberger, 2009); the Sato-Tate conjecture (Barnet-Lamb, Geraghty, Harris and Taylor, 2011); modularity of elliptic curves over real quadratic fields (Freitas, Le Hung and Siksek, 2015); Galois representations for torsion classes (Scholze, 2015); modularity lifting beyond the Taylor-Wiles method (Calegari and Geraghty, 2018); potential automorphy over CM fields by Allen, Calegari, Caraiani, Gee, Helm, Le Hung, Newton, Scholze, Taylor and Thorne; modularity of abelian surfaces (Boxer, Calegari, Gee and Pilloni, 2021); modularity of elliptic curves over imaginary quadratic fields (Caraiani and Newton, 2023); new cases of the Fontaine-Mazur conjecture by Pan; the Lean formalization of Fermat's Last Theorem led by Buzzard.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support: `Mathlib/FieldTheory/AbsoluteGaloisGroup.lean`, `Mathlib/FieldTheory/KrullTopology.lean`, `Mathlib/NumberTheory/FLT` (`Three.lean`, `Four.lean`). The Lean FLT project lives outside Mathlib.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
