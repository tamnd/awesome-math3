# X6 Condensed Mathematics

This page in Vietnamese: [Tiếng Việt](../vi/volumes/X6-condensed-mathematics.md).

[Awesome Math 3.0](../README.md) / [Frontiers](../shelves/X-frontiers.md) / X6

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [A10 Homological Algebra](../volumes/A10-homological-algebra.md), [N7 Functional Analysis](../volumes/N7-functional-analysis.md), [G13 Schemes](../volumes/G13-schemes.md).

## Why read it

Topological abelian groups do not form an abelian category, so homological algebra and functional analysis never fit together. Clausen and Scholze replace topological spaces by condensed sets, which fixes this, and then build analytic geometry over the real numbers and the $p$-adic numbers on one footing. Its central theorem was the first research result checked in Lean within two years.

**Milestone.** The main theorem of liquid vector spaces (Clausen and Scholze), checked in Lean by the liquid tensor experiment in 2022: for $0 < p' < p \leq 1$, a profinite set $S$ and a $p$-Banach space $V$, $\operatorname{Ext}^i(\mathcal{M}_{p'}(S), V) = 0$ for all $i \geq 1$.

## Chapters in the plan

1 What goes wrong with topological abelian groups; 2 Profinite sets and extremally disconnected sets; 3 Condensed sets; 4 Condensed abelian groups and their homological algebra; 5 Solid modules; 6 Liquid vector spaces; 7 The liquid tensor experiment (Lean, completed in 2022); 8 Analytic rings; 9 Light condensed sets; 10 A first look at analytic stacks.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Lectures on Condensed Mathematics](https://people.mpim-bonn.mpg.de/scholze/Condensed.pdf) - Peter Scholze, 2019, lecture notes (free), University of Bonn. Notes of the Bonn course of summer 2019, with results joint with Dustin Clausen, that define condensed sets and condensed abelian groups and develop solid modules, for chapters 1 to 5.
- [Lectures on Analytic Geometry](https://people.mpim-bonn.mpg.de/scholze/Analytic.pdf) - Peter Scholze, 2020, lecture notes (free), University of Bonn. Notes of the Bonn course of winter 2019/20, with results joint with Dustin Clausen, that develop liquid vector spaces, analytic rings and the main theorem that the liquid tensor experiment checked, for chapters 6 to 8.
- [Condensed Mathematics and Complex Geometry](https://people.mpim-bonn.mpg.de/scholze/Complex.pdf) - Dustin Clausen and Peter Scholze, 2022, lecture notes (free), University of Bonn. Notes of the course of summer 2022 that apply liquid vector spaces to complex analytic geometry and holomorphic functions, and continue the analytic rings of chapter 8 toward the analytic stacks of chapter 10.

## Sources in the plan

Scholze, Lectures on Condensed Mathematics (2019); Scholze, Lectures on Analytic Geometry (2020); Clausen and Scholze, Condensed Mathematics and Complex Geometry (lecture notes, 2022).

## Courses

- [V5A2 Condensed Mathematics](https://people.mpim-bonn.mpg.de/scholze/teaching.html) - Universität Bonn, Peter Scholze, Summer 2019, notes (free). The teaching page links the lecture notes of the first course on condensed mathematics, which start from condensed sets and condensed abelian groups.
- [V5A3 Condensed Mathematics and Complex Geometry](https://people.mpim-bonn.mpg.de/scholze/Course%20Summer%2022.html) - Universität Bonn, Dustin Clausen and Peter Scholze, Summer 2022, notes (free). Lecture notes on liquid vector spaces and their use for proofs of finiteness of coherent cohomology, Serre duality and Hirzebruch-Riemann-Roch on compact complex manifolds.

## People

The people whose works this volume cites most, and the people chosen for it.

- [Peter Scholze](https://people.mpim-bonn.mpg.de/scholze/) - Born 1987, Arithmetic geometry. Defined perfectoid fields and spaces and their tilts, and set the challenge of the liquid tensor experiment in Lean. Volumes: [A10](../volumes/A10-homological-algebra.md), [A21](../volumes/A21-representations-of-p-adic-groups.md), [A33](../volumes/A33-trace-methods.md), [G13](../volumes/G13-schemes.md), [G14](../volumes/G14-cohomology-of-schemes.md), [T5](../volumes/T5-local-fields.md), [T8](../volumes/T8-diophantine-approximation.md), [T14](../volumes/T14-p-adic-hodge-theory.md) and 2 more. Cited works: 13.

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [Condensed Mathematics and Complex Geometry](https://people.mpim-bonn.mpg.de/scholze/Complex.pdf) - Dustin Clausen and Peter Scholze, 2022, lecture notes (free), University of Bonn. Notes of the course of summer 2022 that apply liquid vector spaces to complex analytic geometry and holomorphic functions, and continue the analytic rings of chapter 8 toward the analytic stacks of chapter 10.
- [Lectures on Analytic Geometry](https://people.mpim-bonn.mpg.de/scholze/Analytic.pdf) - Peter Scholze, 2020, lecture notes (free), University of Bonn. Notes of the Bonn course of winter 2019/20, with results joint with Dustin Clausen, that develop liquid vector spaces, analytic rings and the main theorem that the liquid tensor experiment checked, for chapters 6 to 8.

### Recent research in the plan

The lectures of Scholze on condensed mathematics (2019) and on analytic geometry (2020), and of Clausen and Scholze on complex geometry (2022); pyknotic sets (Barwick and Haine, 2019), a variant built on the same site; the completion of the liquid tensor experiment in July 2022; light condensed sets and the course on analytic stacks of Clausen and Scholze (2023 to 2024); condensed sets, light condensed sets and solid modules in Mathlib.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Condensed` (`Light`, `Solid.lean`, `Discrete`), `Mathlib/Topology/Category` (`Profinite`, `LightProfinite`, `Stonean`), `Mathlib/CategoryTheory/Sites`. The milestone was proved in Lean 3 by the liquid tensor experiment and ported in part.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
