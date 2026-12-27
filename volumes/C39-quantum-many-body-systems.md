# C39 Quantum Many-Body Systems

This page in Vietnamese: [Tiếng Việt](../vi/volumes/C39-quantum-many-body-systems.md).

[Awesome Math 3.0](../README.md) / [Computation and applications](../shelves/C-computation-and-applications.md) / C39

Research. Status: planned. Size: 450 pages.

## Before and after

Read first: [C19 Statistical Mechanics](../volumes/C19-statistical-mechanics.md), [N14 Operator Algebras](../volumes/N14-operator-algebras.md).

## Why read it

Matter is made of many quantum particles, and its properties (stability, condensation, superfluidity, topological order) are theorems about operators on huge tensor products. This volume treats Bose gases and quantum spin systems, the two areas where rigorous results are deepest.

**Milestone.** The Lee-Huang-Yang formula for the ground state energy of the dilute Bose gas (upper bound by Yau and Yin 2009; lower bound by Fournais and Solovej 2020).

## Start here

The books that most chapters of this volume cite.

- [Quantum Spin Systems on Infinite Lattices](https://doi.org/10.1007/978-3-319-51458-1) - Pieter Naaijkens, 2017, book (free), Springer. A short course on infinite quantum spin systems, with quasi-local algebras, KMS and ground states, Lieb-Robinson bounds and the superselection sectors of the toric code; the arXiv notes are an earlier version.
- [The Mathematics of the Bose Gas and its Condensation](https://doi.org/10.1007/b137508) - Elliott H. Lieb, Robert Seiringer and others, 2005, book (free), Birkhäuser. Lecture notes on the dilute Bose gas, with the ground state energy in two and three dimensions, the Gross-Pitaevskii limit and Bose-Einstein condensation in traps.
- [Operator Algebras and Quantum Statistical Mechanics 2](https://doi.org/10.1007/978-3-662-03444-6) - Ola Bratteli and Derek W. Robinson, 1997, book, Springer. The second volume, on infinite quantum systems, with KMS states, stability and equilibrium, and models such as quantum spin systems and the ideal Bose and Fermi gases.
- [Operator Algebras and Quantum Statistical Mechanics 1](https://doi.org/10.1007/978-3-662-02520-8) - Ola Bratteli and Derek W. Robinson, 1987, book, Springer. The first volume of a treatise on operator algebras for quantum statistical mechanics, with C*- and von Neumann algebras, states, symmetry groups and the decomposition of states.

## Chapters in the plan

1 Tensor products, symmetry and Fock space; 2 Stability of matter; 3 Second quantization; 4 Hartree and Hartree-Fock theory; 5 The dilute Bose gas and the Lee-Huang-Yang formula; 6 Bose-Einstein condensation in the Gross-Pitaevskii limit; 7 Bogoliubov theory; 8 Derivation of the Gross-Pitaevskii dynamics; 9 Quantum spin systems, C*-dynamics and KMS states; 10 Lieb-Robinson bounds and clustering; 11 Gapped phases, area laws and indices; 12 Open problems.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [The Mathematics of the Bose Gas and its Condensation](https://doi.org/10.1007/b137508) - Elliott H. Lieb, Robert Seiringer and others, 2005, book (free), Birkhäuser. Lecture notes on the dilute Bose gas, with the ground state energy in two and three dimensions, the Gross-Pitaevskii limit and Bose-Einstein condensation in traps.
- [Quantum Spin Systems on Infinite Lattices](https://doi.org/10.1007/978-3-319-51458-1) - Pieter Naaijkens, 2017, book (free), Springer. A short course on infinite quantum spin systems, with quasi-local algebras, KMS and ground states, Lieb-Robinson bounds and the superselection sectors of the toric code; the arXiv notes are an earlier version.
- [Operator Algebras and Quantum Statistical Mechanics 1](https://doi.org/10.1007/978-3-662-02520-8) - Ola Bratteli and Derek W. Robinson, 1987, book, Springer. The first volume of a treatise on operator algebras for quantum statistical mechanics, with C*- and von Neumann algebras, states, symmetry groups and the decomposition of states.
- [Operator Algebras and Quantum Statistical Mechanics 2](https://doi.org/10.1007/978-3-662-03444-6) - Ola Bratteli and Derek W. Robinson, 1997, book, Springer. The second volume, on infinite quantum systems, with KMS states, stability and equilibrium, and models such as quantum spin systems and the ideal Bose and Fermi gases.

## Sources in the plan

Lieb and Seiringer, *The Stability of Matter in Quantum Mechanics* (2010); Lieb, Seiringer, Solovej and Yngvason, *The Mathematics of the Bose Gas and its Condensation* (2005); Bratteli and Robinson, *Operator Algebras and Quantum Statistical Mechanics I and II*; Naaijkens, *Quantum Spin Systems on Infinite Lattices* (2017).

## People

The people whose works this volume cites most, and the people chosen for it.

- **Derek W. Robinson** - Volumes: [C39](../volumes/C39-quantum-many-body-systems.md). Cited works: 2.
- **Ola Bratteli** - Volumes: [C39](../volumes/C39-quantum-many-body-systems.md). Cited works: 2.

### Recent research in the plan

Yau and Yin (2009) and Fournais and Solovej (2020) proved the Lee-Huang-Yang formula, and Basti, Cenatiempo and Schlein gave a second proof of the upper bound. Boccato, Brennecke, Cenatiempo and Schlein (2019) proved Bogoliubov theory in the Gross-Pitaevskii regime. Erdős, Schlein and Yau (2010) derived the Gross-Pitaevskii equation. Lewin, Nam and Rougerie (2014) derived Hartree theory from many-body ground states. Hastings (2007) proved the area law in one dimension. Hastings and Michalakis (2015) proved quantization of Hall conductance. Bachmann, Michalakis, Nachtergaele and Sims (2012) proved automorphic equivalence of gapped phases. Ogata defined an index for symmetry-protected phases in one dimension. Imbrie (2016) proved many-body localization for a spin chain under an assumption on level statistics. Cubitt, Perez-Garcia and Wolf (2015) proved that the spectral gap is undecidable. As of December 2026 no refereed proof is known of the Haldane conjecture, or of Bose-Einstein condensation at positive temperature in the thermodynamic limit. Preprints of OpenAI claim the conjecture for spin one (September 2026) and condensation for dilute hard spheres (October 2026).

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/CStarAlgebra` (`GelfandNaimarkSegal.lean`), `Mathlib/Analysis/VonNeumannAlgebra`; little support for many-body physics.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
