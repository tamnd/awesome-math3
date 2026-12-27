# T14 p-adic Hodge Theory

This page in Vietnamese: [Tiếng Việt](../vi/volumes/T14-p-adic-hodge-theory.md).

[Awesome Math 3.0](../README.md) / [Number theory](../shelves/T-number-theory.md) / T14

Research. Status: planned. Size: 450 pages.

## Before and after

Read first: [T12 Galois Representations](../volumes/T12-galois-representations.md).

Read next: [A27 The Homological Conjectures](../volumes/A27-homological-conjectures.md).

## Why read it

The p-adic Galois representations that come from geometry have a special shape, which Fontaine described with his period rings. Scholze's perfectoid spaces turned that theory into a new geometry, which proved the direct summand conjecture (A27), the local Langlands correspondence anew, and many cases of modularity. This volume goes from Tate's first decomposition to prismatic cohomology.

**Milestone.** The theorem of Colmez and Fontaine (2000): weakly admissible filtered $\varphi$-modules are admissible, so they correspond exactly to crystalline representations.

## Start here

The books that most chapters of this volume cite.

- [Berkeley Lectures on p-adic Geometry](https://doi.org/10.1515/9780691202150) - Peter Scholze and Jared Weinstein, 2020, book, Princeton University Press. The lectures of Scholze at Berkeley in 2014 on perfectoid spaces, diamonds and the Fargues-Fontaine curve, written up with Weinstein.

## Chapters in the plan

1 Tate's Hodge-Tate decomposition; 2 Fontaine's period rings; 3 De Rham, crystalline and semistable representations; 4 Weakly admissible implies admissible; 5 The comparison theorems (Faltings, Tsuji); 6 Perfectoid fields and tilting; 7 Perfectoid spaces; 8 The Fargues-Fontaine curve; 9 Prismatic cohomology; 10 A first look at the p-adic Langlands correspondence for $\mathrm{GL}_2(\mathbb{Q}_p)$.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Berkeley Lectures on p-adic Geometry](https://doi.org/10.1515/9780691202150) - Peter Scholze and Jared Weinstein, 2020, book, Princeton University Press. The lectures of Scholze at Berkeley in 2014 on perfectoid spaces, diamonds and the Fargues-Fontaine curve, written up with Weinstein.
- [Construction des représentations p-adiques semi-stables](https://doi.org/10.1007/s002220000042) - Pierre Colmez and Jean-Marc Fontaine, 2000, article, Inventiones Mathematicae. In French. The proof that weakly admissible filtered modules are admissible, the milestone of the volume.
- [Prisms and prismatic cohomology](https://doi.org/10.4007/annals.2022.196.3.5) - Bhargav Bhatt and Peter Scholze, 2022, article, Annals of Mathematics. Defines prisms and prismatic cohomology, a p-adic cohomology that specializes to the crystalline, de Rham and étale theories.
- [CMI Summer School notes on p-adic Hodge theory](https://math.stanford.edu/~conrad/papers/notes.pdf) - Olivier Brinon and Brian Conrad, 2009, lecture notes (free), Clay Mathematics Institute Summer School 2009, preliminary version. Free notes that build the period rings, Hodge-Tate, de Rham and crystalline representations and filtered phi-modules from the start, with many examples from Tate modules.

## Sources in the plan

Brinon and Conrad, CMI Summer School notes on p-adic Hodge theory (2009); Fontaine and Ouyang, Theory of p-adic Galois Representations (draft); Scholze and Weinstein, Berkeley Lectures on p-adic Geometry (2020).

## People

The people whose works this volume cites most, and the people chosen for it.

- [Peter Scholze](https://people.mpim-bonn.mpg.de/scholze/) - Born 1987, Arithmetic geometry. Defined perfectoid fields and spaces and their tilts, and set the challenge of the liquid tensor experiment in Lean. Volumes: [A10](../volumes/A10-homological-algebra.md), [A21](../volumes/A21-representations-of-p-adic-groups.md), [A33](../volumes/A33-trace-methods.md), [G13](../volumes/G13-schemes.md), [G14](../volumes/G14-cohomology-of-schemes.md), [T5](../volumes/T5-local-fields.md), [T8](../volumes/T8-diophantine-approximation.md), [T14](../volumes/T14-p-adic-hodge-theory.md) and 2 more. Cited works: 13.

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [Prisms and prismatic cohomology](https://doi.org/10.4007/annals.2022.196.3.5) - Bhargav Bhatt and Peter Scholze, 2022, article, Annals of Mathematics. Defines prisms and prismatic cohomology, a p-adic cohomology that specializes to the crystalline, de Rham and étale theories.

### Recent research in the plan

Perfectoid spaces (Scholze, 2012); the Fargues-Fontaine curve (2018); integral p-adic Hodge theory (Bhatt, Morrow and Scholze, 2018 and 2019); prisms and prismatic cohomology (Bhatt and Scholze, 2022) and the prismatization of Drinfeld and of Bhatt and Lurie; the geometrization of the local Langlands correspondence (Fargues and Scholze, 2021); the p-adic Langlands correspondence for $\mathrm{GL}_2(\mathbb{Q}_p)$ (Colmez, 2010) and the categorical form of Emerton, Gee and Hellmann.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/RingTheory/Perfectoid` (`FontaineTheta.lean`, `BDeRham.lean`, `Untilt.lean`), `Mathlib/RingTheory/WittVector`, `Mathlib/NumberTheory/Padics`.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
