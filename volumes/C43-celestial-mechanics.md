# C43 Celestial Mechanics

This page in Vietnamese: [Tiếng Việt](../vi/volumes/C43-celestial-mechanics.md).

[Awesome Math 3.0](../README.md) / [Computation and applications](../shelves/C-computation-and-applications.md) / C43

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [C20 Mathematics of the Earth and the Sky](../volumes/C20-mathematics-of-the-earth-and-the-sky.md), [G16 Symplectic Geometry](../volumes/G16-symplectic-geometry.md).

## Why read it

The n-body problem is the oldest problem of dynamics and still has open questions about stability, collisions and chaos. This volume treats central configurations, periodic orbits, KAM theory for planets, instability and Arnold diffusion, and the dynamics of star systems.

**Milestone.** Arnold's theorem on the stability of planetary systems: for small masses, the planetary problem has a set of quasi-periodic motions of positive measure (completed by Féjoz 2004 and Chierchia and Pinzari 2011).

## Start here

The books that most chapters of this volume cite.

- [Introduction to Hamiltonian Dynamical Systems and the N-Body Problem](https://doi.org/10.1007/978-0-387-09724-4) - Kenneth R. Meyer, Glen R. Hall and others, 2009, book, Springer. A graduate text on Hamiltonian systems and the n-body problem, with the integrals, central configurations, the restricted three-body problem, normal forms and stability of orbits.
- [Mathematical Aspects of Classical and Celestial Mechanics](https://doi.org/10.1007/978-3-540-48926-9) - Vladimir I. Arnold, Valery V. Kozlov and others, 2006, book, Springer. A survey of classical and celestial mechanics, with the n-body problem, integrability, perturbation theory, KAM theory, Arnold diffusion and averaging.
- [Lectures on Celestial Mechanics](https://doi.org/10.1007/978-3-642-87284-6) - Carl Ludwig Siegel and Jürgen K. Moser, 1971, book, Springer. A text on the three-body problem, with collisions and regularization, periodic solutions, and the stability of motion by small-divisor methods.

## Chapters in the plan

1 The n-body problem, its integrals and reduction; 2 The Kepler problem and regularization; 3 Central configurations and Smale's sixth problem; 4 Collisions and Sundman's theorem; 5 The restricted three-body problem; 6 Periodic orbits by variational methods: the figure eight; 7 KAM theory and planetary stability; 8 Nekhoroshev estimates; 9 Arnold diffusion; 10 Oscillatory motions and Chazy's classification; 11 Stellar dynamics and the Vlasov-Poisson system; 12 The long-term stability of the solar system.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Lectures on Celestial Mechanics](https://doi.org/10.1007/978-3-642-87284-6) - Carl Ludwig Siegel and Jürgen K. Moser, 1971, book, Springer. A text on the three-body problem, with collisions and regularization, periodic solutions, and the stability of motion by small-divisor methods.
- [Mathematical Aspects of Classical and Celestial Mechanics](https://doi.org/10.1007/978-3-540-48926-9) - Vladimir I. Arnold, Valery V. Kozlov and others, 2006, book, Springer. A survey of classical and celestial mechanics, with the n-body problem, integrability, perturbation theory, KAM theory, Arnold diffusion and averaging.
- [Introduction to Hamiltonian Dynamical Systems and the N-Body Problem](https://doi.org/10.1007/978-0-387-09724-4) - Kenneth R. Meyer, Glen R. Hall and others, 2009, book, Springer. A graduate text on Hamiltonian systems and the n-body problem, with the integrals, central configurations, the restricted three-body problem, normal forms and stability of orbits.

## Sources in the plan

Arnold, Kozlov and Neishtadt, *Mathematical Aspects of Classical and Celestial Mechanics* (3rd edition, 2006); Siegel and Moser, *Lectures on Celestial Mechanics* (1971); Meyer, Hall and Offin, *Introduction to Hamiltonian Dynamical Systems and the N-Body Problem* (2nd edition, 2009).

### Recent research in the plan

Hampton and Moeckel (2006) proved that four bodies have finitely many central configurations, and Albouy and Kaloshin (2012) proved it for five bodies in the plane with generic masses. Chenciner and Montgomery (2000) found the figure-eight orbit. Féjoz (2004) and Chierchia and Pinzari (2011) completed Arnold's planetary theorem. Bernard, Kaloshin and Zhang (2016) and Kaloshin and Zhang (2020) proved Arnold diffusion for generic perturbations of a priori unstable and convex systems. Guardia, Martín and Seara (2016) proved oscillatory motions in the restricted three-body problem for all mass ratios. Laskar and Gastineau (2009) computed that Mercury has a chance of about 1 percent of collision within 5 billion years. Lemou, Méhats and Raphaël (2012) proved orbital stability of galactic models.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Geometry/Manifold`, `Mathlib/LinearAlgebra/SymplecticGroup.lean`; little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
