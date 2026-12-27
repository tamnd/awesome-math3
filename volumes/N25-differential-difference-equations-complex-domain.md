# N25 Differential and Difference Equations in the Complex Domain

This page in Vietnamese: [Tiếng Việt](../vi/volumes/N25-differential-difference-equations-complex-domain.md).

[Awesome Math 3.0](../README.md) / [Analysis](../shelves/N-analysis.md) / N25

Graduate. Status: planned. Size: 400 pages.

## Before and after

Read first: [N23 Special Functions, Asymptotics and Approximation](../volumes/N23-special-functions-asymptotics-approximation.md), [N24 Integral Equations](../volumes/N24-integral-equations.md), [G5 Algebraic Topology](../volumes/G5-algebraic-topology.md).

Read next: [N38 Painlevé Equations and Riemann-Hilbert Problems](../volumes/N38-painleve-riemann-hilbert.md).

## Why read it

A linear differential equation in the complex plane is known by its singular points and by how its solutions change when you go around them. This volume studies that monodromy, the divergent series that appear at irregular singular points, and the difference equations that behave in the same way, and it ends with the nonlinear Painlevé equations.

**Milestone.** The Riemann-Hilbert correspondence: each representation of the fundamental group of the punctured sphere is the monodromy of a linear system with regular singular points (Plemelj), with Bolibruch's counterexample (1989) to the Fuchsian form of Hilbert's 21st problem.

## Start here

The books that most chapters of this volume cite.

- [Lectures on Analytic Differential Equations](https://doi.org/10.1090/gsm/086) - Yulij Ilyashenko and Sergei Yakovenko, 2008, book, American Mathematical Society. A graduate text on analytic differential equations in the complex domain, from normal forms and singular points of planar vector fields to linear systems, Stokes phenomena and polynomial foliations.
- [Painlevé Transcendents: The Riemann-Hilbert Approach](https://doi.org/10.1090/surv/128) - Athanassios S. Fokas, Alexander R. Its and others, 2006, book, American Mathematical Society. Treats the Painlevé equations as isomonodromy deformations and finds the asymptotics of their solutions with the Riemann-Hilbert method and Bäcklund transformations.
- [An Introduction to Difference Equations](https://doi.org/10.1007/0-387-27602-5) - Saber Elaydi, 2005, book, Springer. An introduction to difference equations, with linear systems, stability, the Z-transform, oscillation and the asymptotic behavior of solutions.

## Chapters in the plan

1 Linear equations in the complex domain and analytic continuation; 2 Regular singular points and the Frobenius method; 3 Fuchsian equations and the Riemann scheme; 4 Monodromy and the hypergeometric equation; 5 The Riemann-Hilbert correspondence and Hilbert's 21st problem; 6 Irregular singular points and formal solutions; 7 The Stokes phenomenon; 8 Borel summation and resurgence; 9 WKB approximation and turning points; 10 Linear difference equations and Birkhoff's theory; 11 q-difference equations; 12 Painlevé equations and isomonodromic deformation; 13 Discrete Painlevé equations.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [An Introduction to Difference Equations](https://doi.org/10.1007/0-387-27602-5) - Saber Elaydi, 2005, book, Springer. An introduction to difference equations, with linear systems, stability, the Z-transform, oscillation and the asymptotic behavior of solutions.
- [Painlevé Transcendents: The Riemann-Hilbert Approach](https://doi.org/10.1090/surv/128) - Athanassios S. Fokas, Alexander R. Its and others, 2006, book, American Mathematical Society. Treats the Painlevé equations as isomonodromy deformations and finds the asymptotics of their solutions with the Riemann-Hilbert method and Bäcklund transformations.
- [Lectures on Analytic Differential Equations](https://doi.org/10.1090/gsm/086) - Yulij Ilyashenko and Sergei Yakovenko, 2008, book, American Mathematical Society. A graduate text on analytic differential equations in the complex domain, from normal forms and singular points of planar vector fields to linear systems, Stokes phenomena and polynomial foliations.

## Sources in the plan

Ilyashenko and Yakovenko, *Lectures on Analytic Differential Equations* (2008); Wasow, *Asymptotic Expansions for Ordinary Differential Equations* (1965); Elaydi, *An Introduction to Difference Equations* (3rd edition, 2005); Fokas, Its, Kapaev and Novokshenov, *Painlevé Transcendents* (2006).

### Recent research in the plan

Gamayun, Iorgov and Lisovyy (2012) wrote the tau function of Painlevé VI as a series of conformal blocks. Iwaki and Nakanishi linked exact WKB analysis to cluster algebras. Sakai (2001) classified discrete Painlevé equations by rational surfaces, and this classification guides work on discrete integrable systems.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/SpecialFunctions/OrdinaryHypergeometric.lean`, `Mathlib/Analysis/Complex/CauchyIntegral.lean`; little support for monodromy, Borel summation and difference equations.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
