# N25 Differential and Difference Equations in the Complex Domain

[Awesome Math 3.0](../README.md) / [Analysis](../shelves/N-analysis.md) / N25

Graduate. Status: planned. Size: 400 pages.

## Before and after

Read first: [N23 Special Functions, Asymptotics and Approximation](../volumes/N23-special-functions-asymptotics-approximation.md), [N24 Integral Equations](../volumes/N24-integral-equations.md), [G5 Algebraic Topology](../volumes/G5-algebraic-topology.md).

Read next: [N38 Painlevé Equations and Riemann-Hilbert Problems](../volumes/N38-painleve-riemann-hilbert.md).

## Why read it

A linear differential equation in the complex plane is known by its singular points and by how its solutions change when you go around them. This volume studies that monodromy, the divergent series that appear at irregular singular points, and the difference equations that behave in the same way, and it ends with the nonlinear Painlevé equations.

**Milestone.** The Riemann-Hilbert correspondence: each representation of the fundamental group of the punctured sphere is the monodromy of a linear system with regular singular points (Plemelj), with Bolibruch's counterexample (1989) to the Fuchsian form of Hilbert's 21st problem.

## Chapters in the plan

1 Linear equations in the complex domain and analytic continuation; 2 Regular singular points and the Frobenius method; 3 Fuchsian equations and the Riemann scheme; 4 Monodromy and the hypergeometric equation; 5 The Riemann-Hilbert correspondence and Hilbert's 21st problem; 6 Irregular singular points and formal solutions; 7 The Stokes phenomenon; 8 Borel summation and resurgence; 9 WKB approximation and turning points; 10 Linear difference equations and Birkhoff's theory; 11 q-difference equations; 12 Painlevé equations and isomonodromic deformation; 13 Discrete Painlevé equations.

## Sources in the plan

Ilyashenko and Yakovenko, *Lectures on Analytic Differential Equations* (2008); Wasow, *Asymptotic Expansions for Ordinary Differential Equations* (1965); Elaydi, *An Introduction to Difference Equations* (3rd edition, 2005); Fokas, Its, Kapaev and Novokshenov, *Painlevé Transcendents* (2006).

### Recent research in the plan

Gamayun, Iorgov and Lisovyy (2012) wrote the tau function of Painlevé VI as a series of conformal blocks. Iwaki and Nakanishi linked exact WKB analysis to cluster algebras. Sakai (2001) classified discrete Painlevé equations by rational surfaces, and this classification guides work on discrete integrable systems.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/SpecialFunctions/OrdinaryHypergeometric.lean`, `Mathlib/Analysis/Complex/CauchyIntegral.lean`; little support for monodromy, Borel summation and difference equations.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
