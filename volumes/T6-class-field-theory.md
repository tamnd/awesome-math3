# T6 Class Field Theory

This page in Vietnamese: [Tiếng Việt](../vi/volumes/T6-class-field-theory.md).

[Awesome Math 3.0](../README.md) / [Number theory](../shelves/T-number-theory.md) / T6

Graduate. Status: being written. Size: 480 pages. 0 of 12 chapters written.

## Read it

- [Read online](https://math3.tamnd.com/read/t6/) - The handbook volume on the website, chapter by chapter.

## Before and after

Read first: [T5 Local Fields](../volumes/T5-local-fields.md), [A10 Homological Algebra](../volumes/A10-homological-algebra.md).

Read next: [T11 Automorphic Forms](../volumes/T11-automorphic-forms.md), [T12 Galois Representations](../volumes/T12-galois-representations.md), [T16 Arithmetic of Elliptic Curves](../volumes/T16-arithmetic-of-elliptic-curves.md).

## Why read it

Quadratic reciprocity says how a prime splits in a quadratic field. Class field theory says the same for every abelian extension of a number field: the splitting of primes is governed by the field's own arithmetic. It is the abelian case of the Langlands program and the base of every later volume of the shelf.

**Milestone.** The Artin reciprocity law: for an abelian extension $L/K$ of number fields, the Artin map induces an isomorphism from the idele class group of $K$ modulo norms from $L$ onto $\mathrm{Gal}(L/K)$.

## Start here

The books that most chapters of this volume cite.

- **Algebraic Number Theory** - 2010, book, London Mathematical Society. The lectures of the Brighton conference of 1965, edited by Cassels and Fröhlich, with the chapters of Serre and Tate on local and global class field theory and Tate's thesis.
- [Class Field Theory](https://doi.org/10.1090/chel/366) - Emil Artin and John Tate, 2008, book, American Mathematical Society. The notes of the Artin-Tate seminar of 1951 and 1952, which give the cohomological proof of global class field theory through class formations.

## Chapters in the plan

1 Tate cohomology; 2 Cup products and class formations; 3 The cohomology of local fields; 4 Local class field theory; 5 Lubin-Tate theory; 6 Adeles and ideles; 7 The cohomology of ideles and the inequalities; 8 Artin reciprocity; 9 The existence theorem and the Hilbert class field; 10 Chebotarev's density theorem; 11 The Brauer group of a number field; 12 Tate duality.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Class Field Theory](https://doi.org/10.1090/chel/366) - Emil Artin and John Tate, 2008, book, American Mathematical Society. The notes of the Artin-Tate seminar of 1951 and 1952, which give the cohomological proof of global class field theory through class formations.
- **Algebraic Number Theory** - 2010, book, London Mathematical Society. The lectures of the Brighton conference of 1965, edited by Cassels and Fröhlich, with the chapters of Serre and Tate on local and global class field theory and Tate's thesis.
- [On the Gross-Stark conjecture](https://doi.org/10.4007/annals.2018.188.3.3) - Samit Dasgupta, Mahesh Kakde and others, 2018, article, Annals of Mathematics. Proves the Gross-Stark conjecture on the leading term of p-adic L-functions of totally real fields at s = 0.
- [On the Brumer-Stark conjecture](https://doi.org/10.4007/annals.2023.197.1.5) - Samit Dasgupta and Mahesh Kakde, 2023, article, Annals of Mathematics. The proof of the Brumer-Stark conjecture away from 2, the base of the explicit class field theory for totally real fields in the research chapter.
- [Class Field Theory](https://www.jmilne.org/math/CourseNotes/cft.html) - James S. Milne, 2020, lecture notes (free), Course notes, version 4.03. Free notes that prove local and global class field theory with group cohomology, from Lubin-Tate theory to the reciprocity law and the Chebotarev density theorem.

## Sources in the plan

Milne, Class Field Theory (lecture notes, version 4.03, 2020); Milne, Arithmetic Duality Theorems (2006); Neukirch, Algebraic Number Theory (1999); Serre, Local Fields (1979); Artin and Tate, Class Field Theory (2009); Cassels and Fröhlich (editors), Algebraic Number Theory (2010); Cox, Primes of the Form x² + ny² (2013); Neukirch, Schmidt and Wingberg, Cohomology of Number Fields (2008).

## People

The people whose works this volume cites most, and the people chosen for it.

- **Mahesh Kakde** - Volumes: [T6](../volumes/T6-class-field-theory.md), [T15](../volumes/T15-iwasawa-theory.md). Cited works: 2.
- **Samit Dasgupta** - Volumes: [T6](../volumes/T6-class-field-theory.md), [T15](../volumes/T15-iwasawa-theory.md). Cited works: 2.

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [On the Brumer-Stark conjecture](https://doi.org/10.4007/annals.2023.197.1.5) - Samit Dasgupta and Mahesh Kakde, 2023, article, Annals of Mathematics. The proof of the Brumer-Stark conjecture away from 2, the base of the explicit class field theory for totally real fields in the research chapter.
- [Class Field Theory](https://www.jmilne.org/math/CourseNotes/cft.html) - James S. Milne, 2020, lecture notes (free), Course notes, version 4.03. Free notes that prove local and global class field theory with group cohomology, from Lubin-Tate theory to the reciprocity law and the Chebotarev density theorem.

## Recent research in the plan

The Brumer-Stark conjecture (Dasgupta and Kakde, 2023) and their explicit class field theory for totally real fields, a form of Hilbert's twelfth problem; the Gross-Stark conjecture (Dasgupta, Kakde and Ventullo, 2018); rigid meromorphic cocycles of Darmon and Vonk, a conjectural explicit class field theory for real quadratic fields; the geometrization of the local Langlands correspondence by Fargues and Scholze (2021, in Astérisque 2026), in which local class field theory is the case of tori.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/RepresentationTheory/Homological/GroupCohomology` (`Hilbert90.lean`), `Mathlib/NumberTheory/NumberField/AdeleRing.lean`, `Mathlib/FieldTheory/AbsoluteGaloisGroup.lean`, `Mathlib/FieldTheory/KrullTopology.lean`, `Mathlib/NumberTheory/Cyclotomic`. Class field theory itself is not in Mathlib; its theorems are stated with a written reason.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `90b7cc1`, 1 January 2027, release v0.1.98. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
