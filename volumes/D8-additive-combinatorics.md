# D8 Additive Combinatorics

[Awesome Math 3.0](../README.md) / [Discrete mathematics](../shelves/D-discrete-mathematics.md) / D8

Graduate. Status: planned. Size: 400 pages.

## Before and after

Read first: [D7 Extremal Combinatorics](../volumes/D7-extremal-combinatorics.md), [N8 Fourier Analysis](../volumes/N8-fourier-analysis.md), [N16 Ergodic Theory](../volumes/N16-ergodic-theory.md), [A3 Groups](../volumes/A3-groups.md), [P5 Information Theory](../volumes/P5-information-theory.md).

Read next: [A24 Asymptotic Group Theory](../volumes/A24-asymptotic-group-theory.md), [D21 Higher-Order Fourier Analysis](../volumes/D21-higher-order-fourier-analysis.md).

## Why read it

If a set of integers has a small sumset, it must look like a progression; if it is dense, it must contain long progressions. This volume proves both kinds of theorem with Fourier analysis, graph theory and ergodic theory, and it ends with a theorem of 2023 whose proof was checked in Lean within weeks of its posting.

**Milestone.** The polynomial Freiman-Ruzsa theorem over F_2^n (Gowers, Green, Manners and Tao, 2023): if |A + A| is at most K|A|, then A is covered by at most 2K^12 cosets of a subgroup of size at most |A|.

## Chapters in the plan

1 Sumsets and the Cauchy-Davenport theorem; 2 The Plünnecke-Ruzsa inequalities and Ruzsa covering; 3 Approximate groups and the Balog-Szemerédi-Gowers theorem; 4 Fourier analysis on finite abelian groups; 5 Roth's theorem by density increment; 6 Behrend's construction; 7 Bogolyubov's lemma and Freiman's theorem; 8 The sum-product phenomenon; 9 Szemerédi's theorem from the hypergraph removal lemma; 10 Furstenberg's correspondence principle and multiple recurrence; 11 Gowers norms and the U^3 inverse theorem; 12 Entropy methods and the polynomial Freiman-Ruzsa theorem.

## Sources in the plan

Tao and Vu, Additive Combinatorics (2006); Zhao, Graph Theory and Additive Combinatorics (2023); Gowers, Green, Manners and Tao, On a conjecture of Marton (2023).

### Recent research in the plan

Bloom and Sisask (2020) broke the logarithmic barrier for Roth's theorem, and Kelley and Meka (2023) proved a quasi-polynomial bound for sets without three-term progressions. Gowers, Green, Manners and Tao proved the polynomial Freiman-Ruzsa conjecture over F_2^n and other groups of bounded torsion (2023), and a team led by Tao checked the proof in Lean in about three weeks. Leng, Sah and Sawhney (2024) gave the first quasi-polynomial inverse theorem for all Gowers norms and new bounds for Szemerédi's theorem. The sum-product exponent was raised past Solymosi's 4/3 (2009) by a series of small gains. The polynomial Freiman-Ruzsa conjecture over the integers is open.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Combinatorics/Additive` (`PluenneckeRuzsa.lean`, `CauchyDavenport.lean`, `FreimanHom.lean`, `ApproximateSubgroup.lean`, `Energy.lean`, `RuzsaCovering.lean`, `AP/Three/Behrend.lean`, `Corner/Roth.lean`), `Mathlib/Analysis/Fourier/FiniteAbelian`; the PFR proof is formalized in the separate project `teorth/pfr` on GitHub.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
