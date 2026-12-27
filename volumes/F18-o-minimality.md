# F18 O-Minimality and Diophantine Geometry

This page in Vietnamese: [Tiếng Việt](../vi/volumes/F18-o-minimality.md).

[Awesome Math 3.0](../README.md) / [Foundations](../shelves/F-foundations.md) / F18

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [F8 Model Theory](../volumes/F8-model-theory.md), [G7 Algebraic Varieties](../volumes/G7-algebraic-varieties.md), [T7 Modular Forms](../volumes/T7-modular-forms.md).

## Why read it

A definable set in an o-minimal structure has few rational points unless it contains an algebraic piece; this counting theorem of Pila and Wilkie became the main tool for problems of unlikely intersections in number theory. You see logic prove the André-Oort conjecture and the algebraicity of Hodge loci.

**Milestone.** The Pila-Wilkie counting theorem, and its use in Pila's proof (2011) of the André-Oort conjecture for products of modular curves.

## Start here

The books that most chapters of this volume cite.

- [Point-Counting and the Zilber-Pink Conjecture](https://doi.org/10.1017/9781009170314) - Jonathan Pila, 2022, book, Cambridge University Press. Proves the Pila-Wilkie counting theorem for rational points on definable sets and uses it for the Manin-Mumford and André-Oort conjectures and for the conditional cases of Zilber-Pink.
- [Some Problems of Unlikely Intersections in Arithmetic and Geometry](https://doi.org/10.1515/9781400842711) - Umberto Zannier, 2012, book, Princeton University Press. Lecture notes on unlikely intersections in tori, abelian varieties and Shimura varieties, with the point-counting method of Pila and Zannier and appendixes by David Masser.
- [Tame Topology and O-minimal Structures](https://doi.org/10.1017/CBO9780511525919) - Lou van den Dries, 1998, book, Cambridge University Press. A book on o-minimal structures, with cell decomposition, dimension and Euler characteristic, and triangulation of definable sets.

## Chapters in the plan

1 O-minimal structures and cell decomposition; 2 Wilkie's theorem: the real exponential field is o-minimal; 3 Restricted analytic functions and the structure $\mathbb{R}_{\mathrm{an},\exp}$; 4 The Pila-Wilkie counting theorem; 5 The Pila-Zannier strategy and the Manin-Mumford conjecture; 6 Special points on modular curves and André-Oort for $\mathbb{C}^n$; 7 Shimura varieties and definable fundamental domains; 8 André-Oort for $\mathcal{A}_g$ and for all Shimura varieties; 9 Functional transcendence: the Ax-Schanuel theorem; 10 O-minimal GAGA and the algebraicity of Hodge loci; 11 Effective counting and complex cellular structures; 12 The Zilber-Pink conjecture: what is proved and what is claimed.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Tame Topology and O-minimal Structures](https://doi.org/10.1017/CBO9780511525919) - Lou van den Dries, 1998, book, Cambridge University Press. A book on o-minimal structures, with cell decomposition, dimension and Euler characteristic, and triangulation of definable sets.
- [Some Problems of Unlikely Intersections in Arithmetic and Geometry](https://doi.org/10.1515/9781400842711) - Umberto Zannier, 2012, book, Princeton University Press. Lecture notes on unlikely intersections in tori, abelian varieties and Shimura varieties, with the point-counting method of Pila and Zannier and appendixes by David Masser.
- [Point-Counting and the Zilber-Pink Conjecture](https://doi.org/10.1017/9781009170314) - Jonathan Pila, 2022, book, Cambridge University Press. Proves the Pila-Wilkie counting theorem for rational points on definable sets and uses it for the Manin-Mumford and André-Oort conjectures and for the conditional cases of Zilber-Pink.

## Sources in the plan

van den Dries, Tame Topology and O-minimal Structures (1998); Pila, Point-Counting and the Zilber-Pink Conjecture (2022); Zannier, Some Problems of Unlikely Intersections in Arithmetic and Geometry (2012).

### Recent research in the plan

Pila's proof of André-Oort for $\mathbb{C}^n$ (2011); Tsimerman's proof of André-Oort for $\mathcal{A}_g$ (2018), with the averaged Colmez formula of Andreatta, Goren, Howard and Madapusi Pera and of Yuan and Zhang; the proof of the André-Oort conjecture for all Shimura varieties by Pila, Shankar and Tsimerman, with Esnault and Groechenig (2021 preprint); the Ax-Schanuel theorem for Shimura varieties (Mok, Pila and Tsimerman, 2019); the algebraicity of Hodge loci by Bakker, Klingler and Tsimerman (2020) and o-minimal GAGA (Bakker, Brunebarbe and Tsimerman); the complex cellular structures of Binyamini and Novikov (2019) and effective Pila-Wilkie bounds. As of December 2026 no refereed proof is known of the Zilber-Pink conjecture. Preprints of OpenAI claim it for abelian varieties (September 2026) and for complex mixed Shimura varieties (December 2026).

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/ModelTheory` (`Order.lean`, `Definability.lean`), `Mathlib/Analysis/Complex/UpperHalfPlane`, `Mathlib/NumberTheory/ModularForms`. O-minimality is not in Mathlib; the main theorems are stated with a written reason.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
