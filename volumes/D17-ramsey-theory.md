# D17 Ramsey Theory

This page in Vietnamese: [Tiếng Việt](../vi/volumes/D17-ramsey-theory.md).

[Awesome Math 3.0](../README.md) / [Discrete mathematics](../shelves/D-discrete-mathematics.md) / D17

Research. Status: planned. Size: 350 pages.

## Before and after

Read first: [D7 Extremal Combinatorics](../volumes/D7-extremal-combinatorics.md).

## Why read it

Ramsey's theorem says that complete disorder is impossible, but the size at which order must appear is one of the hardest questions in combinatorics. For 75 years the bound 4^k for the diagonal Ramsey number did not move by an exponential factor; this volume brings you to the 2023 proof that it does.

**Milestone.** The exponential improvement of the diagonal Ramsey bound (Campos, Griffiths, Morris and Sahasrabudhe, 2023): R(k, k) is at most (4 - epsilon)^k for some epsilon > 0, by the book algorithm.

## Chapters in the plan

1 From D1 to the open problems: the Erdős-Szekeres bound and Erdős's random bound; 2 Arithmetic Ramsey theory: van der Waerden, Hales-Jewett and Rado; 3 Small Ramsey numbers and computer searches; 4 Hypergraph Ramsey numbers and the stepping-up lemma; 5 Ramsey numbers of sparse graphs and the Burr-Erdős conjecture; 6 Ramsey multiplicity and Goodman's bound; 7 Multicolour Ramsey numbers; 8 R(3, k): the triangle-free process and Shearer's bound; 9 R(4, k) and pseudorandom constructions; 10 The random lower bound and why it has stood since 1947; 11 The book algorithm; 12 The exponential improvement of the diagonal bound.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Recent developments in graph Ramsey theory](https://doi.org/10.1017/cbo9781316106853.003) - David Conlon, Jacob Fox and others, 2015, chapter, Surveys in Combinatorics 2015. A survey of graph Ramsey theory, with classical and off-diagonal Ramsey numbers, Ramsey numbers of sparse graphs, induced and size Ramsey numbers and many open problems.
- [Lower bounds for multicolor Ramsey numbers](https://doi.org/10.1016/j.aim.2020.107528) - David Conlon and Asaf Ferber, 2021, article, Advances in Mathematics. Gives an exponential improvement of the lower bound for diagonal Ramsey numbers with three or more colors, from a coloring built over a finite field.
- [The asymptotics of r(4,t)](https://doi.org/10.4007/annals.2024.199.2.8) - Sam Mattheus and Jacques Verstraete, 2024, article, Annals of Mathematics. Proves that r(4,t) grows as t cubed up to logarithmic factors, with random subgraphs of a graph built from the Hermitian unital.

## Sources in the plan

Graham, Rothschild and Spencer, Ramsey Theory (2nd ed., 1990); Conlon, Fox and Sudakov, Recent developments in graph Ramsey theory (Surveys in Combinatorics, 2015); Campos, Griffiths, Morris and Sahasrabudhe, An exponential improvement for diagonal Ramsey (2023).

## People

The people whose works this volume cites most, and the people chosen for it.

- **David Conlon** - Volumes: [D7](../volumes/D7-extremal-combinatorics.md), [D17](../volumes/D17-ramsey-theory.md). Cited works: 10.

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [The asymptotics of r(4,t)](https://doi.org/10.4007/annals.2024.199.2.8) - Sam Mattheus and Jacques Verstraete, 2024, article, Annals of Mathematics. Proves that r(4,t) grows as t cubed up to logarithmic factors, with random subgraphs of a graph built from the Hermitian unital.
- [Lower bounds for multicolor Ramsey numbers](https://doi.org/10.1016/j.aim.2020.107528) - David Conlon and Asaf Ferber, 2021, article, Advances in Mathematics. Gives an exponential improvement of the lower bound for diagonal Ramsey numbers with three or more colors, from a coloring built over a finite field.

### Recent research in the plan

Campos, Griffiths, Morris and Sahasrabudhe (2023) proved R(k, k) at most (4 - epsilon)^k, and later work in 2024 raised epsilon. Mattheus and Verstraete (2024) proved that R(4, t) grows as t^3 up to logarithmic factors. Conlon and Ferber (2021) improved the lower bound for multicolour diagonal Ramsey numbers, with further gains by Wigderson and by Sawin. Lee (2017) proved the Burr-Erdős conjecture on graphs of bounded degeneracy. For R(3, k) the triangle-free process (Bohman and Keevash; Fiz Pontiveros, Griffiths and Morris) gave a lower bound within a factor 4 of Shearer's upper bound. Angeltveit and McKay (2024) proved R(5, 5) at most 46 by computer. The lower bound sqrt(2)^k for R(k, k) has not been improved by an exponential factor since Erdős (1947).

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Combinatorics/HalesJewett.lean`, `Mathlib/Combinatorics/Hindman.lean`, `Mathlib/Combinatorics/SimpleGraph/Coloring/EdgeLabeling.lean`; graph Ramsey numbers have little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
