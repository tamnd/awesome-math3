# D26 Fine-Grained Complexity

[Awesome Math 3.0](../README.md) / [Discrete mathematics](../shelves/D-discrete-mathematics.md) / D26

Research. Status: planned. Size: 350 pages.

## Before and after

Read first: [D14 Computational Complexity](../volumes/D14-computational-complexity.md), [D15 Randomized Algorithms](../volumes/D15-randomized-algorithms.md).

## Why read it

P is too coarse for practice: an n^2 algorithm and an n^1.5 algorithm differ by a factor of a thousand on a million inputs. Fine-grained complexity asks for the exact exponent of each problem, proves the best algorithms (for flows and shortest paths, almost linear since 2022), and links the problems that resist improvement through a small set of conjectures.

**Milestone.** The subcubic equivalences of Vassilevska Williams and Williams (2010, J. ACM 2018): all-pairs shortest paths, negative triangle detection, the min-plus product and several other problems either all have truly subcubic algorithms or none does.

## Chapters in the plan

1 Exponents of problems: what is known; 2 Matrix multiplication as a black box: what the exponent omega gives (its theory is in A28); 3 Triangles and all-pairs shortest paths; 4 Shortest paths with negative weights in near-linear time; 5 Maximum flow in almost-linear time; 6 SETH and the orthogonal vectors problem; 7 Edit distance and longest common subsequence; 8 3SUM and its reductions in geometry; 9 Dynamic problems and the OMv conjecture; 10 Parameterized complexity and the exponential time hypothesis; 11 The subcubic equivalences.

## Sources in the plan

Vassilevska Williams, On some fine-grained questions in algorithms and complexity (Proc. ICM, 2018); Cygan and others, Parameterized Algorithms (2015).

### Recent research in the plan

Backurs and Indyk (2015) showed that edit distance has no strongly subquadratic algorithm unless SETH fails. Chen, Kyng, Liu, Peng, Probst Gutenberg and Sachdeva (2022) computed maximum flows in almost-linear time. Bernstein, Nanongkai and Wulff-Nilsen (2022) computed single-source shortest paths with negative weights in near-linear time. Duan, Mao, Mao, Shu and Yin (2025) broke the sorting barrier for directed single-source shortest paths. The bound on omega was lowered below 2.372 by work of 2023 and 2024. As of December 2026 no refereed proof settles whether omega = 2 or whether SETH holds. A preprint of OpenAI of October 2026 claims that ETH is false, and then SETH is false too. Another, of November 2026, claims omega = 9/4.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
