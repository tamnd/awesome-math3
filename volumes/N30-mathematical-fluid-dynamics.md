# N30 Mathematical Fluid Dynamics

This page in Vietnamese: [Tiếng Việt](../vi/volumes/N30-mathematical-fluid-dynamics.md).

[Awesome Math 3.0](../README.md) / [Analysis](../shelves/N-analysis.md) / N30

Research. Status: planned. Size: 450 pages.

## Before and after

Read first: [N22 Evolution Equations](../volumes/N22-evolution-equations.md).

## Why read it

The Euler and Navier-Stokes equations have been known for two hundred years, and whether their smooth solutions in three dimensions last for all time is a Millennium Prize problem. The last fifteen years brought new methods: convex integration builds wild weak solutions, and computer-assisted proofs find blow-up. This volume gives the classical theory and these new results.

**Milestone.** Isett's theorem (Annals of Mathematics, 2018), which settles Onsager's conjecture: for each α < 1/3 there are weak solutions of the 3D Euler equations in C^α that do not conserve energy, while for α > 1/3 energy is conserved (Constantin, E and Titi).

## Start here

The books that most chapters of this volume cite.

- [The Navier-Stokes Problem in the 21st Century](https://doi.org/10.1201/b19556) - Pierre Gilles Lemarié-Rieusset, 2016, book, Chapman and Hall/CRC. Surveys the regularity problem for the Navier-Stokes equations, with mild solutions in critical spaces, blow-up criteria and the methods of harmonic analysis.
- [The Three-Dimensional Navier-Stokes Equations: Classical Theory](https://doi.org/10.1017/CBO9781139095143) - James C. Robinson, José L. Rodrigo and others, 2016, book, Cambridge University Press. A graduate text on weak and strong solutions of the Navier-Stokes equations, with Leray-Hopf solutions, conditions for regularity and the partial regularity theorem of Caffarelli, Kohn and Nirenberg.
- [Vorticity and Incompressible Flow](https://doi.org/10.1017/CBO9780511613203) - Andrew J. Majda and Andrea L. Bertozzi, 2001, book, Cambridge University Press. A graduate text on the Euler and Navier-Stokes equations from the point of view of vorticity, with the Beale-Kato-Majda criterion, vortex patches and weak solutions.

## Chapters in the plan

1 The Euler and Navier-Stokes equations; 2 Vorticity and the 2D Euler equations: Yudovich's theorem; 3 Local theory and the Beale-Kato-Majda criterion; 4 Leray-Hopf solutions and the partial regularity theorem of Caffarelli, Kohn and Nirenberg; 5 Critical spaces and the Escauriaza-Seregin-Šverák theorem; 6 Growth of small scales in 2D Euler; 7 Singularity formation for Euler; 8 Convex integration from Nash to De Lellis and Székelyhidi; 9 Onsager's conjecture; 10 Nonuniqueness for Navier-Stokes; 11 Stability of shear flows and inviscid damping; 12 Boundary layers and the inviscid limit; 13 Water waves.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Vorticity and Incompressible Flow](https://doi.org/10.1017/CBO9780511613203) - Andrew J. Majda and Andrea L. Bertozzi, 2001, book, Cambridge University Press. A graduate text on the Euler and Navier-Stokes equations from the point of view of vorticity, with the Beale-Kato-Majda criterion, vortex patches and weak solutions.
- [The Navier-Stokes Problem in the 21st Century](https://doi.org/10.1201/b19556) - Pierre Gilles Lemarié-Rieusset, 2016, book, Chapman and Hall/CRC. Surveys the regularity problem for the Navier-Stokes equations, with mild solutions in critical spaces, blow-up criteria and the methods of harmonic analysis.
- [The Three-Dimensional Navier-Stokes Equations: Classical Theory](https://doi.org/10.1017/CBO9781139095143) - James C. Robinson, José L. Rodrigo and others, 2016, book, Cambridge University Press. A graduate text on weak and strong solutions of the Navier-Stokes equations, with Leray-Hopf solutions, conditions for regularity and the partial regularity theorem of Caffarelli, Kohn and Nirenberg.
- [Convex integration constructions in hydrodynamics](https://doi.org/10.1090/bull/1713) - Tristan Buckmaster and Vlad Vicol, 2021, article, Bulletin of the American Mathematical Society. A survey of convex integration for the Euler and Navier-Stokes equations, from the h-principle to the Onsager conjecture and weak solutions that are not unique.

## Sources in the plan

Majda and Bertozzi, *Vorticity and Incompressible Flow* (2002); Robinson, Rodrigo and Sadowski, *The Three-Dimensional Navier-Stokes Equations* (2016); Buckmaster and Vicol, "Convex integration constructions in hydrodynamics" (Bulletin of the AMS, 2021); Lemarié-Rieusset, *The Navier-Stokes Problem in the 21st Century* (2016).

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [Convex integration constructions in hydrodynamics](https://doi.org/10.1090/bull/1713) - Tristan Buckmaster and Vlad Vicol, 2021, article, Bulletin of the American Mathematical Society. A survey of convex integration for the Euler and Navier-Stokes equations, from the h-principle to the Onsager conjecture and weak solutions that are not unique.

### Recent research in the plan

De Lellis and Székelyhidi (2009, 2013): convex integration for the Euler equations. Isett (Annals of Mathematics, 2018): Onsager's conjecture. Buckmaster, De Lellis, Székelyhidi and Vicol (CPAM, 2019): dissipative Hölder solutions with energy profile. Buckmaster and Vicol (Annals of Mathematics, 2019): nonuniqueness of weak solutions of Navier-Stokes. Albritton, Brué and Colombo (Annals of Mathematics, 2022): nonuniqueness of Leray-Hopf solutions with a force. Kiselev and Šverák (Annals of Mathematics, 2014): double exponential growth of the vorticity gradient for 2D Euler in a disc. Elgindi (Annals of Mathematics, 2021): finite-time blow-up of C^{1,α} solutions of 3D Euler. Chen and Hou (preprints from 2022): computer-assisted proof of blow-up for 3D Euler with a boundary. Merle, Raphaël, Rodnianski and Szeftel (Annals of Mathematics, 2022): implosion for compressible fluids. Bedrossian and Masmoudi (2015) and Ionescu and Jia (Acta Mathematica, 2023): inviscid damping. Open: global regularity for 3D Navier-Stokes.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
