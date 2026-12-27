# C42 Electromagnetic Waves and Photonics

[Awesome Math 3.0](../README.md) / [Computation and applications](../shelves/C-computation-and-applications.md) / C42

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [C18 Continuum Mechanics and Fields](../volumes/C18-continuum-mechanics-and-fields.md), [N19 Microlocal Analysis](../volumes/N19-microlocal-analysis.md).

## Why read it

Light and radio waves obey Maxwell's equations, and the design of antennas, photonic crystals and metamaterials depends on their mathematics. This volume treats scattering by obstacles, periodic media and band gaps, Dirac points and topological edge states, and the design of cloaks; the inverse conductivity problem is left to N40.

**Milestone.** Fefferman and Weinstein's theorem (2012): Schrödinger operators with honeycomb lattice potentials have Dirac points, and the associated wave packets obey a Dirac equation.

## Chapters in the plan

1 Maxwell's equations and their energy; 2 The Helmholtz equation and radiation conditions; 3 Boundary integral equations; 4 Electromagnetic obstacle scattering; 5 High-frequency asymptotics and diffraction; 6 Inverse scattering: sampling and factorization methods; 7 Floquet-Bloch theory; 8 Band gaps in photonic crystals; 9 Dirac points in honeycomb media; 10 Edge states and topological protection; 11 Transformation optics and cloaking; 12 Subwavelength resonators and metamaterials.

## Sources in the plan

Colton and Kress, *Inverse Acoustic and Electromagnetic Scattering Theory* (4th edition, 2019); Monk, *Finite Element Methods for Maxwell's Equations* (2003); Kuchment, "An overview of periodic elliptic operators" (*Bull. AMS*, 2016); Joannopoulos, Johnson, Winn and Meade, *Photonic Crystals: Molding the Flow of Light* (2nd edition, 2008).

### Recent research in the plan

Fefferman and Weinstein (2012) proved the existence of Dirac points in honeycomb media, and Fefferman, Lee-Thorp and Weinstein proved the existence of topologically protected edge states. Drouot proved a bulk-edge correspondence for continuum models. Greenleaf, Lassas and Uhlmann (2003) and Pendry, Schurig and Smith (2006) proposed invisibility cloaks by transformation optics. Kirsch and Grinberg (2008) set out the factorization method. Kuchment (2016) surveyed the spectral theory of periodic operators. Ammari and coworkers built a theory of subwavelength resonators for metamaterials. Many questions on band gaps for general periodic media are open.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/Fourier`; little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
