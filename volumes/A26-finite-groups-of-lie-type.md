# A26 Representations of Finite Groups of Lie Type

[Awesome Math 3.0](../README.md) / [Algebra](../shelves/A-algebra.md) / A26

Research. Status: planned. Size: 450 pages.

## Before and after

Read first: [A11 Algebraic Groups](../volumes/A11-algebraic-groups.md), [A15 Finite Group Theory](../volumes/A15-finite-group-theory.md), [G19 Étale Cohomology](../volumes/G19-etale-cohomology.md).

## Why read it

Most finite simple groups are groups of Lie type such as $\mathrm{SL}_n(\mathbb{F}_q)$. Deligne and Lusztig built their characters from the étale cohomology of varieties over finite fields. The great conjectures on the representations of all finite groups reduce to these groups, and two of them, McKay's and Brauer's height zero, were proved in 2024 in this way.

**Milestone.** The Deligne-Lusztig theorem (1976): every irreducible character of a finite reductive group $G^F$ occurs in some virtual character $R_T^\theta$, and the inner products of these characters are given by an explicit formula.

## Chapters in the plan

1 Finite groups of Lie type through Frobenius maps; 2 The Lang-Steinberg theorem; 3 BN-pairs and Harish-Chandra induction; 4 Cuspidal representations and Harish-Chandra series; 5 Iwahori-Hecke algebras; 6 Deligne-Lusztig varieties and their l-adic cohomology; 7 Deligne-Lusztig characters and the character formula; 8 Lusztig's Jordan decomposition of characters; 9 Unipotent characters; 10 Blocks, defect groups and Brauer's main theorems; 11 Broué's abelian defect group conjecture; 12 The local-global conjectures and their reduction to simple groups.

## Sources in the plan

Digne and Michel, Representations of Finite Groups of Lie Type (2020); Geck and Malle, The Character Theory of Finite Groups of Lie Type (2020); Carter, Finite Groups of Lie Type (1985); Navarro, Character Theory and the McKay Conjecture (2018).

### Recent research in the plan

The proof of the McKay conjecture (Cabanes and Späth, 2024) after the reduction theorem of Isaacs, Malle and Navarro (2007); the proof of Brauer's height zero conjecture (Malle, Navarro, Schaeffer Fry and Tiep, 2024); Broué's conjecture for symmetric groups (Chuang and Rouquier, 2008) and derived equivalences from Deligne-Lusztig varieties (Bonnafé, Dat and Rouquier, 2017); the decomposition numbers of finite groups of Lie type in non-defining characteristic. As of December 2026 no refereed proof is known of the Alperin weight conjecture; a preprint of OpenAI of September 2026 claims a proof of its blockwise form.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support: `Mathlib/RepresentationTheory`, `Mathlib/FieldTheory/Finite`. Deligne-Lusztig theory is not in Mathlib.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
