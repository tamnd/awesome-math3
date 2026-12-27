# P19 Modern Coding Theory

This page in Vietnamese: [Tiếng Việt](../vi/volumes/P19-modern-coding-theory.md).

[Awesome Math 3.0](../README.md) / [Probability and statistics](../shelves/P-probability-and-statistics.md) / P19

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [P5 Information Theory](../volumes/P5-information-theory.md), [D5 Coding Theory](../volumes/D5-coding-theory.md).

## Why read it

Shannon proved that capacity is reachable but gave no practical code. This volume shows the codes that close the gap (LDPC codes with belief propagation, spatially coupled codes and polar codes), the codes that can be read or tested from a few symbols, and the quantum codes found in 2022.

**Milestone.** Polar codes achieve capacity (Arıkan, 2009): channel polarization turns n uses of a binary symmetric memoryless channel into channels that are almost perfect or almost useless, which gives capacity-achieving codes with encoding and decoding in O(n log n) time.

## Start here

The books that most chapters of this volume cite.

- [Essential Coding Theory](https://cse.buffalo.edu/faculty/atri/courses/coding-theory/book/) - Venkatesan Guruswami, Atri Rudra and others, 2025, book (free). A free draft textbook on codes from the combinatorial and algorithmic view, with bounds, Reed-Solomon codes, list decoding, concatenation, expander codes and local decoding.
- [Modern Coding Theory](https://doi.org/10.1017/CBO9780511791338) - Tom Richardson and Rüdiger Urbanke, 2008, book, Cambridge University Press. A text on LDPC and turbo codes under iterative decoding, with density evolution, EXIT charts and threshold computations on the erasure and general channels.

## Chapters in the plan

1 Capacity revisited and the gap to practical codes; 2 Factor graphs and belief propagation; 3 LDPC codes on the erasure channel and density evolution; 4 Thresholds and EXIT charts; 5 Spatial coupling and threshold saturation; 6 Finite blocklength and the normal approximation; 7 List decoding to capacity: folded Reed-Solomon codes; 8 Locally decodable and locally testable codes; 9 Quantum error correction and good quantum LDPC codes; 10 Reed-Muller codes and symmetry; 11 Channel polarization; 12 Polar codes achieve capacity.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Essential Coding Theory](https://cse.buffalo.edu/faculty/atri/courses/coding-theory/book/) - Venkatesan Guruswami, Atri Rudra and others, 2025, book (free). A free draft textbook on codes from the combinatorial and algorithmic view, with bounds, Reed-Solomon codes, list decoding, concatenation, expander codes and local decoding.
- [Modern Coding Theory](https://doi.org/10.1017/CBO9780511791338) - Tom Richardson and Rüdiger Urbanke, 2008, book, Cambridge University Press. A text on LDPC and turbo codes under iterative decoding, with density evolution, EXIT charts and threshold computations on the erasure and general channels.
- [Asymptotically good Quantum and locally testable classical LDPC codes](https://doi.org/10.1145/3519935.3520017) - Pavel Panteleev and Gleb Kalachev, 2022, paper (free), Proceedings of the 54th Annual ACM SIGACT Symposium on Theory of Computing. Constructs quantum LDPC codes with linear dimension and distance and classical LDPC codes that are locally testable with constant rate, distance and locality.

## Sources in the plan

Richardson and Urbanke, Modern Coding Theory (2008); Guruswami, Rudra and Sudan, Essential Coding Theory (book draft, 2023); Arıkan, Channel polarization (IEEE Trans. Inform. Theory, 2009).

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [Asymptotically good Quantum and locally testable classical LDPC codes](https://doi.org/10.1145/3519935.3520017) - Pavel Panteleev and Gleb Kalachev, 2022, paper (free), Proceedings of the 54th Annual ACM SIGACT Symposium on Theory of Computing. Constructs quantum LDPC codes with linear dimension and distance and classical LDPC codes that are locally testable with constant rate, distance and locality.

### Recent research in the plan

Kudekar, Richardson and Urbanke (2013) proved that spatially coupled LDPC codes reach capacity under belief propagation. Guruswami and Rudra (2008) list decoded folded Reed-Solomon codes to capacity, and Brakensiek, Gopi and Makam (2023) proved that generic Reed-Solomon codes do so too. Reed-Muller codes reach capacity on binary symmetric memoryless channels (Abbe and Sandon, 2023). Panteleev and Kalachev (2022) built good quantum LDPC codes, with later constructions by Leverrier and Zémor. Alrabiah, Guruswami, Kothari and Manohar (2023) proved a near-cubic lower bound for 3-query locally decodable codes. The right length of locally decodable codes with a constant number of queries is open.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/InformationTheory/Hamming.lean`; modern codes have little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
