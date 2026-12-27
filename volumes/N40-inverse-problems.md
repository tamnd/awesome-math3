# N40 Inverse Problems

This page in Vietnamese: [Tiếng Việt](../vi/volumes/N40-inverse-problems.md).

[Awesome Math 3.0](../README.md) / [Analysis](../shelves/N-analysis.md) / N40

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [N19 Microlocal Analysis](../volumes/N19-microlocal-analysis.md), [N24 Integral Equations](../volumes/N24-integral-equations.md).

## Why read it

A CT scanner measures integrals of the density of the body along lines and must recover the density. Electrical impedance imaging measures voltages on the skin and must recover the conductivity inside. Inverse problems ask whether such data fix the unknown, how stably, and how to compute it; microlocal analysis and complex geometrical optics give the answers.

**Milestone.** The theorem of Sylvester and Uhlmann (1987): in dimension 3 and higher, the Dirichlet-to-Neumann map determines a smooth conductivity, proved by complex geometrical optics solutions.

## Start here

The books that most chapters of this volume cite.

- [Geometric Inverse Problems](https://doi.org/10.1017/9781009039901) - Gabriel P. Paternain, Mikko Salo and others, 2023, book, Cambridge University Press. The X-ray transform and tensor tomography on simple surfaces, with the transport equation, Fourier analysis on the circle bundle and boundary rigidity.

## Chapters in the plan

1 Ill-posed problems and regularization; 2 The Radon transform and computed tomography; 3 The X-ray transform on manifolds; 4 Calderón's problem; 5 Complex geometrical optics solutions; 6 Calderón's problem in the plane; 7 Conductivities of low regularity; 8 Boundary rigidity and lens rigidity; 9 Local inversion by microlocal analysis; 10 Inverse problems for hyperbolic equations and the boundary control method; 11 Nonlinear interactions and the recovery of spacetime; 12 Stability and statistical methods.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Geometric Inverse Problems](https://doi.org/10.1017/9781009039901) - Gabriel P. Paternain, Mikko Salo and others, 2023, book, Cambridge University Press. The X-ray transform and tensor tomography on simple surfaces, with the transport equation, Fourier analysis on the circle bundle and boundary rigidity.
- [Uniqueness in Calderón's problem with Lipschitz conductivities](https://arxiv.org/abs/1108.6068) - Boaz Haberman and Daniel Tataru, 2013, article (free), Duke Mathematical Journal. [doi](https://doi.org/10.1215/00127094-2019591). The proof of uniqueness in the Calderón problem for Lipschitz conductivities close to constant in dimension three and higher, with Bourgain type spaces for complex geometric optics.
- [The inverse problem for the local geodesic ray transform](https://arxiv.org/abs/1210.2084) - Gunther Uhlmann and András Vasy, 2016, article (free), Inventiones Mathematicae. [doi](https://doi.org/10.1007/s00222-015-0631-7). The proof that the geodesic ray transform is locally invertible near a strictly convex boundary point, with the scattering calculus of Melrose and an artificial boundary.
- [Calderón's inverse conductivity problem in the plane](https://doi.org/10.4007/annals.2006.163.265) - Kari Astala and Lassi Päivärinta, 2006, article, Annals of Mathematics. The proof that the Dirichlet to Neumann map fixes any bounded measurable conductivity in a plane domain, with quasiconformal maps and complex geometric optics solutions.

## Sources in the plan

Natterer, *The Mathematics of Computerized Tomography* (1986); Isakov, *Inverse Problems for Partial Differential Equations* (3rd edition, 2017); Paternain, Salo and Uhlmann, *Geometric Inverse Problems* (2023).

## People

The people whose works this volume cites most, and the people chosen for it.

- **Gunther Uhlmann** - Volumes: [N40](../volumes/N40-inverse-problems.md). Cited works: 2.

### Recent research in the plan

Astala and Päivärinta (Annals of Mathematics, 2006): Calderón's problem in the plane for bounded conductivities. Haberman and Tataru (Duke, 2013) and Haberman (2015): uniqueness for conductivities of low regularity. Caro and Rogers: uniqueness for Lipschitz conductivities. Uhlmann and Vasy (Inventiones, 2016): local inversion of the geodesic X-ray transform. Kurylev, Lassas and Uhlmann (Inventiones, 2018): nonlinear waves determine the topology and geometry of a spacetime. Stefanov, Uhlmann and Vasy (2021): local and global boundary rigidity. Paternain, Salo and Uhlmann (2023): a book on geometric inverse problems in dimension 2.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
