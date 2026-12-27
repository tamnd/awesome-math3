# N29 Geometric Function Theory

[Awesome Math 3.0](../README.md) / [Analysis](../shelves/N-analysis.md) / N29

Graduate. Status: planned. Size: 450 pages.

## Before and after

Read first: [N13 Harmonic Analysis](../volumes/N13-harmonic-analysis.md).

Read next: [N39 Rational Approximation](../volumes/N39-rational-approximation.md), [N41 Holomorphic Dynamics](../volumes/N41-holomorphic-dynamics.md), [N52 Harmonic Measure and Rectifiability](../volumes/N52-harmonic-measure-rectifiability.md).

## Why read it

This volume returns to complex analysis with the tools of measure and harmonic analysis. It studies the geometry of conformal and quasiconformal maps, the potential theory that measures sets, and the value distribution of entire functions. These are the tools of holomorphic dynamics, Teichmüller theory and random conformal geometry.

**Milestone.** The measurable Riemann mapping theorem of Ahlfors and Bers: each measurable Beltrami coefficient with norm less than 1 is the dilatation of a quasiconformal map of the plane.

## Chapters in the plan

1 Subharmonic functions; 2 The Dirichlet problem and Perron's method; 3 Harmonic measure; 4 Logarithmic capacity and transfinite diameter; 5 Potential theory in ℝ^n and Wiener's test; 6 Boundary behaviour of conformal maps and prime ends; 7 Hardy spaces of the disc and inner-outer factorization; 8 Univalent functions and de Branges' theorem; 9 Extremal length; 10 Quasiconformal maps; 11 The measurable Riemann mapping theorem; 12 Nevanlinna theory.

## Sources in the plan

Garnett and Marshall, *Harmonic Measure* (2005); Pommerenke, *Boundary Behaviour of Conformal Maps* (1992); Ahlfors, *Lectures on Quasiconformal Mappings* (2nd edition, 2006); Ransford, *Potential Theory in the Complex Plane* (1995).

### Recent research in the plan

Bishop (Acta Mathematica, 2015) introduced quasiconformal folding to build entire functions with given properties. Nazarov, Tolsa and Volberg (Acta Mathematica, 2014) proved that boundedness of the Riesz transform implies rectifiability in codimension 1. Azzam, Hofmann, Martell, Mayboroda, Mourgoglou, Tolsa and Volberg (GAFA, 2016) proved that absolute continuity of harmonic measure with respect to surface measure implies rectifiability.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/Complex/Harmonic`, `Mathlib/Analysis/Complex/Poisson.lean`, `Mathlib/Analysis/Complex/JensenFormula.lean`, `Mathlib/Analysis/Complex/ValueDistribution` (first and second main theorems), `Mathlib/Analysis/Complex/PhragmenLindelof.lean`; little support for capacity and quasiconformal maps.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
