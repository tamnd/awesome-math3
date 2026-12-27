# C38 Quantum Computation

This page in Vietnamese: [Tiếng Việt](../vi/volumes/C38-quantum-computation.md).

[Awesome Math 3.0](../README.md) / [Computation and applications](../shelves/C-computation-and-applications.md) / C38

Research. Status: planned. Size: 450 pages.

## Before and after

Read first: [C14 Quantum Mechanics](../volumes/C14-quantum-mechanics.md), [D5 Coding Theory](../volumes/D5-coding-theory.md), [D14 Computational Complexity](../volumes/D14-computational-complexity.md).

## Why read it

A quantum computer can factor integers and simulate physics faster than any known classical method, but only if errors are corrected. This volume treats quantum information, the main algorithms, quantum complexity, and the theory of quantum error correction up to the good quantum LDPC codes of 2022.

**Milestone.** The existence of good quantum LDPC codes, with constant rate and linear distance (Panteleev and Kalachev 2022; Leverrier and Zémor 2022).

## Start here

The books that most chapters of this volume cite.

- [The Theory of Quantum Information](https://cs.uwaterloo.ca/~watrous/TQI/) - John Watrous, 2018, book (free), Cambridge University Press. [doi](https://doi.org/10.1017/9781316848142). A rigorous text on quantum states, channels, measurements, entropy and entanglement, with a manuscript free from the author.

## Chapters in the plan

1 Qubits, gates and circuits; 2 Density operators, channels and measurement; 3 Entanglement, Bell's theorem and Tsirelson's bound; 4 The quantum Fourier transform, phase estimation and Shor's algorithm; 5 Grover's algorithm and its optimality; 6 Hamiltonian simulation and the quantum singular value transform; 7 BQP, QMA and the local Hamiltonian problem; 8 The Knill-Laflamme conditions and stabilizer codes; 9 CSS codes, the toric code and surface codes; 10 The threshold theorem; 11 Quantum LDPC codes from chain complexes; 12 Good quantum LDPC codes.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [The Theory of Quantum Information](https://cs.uwaterloo.ca/~watrous/TQI/) - John Watrous, 2018, book (free), Cambridge University Press. [doi](https://doi.org/10.1017/9781316848142). A rigorous text on quantum states, channels, measurements, entropy and entanglement, with a manuscript free from the author.
- [Quantum Low-Density Parity-Check Codes](https://doi.org/10.1103/PRXQuantum.2.040101) - Nikolas P. Breuckmann and Jens Niklas Eberhardt, 2021, article (free), PRX Quantum. A survey of quantum LDPC codes, from hypergraph and fiber bundle products to the constructions that led to good codes with constant rate and linear distance.

## Sources in the plan

Nielsen and Chuang, *Quantum Computation and Quantum Information* (10th anniversary edition, 2010); Watrous, *The Theory of Quantum Information* (2018); Breuckmann and Eberhardt, "Quantum low-density parity-check codes" (*PRX Quantum*, 2021).

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [Quantum Low-Density Parity-Check Codes](https://doi.org/10.1103/PRXQuantum.2.040101) - Nikolas P. Breuckmann and Jens Niklas Eberhardt, 2021, article (free), PRX Quantum. A survey of quantum LDPC codes, from hypergraph and fiber bundle products to the constructions that led to good codes with constant rate and linear distance.

### Recent research in the plan

Panteleev and Kalachev (2022) and Leverrier and Zémor (2022) built good quantum LDPC codes. Anshu, Breuckmann and Nirkhe (2023) proved the NLTS conjecture. Google reported quantum advantage on random circuit sampling (2019) and surface code memory below threshold (2024). Ji, Natarajan, Vidick, Wright and Yuen (2020) proved MIP* = RE, which refutes Connes' embedding conjecture. Regev (2023) gave a factoring circuit with fewer gates than Shor's. Raz and Tal (2019) gave an oracle separation of BQP and PH. Mahadev (2018) gave classical verification of quantum computation. Gilyén, Su, Low and Wiebe (2019) introduced the quantum singular value transform, and Tang (2019) dequantized recommendation systems. Bravyi, Gosset and König (2018) proved an unconditional advantage for shallow circuits. The quantum PCP conjecture is open.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/CStarAlgebra/CompletelyPositiveMap.lean`, `Mathlib/Analysis/InnerProductSpace/TensorProduct.lean`, `Mathlib/InformationTheory/Hamming.lean`; no qubits or quantum codes.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
