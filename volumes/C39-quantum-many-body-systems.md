# C39 Quantum Many-Body Systems

[Awesome Math 3.0](../README.md) / [Computation and applications](../shelves/C-computation-and-applications.md) / C39

Research. Status: planned. Size: 450 pages.

## Before and after

Read first: [C19 Statistical Mechanics](../volumes/C19-statistical-mechanics.md), [N14 Operator Algebras](../volumes/N14-operator-algebras.md).

## Why read it

Matter is made of many quantum particles, and its properties (stability, condensation, superfluidity, topological order) are theorems about operators on huge tensor products. This volume treats Bose gases and quantum spin systems, the two areas where rigorous results are deepest.

**Milestone.** The Lee-Huang-Yang formula for the ground state energy of the dilute Bose gas (upper bound by Yau and Yin 2009; lower bound by Fournais and Solovej 2020).

## Chapters in the plan

1 Tensor products, symmetry and Fock space; 2 Stability of matter; 3 Second quantization; 4 Hartree and Hartree-Fock theory; 5 The dilute Bose gas and the Lee-Huang-Yang formula; 6 Bose-Einstein condensation in the Gross-Pitaevskii limit; 7 Bogoliubov theory; 8 Derivation of the Gross-Pitaevskii dynamics; 9 Quantum spin systems, C*-dynamics and KMS states; 10 Lieb-Robinson bounds and clustering; 11 Gapped phases, area laws and indices; 12 Open problems.

## Sources in the plan

Lieb and Seiringer, *The Stability of Matter in Quantum Mechanics* (2010); Lieb, Seiringer, Solovej and Yngvason, *The Mathematics of the Bose Gas and its Condensation* (2005); Bratteli and Robinson, *Operator Algebras and Quantum Statistical Mechanics I and II*; Naaijkens, *Quantum Spin Systems on Infinite Lattices* (2017).

### Recent research in the plan

Yau and Yin (2009) and Fournais and Solovej (2020) proved the Lee-Huang-Yang formula, and Basti, Cenatiempo and Schlein gave a second proof of the upper bound. Boccato, Brennecke, Cenatiempo and Schlein (2019) proved Bogoliubov theory in the Gross-Pitaevskii regime. Erdős, Schlein and Yau (2010) derived the Gross-Pitaevskii equation. Lewin, Nam and Rougerie (2014) derived Hartree theory from many-body ground states. Hastings (2007) proved the area law in one dimension. Hastings and Michalakis (2015) proved quantization of Hall conductance. Bachmann, Michalakis, Nachtergaele and Sims (2012) proved automorphic equivalence of gapped phases. Ogata defined an index for symmetry-protected phases in one dimension. Imbrie (2016) proved many-body localization for a spin chain under an assumption on level statistics. Cubitt, Perez-Garcia and Wolf (2015) proved that the spectral gap is undecidable. As of December 2026 no refereed proof is known of the Haldane conjecture, or of Bose-Einstein condensation at positive temperature in the thermodynamic limit. Preprints of OpenAI claim the conjecture for spin one (September 2026) and condensation for dilute hard spheres (October 2026).

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/CStarAlgebra` (`GelfandNaimarkSegal.lean`), `Mathlib/Analysis/VonNeumannAlgebra`; little support for many-body physics.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
