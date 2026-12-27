# D16 Pseudorandomness

This page in Vietnamese: [Tiếng Việt](../vi/volumes/D16-pseudorandomness.md).

[Awesome Math 3.0](../README.md) / [Discrete mathematics](../shelves/D-discrete-mathematics.md) / D16

Graduate. Status: planned. Size: 400 pages.

## Before and after

Read first: [D5 Coding Theory](../volumes/D5-coding-theory.md), [D14 Computational Complexity](../volumes/D14-computational-complexity.md).

Read next: [D22 Spectral Graph Theory and Expanders](../volumes/D22-spectral-graph-theory.md), [D25 Probabilistically Checkable Proofs](../volumes/D25-probabilistically-checkable-proofs.md).

## Why read it

Expander graphs, randomness extractors, list-decodable codes and pseudorandom generators look like four subjects, but they are one object seen four ways. This volume shows the link, and it uses expanders to settle a question about memory: you can decide whether two vertices of a graph are connected with logarithmic space.

**Milestone.** Reingold's theorem SL = L (2008): undirected s-t connectivity is decidable in deterministic logarithmic space, by the zig-zag product.

## Chapters in the plan

1 What randomness buys in computation; 2 Limited independence and small-bias spaces; 3 Expander graphs: spectral, vertex and edge expansion; 4 Random walks on expanders and error reduction; 5 Explicit expanders: Margulis graphs and the zig-zag product; 6 List-decodable codes as pseudorandom objects; 7 Randomness extractors; 8 Extractors from codes: Trevisan's construction; 9 Pseudorandom generators and the hybrid argument; 10 Hardness versus randomness: the Nisan-Wigderson generator; 11 Pseudorandom generators for space-bounded computation; 12 Undirected connectivity in logarithmic space.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Pseudorandomness](https://people.seas.harvard.edu/~salil/pseudorandomness/) - Salil P. Vadhan, 2012, article (free), Foundations and Trends in Theoretical Computer Science. [doi](https://doi.org/10.1561/0400000010). The main text of the volume, which treats expanders, extractors, list-decodable codes and pseudorandom generators as one subject, with exercises.
- [Locally testable codes with constant rate, distance, and locality](https://doi.org/10.1145/3519935.3520024) - Irit Dinur, Shai Evra and others, 2022, paper (free), Proceedings of the 54th Annual ACM SIGACT Symposium on Theory of Computing (STOC 2022). Builds the first locally testable codes with constant rate, distance and locality, from a two-dimensional left-right Cayley complex.
- [Explicit, almost optimal, epsilon-balanced codes](https://doi.org/10.1145/3055399.3055408) - Amnon Ta-Shma, 2017, paper, Proceedings of the 49th Annual ACM SIGACT Symposium on Theory of Computing (STOC 2017). Builds explicit small-bias codes with rate close to the optimal bound, by walks on expander graphs with a wide replacement product.
- [Explicit two-source extractors and resilient functions](https://doi.org/10.4007/annals.2019.189.3.1) - Eshan Chattopadhyay and David Zuckerman, 2019, article, Annals of Mathematics. Builds explicit extractors for two independent sources of polylogarithmic min-entropy from resilient functions, and from them explicit Ramsey graphs.

## Sources in the plan

Vadhan, Pseudorandomness (2012); Hoory, Linial and Wigderson, Expander graphs and their applications (Bull. Amer. Math. Soc., 2006).

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [Locally testable codes with constant rate, distance, and locality](https://doi.org/10.1145/3519935.3520024) - Irit Dinur, Shai Evra and others, 2022, paper (free), Proceedings of the 54th Annual ACM SIGACT Symposium on Theory of Computing (STOC 2022). Builds the first locally testable codes with constant rate, distance and locality, from a two-dimensional left-right Cayley complex.

### Recent research in the plan

Chattopadhyay and Zuckerman (2016) built explicit two-source extractors for polylogarithmic min-entropy and, from them, explicit Ramsey graphs far better than earlier ones; later work brought the entropy close to optimal. Ta-Shma (2017) built explicit small-bias codes of near-optimal rate. Locally testable codes with constant rate, distance and locality (2022) came from high-dimensional expanders and square Cayley complexes. Whether BPP = P without hardness assumptions is open. As of December 2026 no refereed proof is known of BPL = L; a preprint of OpenAI of September 2026 claims one.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Combinatorics/SimpleGraph/AdjMatrix.lean`, `Mathlib/Combinatorics/SimpleGraph/LapMatrix.lean`, `Mathlib/Analysis/Matrix/Spectrum.lean`; expanders, extractors and generators have little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
