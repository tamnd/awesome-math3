# N19 Microlocal Analysis

This page in Vietnamese: [Tiếng Việt](../vi/volumes/N19-microlocal-analysis.md).

[Awesome Math 3.0](../README.md) / [Analysis](../shelves/N-analysis.md) / N19

Graduate. Status: planned. Size: 400 pages.

## Before and after

Read first: [N11 Elliptic Equations](../volumes/N11-elliptic-equations.md), [N13 Harmonic Analysis](../volumes/N13-harmonic-analysis.md), [G4 Manifolds](../volumes/G4-manifolds.md).

Read next: [N28 Index Theory](../volumes/N28-index-theory.md), [N40 Inverse Problems](../volumes/N40-inverse-problems.md), [N48 Quantum Chaos and Scattering Resonances](../volumes/N48-quantum-chaos-scattering-resonances.md), [C42 Electromagnetic Waves and Photonics](../volumes/C42-electromagnetic-waves-and-photonics.md).

## Why read it

Microlocal analysis studies functions in position and frequency at once. It tells you where and in which direction a solution of a PDE is singular, and it links waves to the rays of geometric optics. It is the standard tool of spectral geometry, scattering theory and general relativity.

**Milestone.** Hörmander's theorem on propagation of singularities: the wave front set of a solution of a real principal type equation is invariant under the bicharacteristic flow.

## Start here

The books that most chapters of this volume cite.

- [Semiclassical Analysis](https://doi.org/10.1090/gsm/138) - Maciej Zworski, 2012, book, American Mathematical Society. A graduate text on semiclassical quantization, with the stationary phase method, the symbol calculus, Egorov's theorem, quantum ergodicity and the Weyl law for the number of eigenvalues.
- [The Analysis of Linear Partial Differential Operators IV: Fourier Integral Operators](https://doi.org/10.1007/978-3-642-00136-9) - Lars Hörmander, 2009, book, Springer. The fourth volume treats Lagrangian distributions, Fourier integral operators, the spectral asymptotics of elliptic operators and the solvability of operators of principal type; this edition reprints the 1985 text.
- [The Analysis of Linear Partial Differential Operators III: Pseudo-Differential Operators](https://doi.org/10.1007/978-3-540-49938-1) - Lars Hörmander, 2007, book, Springer. The third volume, on the calculus of pseudodifferential operators, elliptic boundary problems, symplectic geometry and the propagation of singularities; this edition reprints the 1985 text.
- [Microlocal Analysis for Differential Operators: An Introduction](https://doi.org/10.1017/CBO9780511721441) - Alain Grigis and Johannes Sjöstrand, 1994, book, Cambridge University Press. A short introduction to pseudodifferential operators with a small parameter, the wave front set, the propagation of singularities and the WKB method for eigenvalues.

## Chapters in the plan

1 Distributions and the wave front set; 2 Oscillatory integrals; 3 Pseudodifferential operators on ℝ^n; 4 Symbol calculus and L^2 boundedness; 5 Elliptic regularity and parametrices; 6 Pseudodifferential operators on manifolds; 7 Fourier integral operators; 8 Propagation of singularities; 9 Semiclassical analysis; 10 WKB approximation and Lagrangian distributions; 11 The Weyl law for eigenvalues on a compact manifold; 12 Egorov's theorem and the quantum-classical correspondence.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Microlocal Analysis for Differential Operators: An Introduction](https://doi.org/10.1017/CBO9780511721441) - Alain Grigis and Johannes Sjöstrand, 1994, book, Cambridge University Press. A short introduction to pseudodifferential operators with a small parameter, the wave front set, the propagation of singularities and the WKB method for eigenvalues.
- [The Analysis of Linear Partial Differential Operators III: Pseudo-Differential Operators](https://doi.org/10.1007/978-3-540-49938-1) - Lars Hörmander, 2007, book, Springer. The third volume, on the calculus of pseudodifferential operators, elliptic boundary problems, symplectic geometry and the propagation of singularities; this edition reprints the 1985 text.
- [The Analysis of Linear Partial Differential Operators IV: Fourier Integral Operators](https://doi.org/10.1007/978-3-642-00136-9) - Lars Hörmander, 2009, book, Springer. The fourth volume treats Lagrangian distributions, Fourier integral operators, the spectral asymptotics of elliptic operators and the solvability of operators of principal type; this edition reprints the 1985 text.
- [Semiclassical Analysis](https://doi.org/10.1090/gsm/138) - Maciej Zworski, 2012, book, American Mathematical Society. A graduate text on semiclassical quantization, with the stationary phase method, the symbol calculus, Egorov's theorem, quantum ergodicity and the Weyl law for the number of eigenvalues.

## Sources in the plan

Hörmander, *The Analysis of Linear Partial Differential Operators* I to IV (1983 to 1985); Zworski, *Semiclassical Analysis* (2012); Grigis and Sjöstrand, *Microlocal Analysis for Differential Operators* (1994).

## People

The people whose works this volume cites most, and the people chosen for it.

- **Lars Hörmander** - Volumes: [N8](../volumes/N8-fourier-analysis.md), [N9](../volumes/N9-partial-differential-equations.md), [N13](../volumes/N13-harmonic-analysis.md), [N15](../volumes/N15-several-complex-variables.md), [N19](../volumes/N19-microlocal-analysis.md). Cited works: 6.

### Recent research in the plan

Vasy (Inventiones, 2013) gave a microlocal theory of the wave equation on asymptotically hyperbolic and Kerr-de Sitter spaces. Hintz and Vasy (Acta Mathematica, 2018) proved the nonlinear stability of slowly rotating Kerr-de Sitter black holes. Dyatlov and Zworski (2016) proved the meromorphic continuation of Ruelle zeta functions with microlocal methods.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/Distribution` (`Distribution.lean`, `TemperedDistribution.lean`, `TestFunction.lean`, `FourierMultiplier.lean`); little support for pseudodifferential operators.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
