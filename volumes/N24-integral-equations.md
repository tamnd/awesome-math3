# N24 Integral Equations

[Awesome Math 3.0](../README.md) / [Analysis](../shelves/N-analysis.md) / N24

Graduate. Status: being written. Size: 400 pages. 0 of 12 chapters written.

## Read it

- [Read online](https://math3.tamnd.com/read/n24/) - The handbook volume on the website, chapter by chapter.

## Before and after

Read first: [N8 Fourier Analysis](../volumes/N8-fourier-analysis.md).

Read next: [N25 Differential and Difference Equations in the Complex Domain](../volumes/N25-differential-difference-equations-complex-domain.md), [N40 Inverse Problems](../volumes/N40-inverse-problems.md).

## Why read it

An integral equation states a problem in the form that a computer can solve well, and boundary value problems become integral equations on the boundary. This volume gives the Fredholm and Volterra theories, the singular integral equations of complex analysis, and the index theory of Toeplitz and Wiener-Hopf operators.

**Milestone.** The Gohberg-Krein index theorem: a Toeplitz operator with continuous symbol that does not vanish on the circle is Fredholm, and its index is minus the winding number of the symbol.

## Chapters in the plan

1 Volterra equations and resolvent kernels; 2 Fredholm equations and the Fredholm determinant; 3 Hilbert-Schmidt kernels and eigenfunction expansions; 4 Abel's equation and the Radon transform; 5 Boundary integral equations for Laplace's equation; 6 The Cauchy integral and the Sokhotski-Plemelj formulas; 7 Singular integral equations on curves; 8 The scalar Riemann-Hilbert problem; 9 Wiener-Hopf equations; 10 Toeplitz operators and Szegő's limit theorem; 11 Fredholm index: the theorems of Noether and Gohberg-Krein; 12 Numerical methods: Nyström discretization and fast multipole methods.

## Sources in the plan

Kress, *Linear Integral Equations* (3rd edition, 2014); Muskhelishvili, *Singular Integral Equations* (English edition, 1953); Böttcher and Silbermann, *Analysis of Toeplitz Operators* (2nd edition, 2006).

### Recent research in the plan

Klöckner, Barnett, Greengard and O'Neil (2013) gave quadrature by expansion (QBX) for singular layer potentials. Deift, Its and Krasovsky (Annals of Mathematics, 2011) proved the Fisher-Hartwig asymptotics of Toeplitz determinants with Riemann-Hilbert methods. Fast multipole methods, first given by Greengard and Rokhlin (1987), now solve boundary integral equations with millions of unknowns.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/Normed/Operator/Compact` (`FredholmAlternative.lean`), `Mathlib/Analysis/Normed/Operator/Fredholm`; little support for Volterra equations and singular integrals.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
