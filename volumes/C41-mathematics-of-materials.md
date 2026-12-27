# C41 Mathematics of Materials

[Awesome Math 3.0](../README.md) / [Computation and applications](../shelves/C-computation-and-applications.md) / C41

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [C18 Continuum Mechanics and Fields](../volumes/C18-continuum-mechanics-and-fields.md), [N17 Calculus of Variations](../volumes/N17-calculus-of-variations.md).

## Why read it

Crystals, alloys, composites and thin films show patterns and laws that the calculus of variations can predict. This volume treats nonlinear elasticity, microstructure, thin structures, homogenization and phase change, and shows how continuum laws arise from atoms.

**Milestone.** The geometric rigidity theorem of Friesecke, James and Müller (2002) and the derivation of plate theories from three-dimensional elasticity by Γ-convergence.

## Chapters in the plan

1 What a model of a material must predict; 2 Ball's existence theorem and polyconvexity; 3 Quasiconvexity and lower semicontinuity; 4 Microstructure and martensite; 5 Rigidity and thin plates; 6 Phase transitions and the Modica-Mortola theorem; 7 From atoms to continua and crystallization; 8 Periodic and stochastic homogenization; 9 Dislocations and fracture; 10 Thermomechanics and the Clausius-Duhem inequality; 11 The Stefan problem; 12 Free boundaries in the Stefan problem and open problems.

## Sources in the plan

Ball, "Some open problems in elasticity" (2002); Müller, "Variational models for microstructure and phase transitions" (1999); Bhattacharya, *Microstructure of Martensite* (2003); Braides, *Γ-convergence for Beginners* (2002); Armstrong, Kuusi and Mourrat, *Quantitative Stochastic Homogenization and Large-Scale Regularity* (2019).

### Recent research in the plan

Friesecke, James and Müller (2002, 2006) proved geometric rigidity and derived a hierarchy of plate theories. Theil (2006) proved crystallization in two dimensions for a class of potentials. Gloria and Otto (2011) proved optimal error bounds in stochastic homogenization, Armstrong and Smart (2016) gave a quantitative theory, and Armstrong, Kuusi and Mourrat (2019) wrote it up as a book. Figalli, Ros-Oton and Serra proved generic regularity of free boundaries in the Stefan problem. Garroni, Leoni and Ponsiglione (2010) derived line tension for dislocations by Γ-convergence. Ball and Majumdar (2010) studied the Landau-de Gennes model of liquid crystals. Song et al. (2013) built alloys with low hysteresis by the compatibility conditions of the theory. Many of Ball's open problems (2002), such as regularity of minimizers in nonlinear elasticity, are open.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/Distribution/Sobolev.lean`; little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
