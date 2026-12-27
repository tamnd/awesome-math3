# N19 Microlocal Analysis

[Awesome Math 3.0](../README.md) / [Analysis](../shelves/N-analysis.md) / N19

Graduate. Status: planned. Size: 400 pages.

## Before and after

Read first: [N11 Elliptic Equations](../volumes/N11-elliptic-equations.md), [N13 Harmonic Analysis](../volumes/N13-harmonic-analysis.md), [G4 Manifolds](../volumes/G4-manifolds.md).

Read next: [N28 Index Theory](../volumes/N28-index-theory.md), [N40 Inverse Problems](../volumes/N40-inverse-problems.md), [N48 Quantum Chaos and Scattering Resonances](../volumes/N48-quantum-chaos-scattering-resonances.md), [C42 Electromagnetic Waves and Photonics](../volumes/C42-electromagnetic-waves-and-photonics.md).

## Why read it

Microlocal analysis studies functions in position and frequency at once. It tells you where and in which direction a solution of a PDE is singular, and it links waves to the rays of geometric optics. It is the standard tool of spectral geometry, scattering theory and general relativity.

**Milestone.** Hörmander's theorem on propagation of singularities: the wave front set of a solution of a real principal type equation is invariant under the bicharacteristic flow.

## Chapters in the plan

1 Distributions and the wave front set; 2 Oscillatory integrals; 3 Pseudodifferential operators on ℝ^n; 4 Symbol calculus and L^2 boundedness; 5 Elliptic regularity and parametrices; 6 Pseudodifferential operators on manifolds; 7 Fourier integral operators; 8 Propagation of singularities; 9 Semiclassical analysis; 10 WKB approximation and Lagrangian distributions; 11 The Weyl law for eigenvalues on a compact manifold; 12 Egorov's theorem and the quantum-classical correspondence.

## Sources in the plan

Hörmander, *The Analysis of Linear Partial Differential Operators* I to IV (1983 to 1985); Zworski, *Semiclassical Analysis* (2012); Grigis and Sjöstrand, *Microlocal Analysis for Differential Operators* (1994).

### Recent research in the plan

Vasy (Inventiones, 2013) gave a microlocal theory of the wave equation on asymptotically hyperbolic and Kerr-de Sitter spaces. Hintz and Vasy (Acta Mathematica, 2018) proved the nonlinear stability of slowly rotating Kerr-de Sitter black holes. Dyatlov and Zworski (2016) proved the meromorphic continuation of Ruelle zeta functions with microlocal methods.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/Distribution` (`Distribution.lean`, `TemperedDistribution.lean`, `TestFunction.lean`, `FourierMultiplier.lean`); little support for pseudodifferential operators.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
