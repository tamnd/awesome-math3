# X6 Condensed Mathematics

[Awesome Math 3.0](../README.md) / [Frontiers](../shelves/X-frontiers.md) / X6

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [A10 Homological Algebra](../volumes/A10-homological-algebra.md), [N7 Functional Analysis](../volumes/N7-functional-analysis.md), [G13 Schemes](../volumes/G13-schemes.md).

## Why read it

Topological abelian groups do not form an abelian category, so homological algebra and functional analysis never fit together. Clausen and Scholze replace topological spaces by condensed sets, which fixes this, and then build analytic geometry over the real numbers and the $p$-adic numbers on one footing. Its central theorem was the first research result checked in Lean within two years.

**Milestone.** The main theorem of liquid vector spaces (Clausen and Scholze), checked in Lean by the liquid tensor experiment in 2022: for $0 < p' < p \leq 1$, a profinite set $S$ and a $p$-Banach space $V$, $\operatorname{Ext}^i(\mathcal{M}_{p'}(S), V) = 0$ for all $i \geq 1$.

## Chapters in the plan

1 What goes wrong with topological abelian groups; 2 Profinite sets and extremally disconnected sets; 3 Condensed sets; 4 Condensed abelian groups and their homological algebra; 5 Solid modules; 6 Liquid vector spaces; 7 The liquid tensor experiment (Lean, completed in 2022); 8 Analytic rings; 9 Light condensed sets; 10 A first look at analytic stacks.

## Sources in the plan

Scholze, Lectures on Condensed Mathematics (2019); Scholze, Lectures on Analytic Geometry (2020); Clausen and Scholze, Condensed Mathematics and Complex Geometry (lecture notes, 2022).

### Recent research in the plan

The lectures of Scholze on condensed mathematics (2019) and on analytic geometry (2020), and of Clausen and Scholze on complex geometry (2022); pyknotic sets (Barwick and Haine, 2019), a variant built on the same site; the completion of the liquid tensor experiment in July 2022; light condensed sets and the course on analytic stacks of Clausen and Scholze (2023 to 2024); condensed sets, light condensed sets and solid modules in Mathlib.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Condensed` (`Light`, `Solid.lean`, `Discrete`), `Mathlib/Topology/Category` (`Profinite`, `LightProfinite`, `Stonean`), `Mathlib/CategoryTheory/Sites`. The milestone was proved in Lean 3 by the liquid tensor experiment and ported in part.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
