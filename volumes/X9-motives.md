# X9 Motives

[Awesome Math 3.0](../README.md) / [Frontiers](../shelves/X-frontiers.md) / X9

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [G19 Étale Cohomology](../volumes/G19-etale-cohomology.md), [A13 Algebraic K-Theory](../volumes/A13-algebraic-k-theory.md).

## Why read it

Grothendieck asked for a universal cohomology theory through which all others factor. The full theory is still conjectural, but the parts that exist proved the Milnor and Bloch-Kato conjectures, compute stable homotopy groups of spheres and explain the numbers that appear as periods. It joins algebraic geometry, K-theory and number theory.

**Milestone.** Voevodsky's proof of the Milnor conjecture: for a field $k$ of characteristic not 2, the norm residue map $K^M_n(k)/2 \to H^n_{\text{et}}(k, \mathbb{Z}/2)$ is an isomorphism for all $n$.

## Chapters in the plan

1 Weil cohomology theories; 2 Pure motives; 3 Grothendieck's standard conjectures; 4 Mixed motives as a conjectural theory; 5 Bloch's higher Chow groups and motivic cohomology; 6 $\mathbb{A}^1$-homotopy theory (Morel-Voevodsky); 7 Voevodsky's triangulated category of motives; 8 Voevodsky's proof of the Milnor conjecture, in outline; 9 The Bloch-Kato conjecture: the structure of the proof by Rost and Voevodsky; 10 Periods (Kontsevich-Zagier) and mixed Tate motives.

## Sources in the plan

Mazza, Voevodsky and Weibel, Lecture Notes on Motivic Cohomology (2006); André, Une introduction aux motifs (2004); Morel and Voevodsky, $\mathbb{A}^1$-homotopy theory of schemes, Publ. IHES (1999).

### Recent research in the plan

Voevodsky's proof of the Bloch-Kato conjecture (2011); Brown's theorem that the motivic multiple zeta values span the periods of mixed Tate motives over $\mathbb{Z}$ (2012); the book of Cisinski and Déglise on triangulated categories of mixed motives (2019); the computation of stable homotopy groups of spheres through motivic homotopy theory (Isaksen, Wang and Xu); norms in motivic homotopy theory (Bachmann and Hoyois, 2021); motivic infinite loop spaces (Elmanto, Hoyois, Khan, Sosnilo and Yakerson, 2021); the standard conjectures, open.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/AlgebraicGeometry/Sites` (`Etale.lean`, `ElladicCohomology.lean`), `Mathlib/AlgebraicGeometry`. Motives and Milnor K-theory are not in Mathlib; the milestone is stated with a written reason.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
