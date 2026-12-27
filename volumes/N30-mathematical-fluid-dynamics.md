# N30 Mathematical Fluid Dynamics

[Awesome Math 3.0](../README.md) / [Analysis](../shelves/N-analysis.md) / N30

Research. Status: planned. Size: 450 pages.

## Before and after

Read first: [N22 Evolution Equations](../volumes/N22-evolution-equations.md).

## Why read it

The Euler and Navier-Stokes equations have been known for two hundred years, and whether their smooth solutions in three dimensions last for all time is a Millennium Prize problem. The last fifteen years brought new methods: convex integration builds wild weak solutions, and computer-assisted proofs find blow-up. This volume gives the classical theory and these new results.

**Milestone.** Isett's theorem (Annals of Mathematics, 2018), which settles Onsager's conjecture: for each α < 1/3 there are weak solutions of the 3D Euler equations in C^α that do not conserve energy, while for α > 1/3 energy is conserved (Constantin, E and Titi).

## Chapters in the plan

1 The Euler and Navier-Stokes equations; 2 Vorticity and the 2D Euler equations: Yudovich's theorem; 3 Local theory and the Beale-Kato-Majda criterion; 4 Leray-Hopf solutions and the partial regularity theorem of Caffarelli, Kohn and Nirenberg; 5 Critical spaces and the Escauriaza-Seregin-Šverák theorem; 6 Growth of small scales in 2D Euler; 7 Singularity formation for Euler; 8 Convex integration from Nash to De Lellis and Székelyhidi; 9 Onsager's conjecture; 10 Nonuniqueness for Navier-Stokes; 11 Stability of shear flows and inviscid damping; 12 Boundary layers and the inviscid limit; 13 Water waves.

## Sources in the plan

Majda and Bertozzi, *Vorticity and Incompressible Flow* (2002); Robinson, Rodrigo and Sadowski, *The Three-Dimensional Navier-Stokes Equations* (2016); Buckmaster and Vicol, "Convex integration constructions in hydrodynamics" (Bulletin of the AMS, 2021); Lemarié-Rieusset, *The Navier-Stokes Problem in the 21st Century* (2016).

### Recent research in the plan

De Lellis and Székelyhidi (2009, 2013): convex integration for the Euler equations. Isett (Annals of Mathematics, 2018): Onsager's conjecture. Buckmaster, De Lellis, Székelyhidi and Vicol (CPAM, 2019): dissipative Hölder solutions with energy profile. Buckmaster and Vicol (Annals of Mathematics, 2019): nonuniqueness of weak solutions of Navier-Stokes. Albritton, Brué and Colombo (Annals of Mathematics, 2022): nonuniqueness of Leray-Hopf solutions with a force. Kiselev and Šverák (Annals of Mathematics, 2014): double exponential growth of the vorticity gradient for 2D Euler in a disc. Elgindi (Annals of Mathematics, 2021): finite-time blow-up of C^{1,α} solutions of 3D Euler. Chen and Hou (preprints from 2022): computer-assisted proof of blow-up for 3D Euler with a boundary. Merle, Raphaël, Rodnianski and Szeftel (Annals of Mathematics, 2022): implosion for compressible fluids. Bedrossian and Masmoudi (2015) and Ionescu and Jia (Acta Mathematica, 2023): inviscid damping. Open: global regularity for 3D Navier-Stokes.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
