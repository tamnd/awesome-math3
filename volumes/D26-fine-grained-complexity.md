# D26 Fine-Grained Complexity

This page in Vietnamese: [Tiếng Việt](../vi/volumes/D26-fine-grained-complexity.md).

[Awesome Math 3.0](../README.md) / [Discrete mathematics](../shelves/D-discrete-mathematics.md) / D26

Research. Status: planned. Size: 350 pages.

## Before and after

Read first: [D14 Computational Complexity](../volumes/D14-computational-complexity.md), [D15 Randomized Algorithms](../volumes/D15-randomized-algorithms.md).

## Why read it

P is too coarse for practice: an n^2 algorithm and an n^1.5 algorithm differ by a factor of a thousand on a million inputs. Fine-grained complexity asks for the exact exponent of each problem, proves the best algorithms (for flows and shortest paths, almost linear since 2022), and links the problems that resist improvement through a small set of conjectures.

**Milestone.** The subcubic equivalences of Vassilevska Williams and Williams (2010, J. ACM 2018): all-pairs shortest paths, negative triangle detection, the min-plus product and several other problems either all have truly subcubic algorithms or none does.

## Start here

The books that most chapters of this volume cite.

- [Parameterized Algorithms](https://parameterized-algorithms.mimuw.edu.pl/) - Marek Cygan, Fedor V. Fomin and others, 2015, book (free), Springer. [doi](https://doi.org/10.1007/978-3-319-21275-3). A graduate text on parameterized algorithms, with kernels, treewidth, important separators and algebraic methods, and lower bounds under ETH and SETH, free as a PDF from the authors.

## Chapters in the plan

1 Exponents of problems: what is known; 2 Matrix multiplication as a black box: what the exponent omega gives (its theory is in A28); 3 Triangles and all-pairs shortest paths; 4 Shortest paths with negative weights in near-linear time; 5 Maximum flow in almost-linear time; 6 SETH and the orthogonal vectors problem; 7 Edit distance and longest common subsequence; 8 3SUM and its reductions in geometry; 9 Dynamic problems and the OMv conjecture; 10 Parameterized complexity and the exponential time hypothesis; 11 The subcubic equivalences.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Parameterized Algorithms](https://parameterized-algorithms.mimuw.edu.pl/) - Marek Cygan, Fedor V. Fomin and others, 2015, book (free), Springer. [doi](https://doi.org/10.1007/978-3-319-21275-3). A graduate text on parameterized algorithms, with kernels, treewidth, important separators and algebraic methods, and lower bounds under ETH and SETH, free as a PDF from the authors.
- [Edit Distance Cannot Be Computed in Strongly Subquadratic Time (Unless SETH is False)](https://doi.org/10.1137/15M1053128) - Arturs Backurs and Piotr Indyk, 2018, article (free), SIAM Journal on Computing. Reduces satisfiability to edit distance and shows that a strongly subquadratic algorithm for edit distance would refute the Strong Exponential Time Hypothesis.
- [Negative-Weight Single-Source Shortest Paths in Near-linear Time](https://doi.org/10.1109/FOCS54457.2022.00063) - Aaron Bernstein, Danupon Nanongkai and others, 2022, paper (free), 2022 IEEE 63rd Annual Symposium on Foundations of Computer Science (FOCS). A combinatorial algorithm for single-source shortest paths with negative integer weights in near-linear time, by a graph decomposition and elementary combinatorial tools.
- [Subcubic Equivalences Between Path, Matrix, and Triangle Problems](https://doi.org/10.1145/3186893) - Virginia Vassilevska Williams and R. Ryan Williams, 2018, article, Journal of the ACM. Proves that all-pairs shortest paths, negative triangle detection, min-plus product and several other problems either all have truly subcubic algorithms or none does, the milestone of the volume.
- [On some fine-grained questions in algorithms and complexity](https://doi.org/10.1142/9789813272880_0188) - Virginia Vassilevska Williams, 2019, paper, Proceedings of the International Congress of Mathematicians (ICM 2018). A survey of fine-grained complexity that covers SETH, the 3SUM and APSP hypotheses, the reductions between them and the conditional lower bounds they give.

## Sources in the plan

Vassilevska Williams, On some fine-grained questions in algorithms and complexity (Proc. ICM, 2018); Cygan and others, Parameterized Algorithms (2015).

## People

The people whose works this volume cites most, and the people chosen for it.

- **Virginia Vassilevska Williams** - Volumes: [A2](../volumes/A2-advanced-linear-algebra.md), [A28](../volumes/A28-tensor-rank.md), [D26](../volumes/D26-fine-grained-complexity.md). Cited works: 6.

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [Negative-Weight Single-Source Shortest Paths in Near-linear Time](https://doi.org/10.1109/FOCS54457.2022.00063) - Aaron Bernstein, Danupon Nanongkai and others, 2022, paper (free), 2022 IEEE 63rd Annual Symposium on Foundations of Computer Science (FOCS). A combinatorial algorithm for single-source shortest paths with negative integer weights in near-linear time, by a graph decomposition and elementary combinatorial tools.

### Recent research in the plan

Backurs and Indyk (2015) showed that edit distance has no strongly subquadratic algorithm unless SETH fails. Chen, Kyng, Liu, Peng, Probst Gutenberg and Sachdeva (2022) computed maximum flows in almost-linear time. Bernstein, Nanongkai and Wulff-Nilsen (2022) computed single-source shortest paths with negative weights in near-linear time. Duan, Mao, Mao, Shu and Yin (2025) broke the sorting barrier for directed single-source shortest paths. The bound on omega was lowered below 2.372 by work of 2023 and 2024. As of December 2026 no refereed proof settles whether omega = 2 or whether SETH holds. A preprint of OpenAI of October 2026 claims that ETH is false, and then SETH is false too. Another, of November 2026, claims omega = 9/4.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
