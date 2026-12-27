# X5 Mirror Symmetry

This page in Vietnamese: [Tiếng Việt](../vi/volumes/X5-mirror-symmetry.md).

[Awesome Math 3.0](../README.md) / [Frontiers](../shelves/X-frontiers.md) / X5

Research. Status: planned. Size: 450 pages.

## Before and after

Read first: [G15 Complex Geometry](../volumes/G15-complex-geometry.md), [G16 Symplectic Geometry](../volumes/G16-symplectic-geometry.md), [G23 Stacks and Moduli](../volumes/G23-stacks-and-moduli.md).

## Why read it

String theory predicted in 1991 that counts of rational curves on a Calabi-Yau threefold are given by period integrals on a different, mirror threefold. The predictions were right, and mirror symmetry is now a bridge between symplectic geometry and algebraic geometry that physics found and mathematics is still proving.

**Milestone.** The genus zero mirror theorem for the quintic threefold (Givental, 1996; Lian, Liu and Yau, 1997): the generating function of genus 0 Gromov-Witten invariants of the quintic equals the function computed from the periods of its mirror, as Candelas, de la Ossa, Green and Parkes predicted.

## Start here

The books that most chapters of this volume cite.

- [Dirichlet Branes and Mirror Symmetry](https://www.claymath.org/library/monographs/cmim04.pdf) - Paul S. Aspinwall, Tom Bridgeland and others, 2009, book (free), American Mathematical Society and Clay Mathematics Institute. A monograph that links branes to derived categories of coherent sheaves and Fukaya categories, with stability conditions, the McKay correspondence and the SYZ conjecture, for chapters 6 to 9.
- [Mirror Symmetry](https://www.claymath.org/library/monographs/cmim01.pdf) - Kentaro Hori, Sheldon Katz and others, 2003, book (free), American Mathematical Society and Clay Mathematics Institute. A monograph from the Clay school of 2000 that gives the mathematical and physical background, Gromov-Witten invariants, the proofs of the genus zero mirror theorem and topological strings in higher genus.
- [Mirror Symmetry and Algebraic Geometry](https://doi.org/10.1090/surv/068) - David A. Cox and Sheldon Katz, 1999, book, American Mathematical Society. A textbook on the algebraic geometry of mirror symmetry, with Calabi-Yau hypersurfaces in toric varieties, the quintic threefold, Gromov-Witten invariants and the mirror theorem, for chapters 1 to 5.

## Chapters in the plan

1 Calabi-Yau manifolds; 2 Hodge numbers and the mirror; 3 The quintic threefold and the predictions of Candelas, de la Ossa, Green and Parkes (1991); 4 Gromov-Witten invariants of Calabi-Yau threefolds; 5 The genus zero mirror theorem (Givental; Lian, Liu, Yau); 6 Derived categories of coherent sheaves; 7 Fukaya categories; 8 Homological mirror symmetry (Kontsevich, 1994); 9 The SYZ conjecture (Strominger, Yau, Zaslow, 1996); 10 The Gross-Siebert program and scattering diagrams; 11 Known cases of homological mirror symmetry.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Mirror Symmetry](https://www.claymath.org/library/monographs/cmim01.pdf) - Kentaro Hori, Sheldon Katz and others, 2003, book (free), American Mathematical Society and Clay Mathematics Institute. A monograph from the Clay school of 2000 that gives the mathematical and physical background, Gromov-Witten invariants, the proofs of the genus zero mirror theorem and topological strings in higher genus.
- [Dirichlet Branes and Mirror Symmetry](https://www.claymath.org/library/monographs/cmim04.pdf) - Paul S. Aspinwall, Tom Bridgeland and others, 2009, book (free), American Mathematical Society and Clay Mathematics Institute. A monograph that links branes to derived categories of coherent sheaves and Fukaya categories, with stability conditions, the McKay correspondence and the SYZ conjecture, for chapters 6 to 9.
- [Mirror Symmetry and Algebraic Geometry](https://doi.org/10.1090/surv/068) - David A. Cox and Sheldon Katz, 1999, book, American Mathematical Society. A textbook on the algebraic geometry of mirror symmetry, with Calabi-Yau hypersurfaces in toric varieties, the quintic threefold, Gromov-Witten invariants and the mirror theorem, for chapters 1 to 5.
- [Homological Algebra of Mirror Symmetry](https://arxiv.org/abs/alg-geom/9411018) - Maxim Kontsevich, 1995, paper (free), Proceedings of the International Congress of Mathematicians, Zürich 1994. [doi](https://doi.org/10.1007/978-3-0348-9078-6_11). The ICM address of 1994 that states homological mirror symmetry as an equivalence between the derived category of coherent sheaves and the derived Fukaya category of the mirror, which is the subject of chapter 8.

## Sources in the plan

Hori, Katz, Klemm, Pandharipande, Thomas, Vafa, Vakil and Zaslow, Mirror Symmetry (Clay Mathematics Monographs, 2003); Cox and Katz, Mirror Symmetry and Algebraic Geometry (1999); Aspinwall and others, Dirichlet Branes and Mirror Symmetry (2009).

## Courses

- [18.969 Topics in Geometry: Mirror Symmetry](https://ocw.mit.edu/courses/18-969-topics-in-geometry-mirror-symmetry-spring-2009/) - MIT OpenCourseWare, Denis Auroux, Spring 2009, notes (free). Lecture notes on the mathematical forms of mirror symmetry, for readers who know some symplectic and complex geometry.

## People

The people whose works this volume cites most, and the people chosen for it.

- **Sheldon Katz** - Volumes: [G38](../volumes/G38-enumerative-geometry.md), [X5](../volumes/X5-mirror-symmetry.md). Cited works: 2.

### Recent research in the plan

The reconstruction of mirrors from toric degenerations by Gross and Siebert (2011); mirrors of log Calabi-Yau surfaces (Gross, Hacking and Keel, 2015) and canonical bases for cluster algebras (Gross, Hacking, Keel and Kontsevich, 2018); homological mirror symmetry for Calabi-Yau hypersurfaces in projective space (Sheridan, 2015); the description of wrapped Fukaya categories by Ganatra, Pardon and Shende (2020); Yang Li's work on metric SYZ fibrations for Calabi-Yau hypersurfaces near a large complex structure limit; enumerative mirror symmetry in higher genus and the work on BCOV theory.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support: `Mathlib/Geometry/Manifold` and `Mathlib/AlgebraicGeometry` give the base objects, but not Gromov-Witten invariants or Fukaya categories.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
