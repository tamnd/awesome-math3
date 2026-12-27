# T6 Class Field Theory

[Awesome Math 3.0](../README.md) / [Number theory](../shelves/T-number-theory.md) / T6

Graduate. Status: planned. Size: 450 pages.

## Before and after

Read first: [T5 Local Fields](../volumes/T5-local-fields.md), [A10 Homological Algebra](../volumes/A10-homological-algebra.md).

Read next: [T11 Automorphic Forms](../volumes/T11-automorphic-forms.md), [T12 Galois Representations](../volumes/T12-galois-representations.md), [T16 Arithmetic of Elliptic Curves](../volumes/T16-arithmetic-of-elliptic-curves.md).

## Why read it

Quadratic reciprocity says how a prime splits in a quadratic field. Class field theory says the same for every abelian extension of a number field: the splitting of primes is governed by the field's own arithmetic. It is the abelian case of the Langlands program and the base of every later volume of the shelf.

**Milestone.** The Artin reciprocity law: for an abelian extension $L/K$ of number fields, the Artin map induces an isomorphism from the idele class group of $K$ modulo norms from $L$ onto $\mathrm{Gal}(L/K)$.

## Chapters in the plan

1 Galois cohomology of local and global fields; 2 Tate cohomology and the cohomology of cyclic groups; 3 Local class field theory; 4 Lubin-Tate theory; 5 Adeles and ideles; 6 Global class field theory; 7 Artin reciprocity; 8 The Chebotarev density theorem; 9 The Hilbert class field and class field towers; 10 Brauer groups of local and global fields; 11 Tate duality and the Poitou-Tate sequence.

## Sources in the plan

Cassels and Fröhlich (editors), Algebraic Number Theory (2010); Artin and Tate, Class Field Theory (2009); Milne, Class Field Theory (lecture notes); Neukirch, Schmidt and Wingberg, Cohomology of Number Fields (2008).

### Recent research in the plan

The Brumer-Stark conjecture (Dasgupta and Kakde, 2023) and their explicit class field theory for totally real fields, a form of Hilbert's twelfth problem; the Gross-Stark conjecture (Dasgupta, Kakde and Ventullo, 2018); rigid meromorphic cocycles of Darmon and Vonk, a conjectural explicit class field theory for real quadratic fields; the Fargues-Scholze geometrization (2021), in which local class field theory is the case of tori.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/RepresentationTheory/Homological/GroupCohomology` (`Hilbert90.lean`), `Mathlib/NumberTheory/NumberField/AdeleRing.lean`, `Mathlib/FieldTheory/AbsoluteGaloisGroup.lean`, `Mathlib/FieldTheory/KrullTopology.lean`, `Mathlib/NumberTheory/Cyclotomic`. Class field theory itself is not in Mathlib; its theorems are stated with a written reason.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
