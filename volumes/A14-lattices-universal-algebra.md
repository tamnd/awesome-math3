# A14 Lattices and Universal Algebra

This page in Vietnamese: [Tiếng Việt](../vi/volumes/A14-lattices-universal-algebra.md).

[Awesome Math 3.0](../README.md) / [Algebra](../shelves/A-algebra.md) / A14

Graduate. Status: planned. Size: 400 pages.

## Before and after

Read first: [A4 Rings](../volumes/A4-rings.md), [F2 Logic](../volumes/F2-logic.md), [G1 Topology](../volumes/G1-topology.md).

Read next: [A22 Constraint Satisfaction](../volumes/A22-constraint-satisfaction.md).

## Why read it

Groups, rings, lattices and Boolean algebras are all sets with operations that obey equations. Universal algebra studies them at once: which classes are defined by equations, and what the shape of the congruences of an algebra says about it. The same tools, polymorphisms and clones, decide which constraint problems a computer can solve fast (A22).

**Milestone.** Birkhoff's HSP theorem: a class of algebras is defined by equations if and only if it is closed under homomorphic images, subalgebras and products.

## Start here

The books that most chapters of this volume cite.

- [A Course in Universal Algebra](https://www.math.uwaterloo.ca/~snburris/htdocs/ualg.html) - Stanley Burris and H. P. Sankappanavar, 1981, book (free), Springer. [doi](https://doi.org/10.1007/978-1-4613-8130-3). Covers lattices, varieties, Birkhoff's theorems, Mal'cev conditions and Boolean powers; the authors give the updated Millennium Edition as a free PDF.
- [Universal Algebra: Fundamentals and Selected Topics](https://doi.org/10.1201/9781439851302) - Clifford Bergman, 2011, book, Chapman and Hall/CRC. A modern graduate text on universal algebra, with the clones and relational methods that the algebraic approach to constraint satisfaction uses.
- [Introduction to Lattices and Order](https://doi.org/10.1017/CBO9780511809088) - B. A. Davey and H. A. Priestley, 2002, book, Cambridge University Press. A first text on ordered sets, lattices, Boolean algebras and Priestley duality, with many exercises.

## Chapters in the plan

1 Lattices as orders and as algebras; 2 Modular and distributive lattices: Dedekind's and Birkhoff's criteria; 3 Birkhoff's representation of finite distributive lattices; 4 Boolean algebras and Stone duality; 5 Distributive lattices and Priestley duality; 6 Ordered groups and Hölder's theorem; 7 Algebras, congruences and the isomorphism theorems; 8 Free algebras and Birkhoff's HSP theorem; 9 Mal'cev conditions and congruence permutable varieties; 10 Congruence distributive varieties and Jónsson's lemma; 11 Clones and polymorphisms; 12 The Galois connection between clones and relations, and Post's lattice.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [A Course in Universal Algebra](https://www.math.uwaterloo.ca/~snburris/htdocs/ualg.html) - Stanley Burris and H. P. Sankappanavar, 1981, book (free), Springer. [doi](https://doi.org/10.1007/978-1-4613-8130-3). Covers lattices, varieties, Birkhoff's theorems, Mal'cev conditions and Boolean powers; the authors give the updated Millennium Edition as a free PDF.
- [Introduction to Lattices and Order](https://doi.org/10.1017/CBO9780511809088) - B. A. Davey and H. A. Priestley, 2002, book, Cambridge University Press. A first text on ordered sets, lattices, Boolean algebras and Priestley duality, with many exercises.
- [Universal Algebra: Fundamentals and Selected Topics](https://doi.org/10.1201/9781439851302) - Clifford Bergman, 2011, book, Chapman and Hall/CRC. A modern graduate text on universal algebra, with the clones and relational methods that the algebraic approach to constraint satisfaction uses.
- [The Shape of Congruence Lattices](https://doi.org/10.1090/S0065-9266-2012-00667-8) - Keith A. Kearnes and Emil W. Kiss, 2012, article, Memoirs of the American Mathematical Society. Relates the Mal'cev conditions that a variety satisfies to the shape of the congruence lattices of its algebras, the research form of commutator theory.

## Sources in the plan

Davey and Priestley, Introduction to Lattices and Order (2002); Burris and Sankappanavar, A Course in Universal Algebra (1981); Bergman, Universal Algebra: Fundamentals and Selected Topics (2012).

### Recent research in the plan

The algebraic approach to constraint satisfaction, in which the polymorphism clone of a structure decides the complexity of its problem, ended in the dichotomy theorem of Bulatov and of Zhuk (2017) (A22); the theory of the shape of congruence lattices by Kearnes and Kiss (2013); Stone and Priestley dualities as a tool for regular languages and for logic in computer science; the formalization of lattice theory in Mathlib, where universal algebra itself has little support.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Order` (`Lattice.lean`, `ModularLattice.lean`, `BooleanAlgebra`, `Birkhoff.lean`, `Heyting`), `Mathlib/Topology/Category/Profinite`, `Mathlib/Algebra/Order/Group`, `Mathlib/Algebra/Order/Archimedean`. Clones and varieties of algebras have little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
