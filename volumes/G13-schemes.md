# G13 Schemes

[Awesome Math 3.0](../README.md) / [Geometry and topology](../shelves/G-geometry-and-topology.md) / G13

Graduate. Status: released. Size: 502 pages.

## Read it

- [Read online](https://math3.tamnd.com/read/g13/) - The handbook volume on the website, chapter by chapter.
- [PDF](https://github.com/tamnd/math3-handbook/releases/latest/download/G13-schemes.pdf) - The handbook volume as one PDF, from the latest release.
- [EPUB](https://github.com/tamnd/math3-handbook/releases/latest/download/G13-schemes.epub) - The handbook volume as an e-book, from the latest release.
- [PDF in Vietnamese](https://github.com/tamnd/math3-handbook/releases/latest/download/G13-schemes-vi.pdf) - The Vietnamese edition as one PDF.
- [EPUB in Vietnamese](https://github.com/tamnd/math3-handbook/releases/latest/download/G13-schemes-vi.epub) - The Vietnamese edition as an e-book.

## Before and after

Read first: [G7 Algebraic Varieties](../volumes/G7-algebraic-varieties.md), [F6 Category Theory](../volumes/F6-category-theory.md).

Read next: [G14 Cohomology of Schemes](../volumes/G14-cohomology-of-schemes.md), [X6 Condensed Mathematics](../volumes/X6-condensed-mathematics.md).

## Why read it

Schemes put number theory and geometry in one language: the ring of integers and a plane curve become spaces of the same kind. This volume teaches you that language, so that you can read modern algebraic geometry and arithmetic geometry.

**Milestone.** Projective morphisms are proper, proved with the valuative criterion of properness.

## Start here

The books that most chapters of this volume cite.

- [The Rising Sea: Foundations of Algebraic Geometry](https://doi.org/10.1515/9780691268682) - Ravi Vakil, 2025, book, Princeton University Press. Foundations of algebraic geometry through exercises. Chapter 2 is about sheaves.
- [Algebraic Geometry](https://doi.org/10.1007/978-1-4757-3849-0) - Robin Hartshorne, 1977, book, Springer. Chapter III treats the cohomology of schemes. Section 9 of that chapter is on flat morphisms, with the theorem on Hilbert polynomials in flat projective families.
- [Algebraic Geometry I: Schemes, with Examples and Exercises](https://doi.org/10.1007/978-3-8348-9722-0) - Ulrich Görtz and Torsten Wedhorn, 2010, book, Vieweg+Teubner. A first course on schemes with many worked examples. Chapter 2 introduces sheaves, locally ringed spaces and the spectrum of a ring.
- [The Geometry of Schemes](https://doi.org/10.1007/b97680) - David Eisenbud and Joe Harris, 2000, book, Springer. Explains schemes by many examples and pictures. Chapter I has the definitions, and Chapter II has reduced and nonreduced schemes, arithmetic schemes and the spectrum of Z[x].
- [Foundations of Algebraic Geometry](https://doi.org/10.1090/coll/029) - André Weil, 1946, book, American Mathematical Society. Founds intersection theory over any field, and defines abstract varieties that are put together from affine pieces.

## Chapters

### 1. Sheaves and locally ringed spaces

[Read the chapter online](https://math3.tamnd.com/read/g13/locally-ringed-spaces/).

Key ideas: sheaf on a basis, gluing data for sheaves, support of a section, ringed space, structure sheaf, local homomorphism of local rings, locally ringed space.

- [Algebraic Geometry](https://doi.org/10.1007/978-1-4757-3849-0) - Robin Hartshorne, 1977, book, Springer. Chapter III treats the cohomology of schemes. Section 9 of that chapter is on flat morphisms, with the theorem on Hilbert polynomials in flat projective families.
- [Algebraic Geometry I: Schemes, with Examples and Exercises](https://doi.org/10.1007/978-3-8348-9722-0) - Ulrich Görtz and Torsten Wedhorn, 2010, book, Vieweg+Teubner. A first course on schemes with many worked examples. Chapter 2 introduces sheaves, locally ringed spaces and the spectrum of a ring.
- [The Rising Sea: Foundations of Algebraic Geometry](https://doi.org/10.1515/9780691268682) - Ravi Vakil, 2025, book, Princeton University Press. Foundations of algebraic geometry through exercises. Chapter 2 is about sheaves.
- [L'anneau d'homologie d'une représentation](https://zbmath.org/?q=an:0060.40801) - Jean Leray, 1946, article (free), Comptes rendus hebdomadaires des séances de l'Académie des Sciences. In French. One of the notes in which Leray introduced sheaves (faisceaux) and spectral sequences to study the homology of a continuous map. His sheaves assign modules to the closed sets of a space.
- [Faisceaux sur un espace topologique. I](https://www.numdam.org/item/SHC_1950-1951__3__A14_0/) - Henri Cartan, 1951, article (free), Séminaire Henri Cartan, Cohomologie des groupes, suite spectrale, faisceaux. In French, a talk of the seminar of 1950/51. Defines a sheaf on a topological space by its stalks, as a space with a projection to the base that is locally a homeomorphism.
- [Éléments de géométrie algébrique. I. Le langage des schémas](https://www.numdam.org/item/PMIHES_1960__4__5_0/) - Alexander Grothendieck, 1960, article (free), Publications mathématiques de l'IHÉS. [doi](https://doi.org/10.1007/BF02684778). In French, written with the collaboration of Jean Dieudonné. The first part of the Éléments. It begins with ringed spaces and develops the language of schemes.
- [On rings of continuous functions on topological spaces](https://zbmath.org/3035106) - Israel Gelfand and Andrey Kolmogorov, 1939, article, Comptes Rendus (Doklady) de l'Académie des Sciences de l'URSS, Nouvelle Série. Shows that a compact Hausdorff space is determined up to homeomorphism by the ring of the continuous functions on it.
- [Faisceaux algébriques cohérents](https://doi.org/10.2307/1969915) - Jean-Pierre Serre, 1955, article, Annals of Mathematics. In French. Founds the theory of coherent sheaves on algebraic varieties, and asks whether every finitely generated projective module over a polynomial ring over a field is free.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).
- [The Stacks project](https://stacks.math.columbia.edu) - The Stacks project authors, 2026, web page (free). An open reference work on algebraic geometry with full proofs and permanent tags. The chapter Sheaves on Spaces treats sheaves on a basis, gluing, and direct and inverse images.

### 2. The spectrum of a ring

[Read the chapter online](https://math3.tamnd.com/read/g13/spectrum-of-a-ring/).

Key ideas: residue field of a point, affine line over the integers, structure sheaf of a spectrum, affine scheme, dual numbers, infinitesimal thickening.

- [Algebraic Geometry](https://doi.org/10.1007/978-1-4757-3849-0) - Robin Hartshorne, 1977, book, Springer. Chapter III treats the cohomology of schemes. Section 9 of that chapter is on flat morphisms, with the theorem on Hilbert polynomials in flat projective families.
- [The Red Book of Varieties and Schemes](https://doi.org/10.1007/b62130) - David Mumford, 1999, book, Springer. Lecture notes on varieties and schemes, first issued in 1967. Chapter II draws the spectrum of Z[x] as a plane over the line Spec Z, with its closed points, curves and generic point. The second edition adds Mumford's lectures on curves and their Jacobians.
- [The Geometry of Schemes](https://doi.org/10.1007/b97680) - David Eisenbud and Joe Harris, 2000, book, Springer. Explains schemes by many examples and pictures. Chapter I has the definitions, and Chapter II has reduced and nonreduced schemes, arithmetic schemes and the spectrum of Z[x].
- [The Rising Sea: Foundations of Algebraic Geometry](https://doi.org/10.1515/9780691268682) - Ravi Vakil, 2025, book, Princeton University Press. Foundations of algebraic geometry through exercises. Chapter 2 is about sheaves.
- [Primidealketten in allgemeinen Ringbereichen](https://doi.org/10.11588/diglit.43549) - Wolfgang Krull, 1928, article (free), Sitzungsberichte der Heidelberger Akademie der Wissenschaften, Mathematisch-naturwissenschaftliche Klasse. In German. Studies chains of prime ideals and proves the principal ideal theorem.
- [The compactness of the Riemann manifold of an abstract field of algebraic functions](https://doi.org/10.1090/S0002-9904-1944-08206-2) - Oscar Zariski, 1944, article (free), Bulletin of the American Mathematical Society. Puts a topology on the set of valuations of a field of algebraic functions and proves that this space is quasi-compact.
- [Éléments de géométrie algébrique. I. Le langage des schémas](https://www.numdam.org/item/PMIHES_1960__4__5_0/) - Alexander Grothendieck, 1960, article (free), Publications mathématiques de l'IHÉS. [doi](https://doi.org/10.1007/BF02684778). In French, written with the collaboration of Jean Dieudonné. The first part of the Éléments. It begins with ringed spaces and develops the language of schemes.
- [Prime ideal structure in commutative rings](https://doi.org/10.1090/S0002-9947-1969-0251026-X) - Melvin Hochster, 1969, article (free), Transactions of the American Mathematical Society. Defines the spectral spaces and proves that a topological space is homeomorphic to the prime spectrum of a commutative ring exactly when it is spectral.
- [Theorie der algebraischen Functionen einer Veränderlichen](https://doi.org/10.1515/crll.1882.92.181) - Richard Dedekind and Heinrich Weber, 1882, article, Journal für die reine und angewandte Mathematik. In German. Builds the theory of algebraic functions with ideals, as in number theory. Points, divisors and the Riemann-Roch theorem are defined from the field of functions.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 3. Schemes and gluing

[Read the chapter online](https://math3.tamnd.com/read/g13/schemes-and-gluing/).

Key ideas: scheme, open subscheme, A-valued point, gluing of schemes, projective n-space over a ring, affine communication lemma, reduced scheme, integral scheme and 3 more.

- [Foundations of Algebraic Geometry](https://doi.org/10.1090/coll/029) - André Weil, 1946, book, American Mathematical Society. Founds intersection theory over any field, and defines abstract varieties that are put together from affine pieces.
- [Algebraic Geometry](https://doi.org/10.1007/978-1-4757-3849-0) - Robin Hartshorne, 1977, book, Springer. Chapter III treats the cohomology of schemes. Section 9 of that chapter is on flat morphisms, with the theorem on Hilbert polynomials in flat projective families.
- [The Geometry of Schemes](https://doi.org/10.1007/b97680) - David Eisenbud and Joe Harris, 2000, book, Springer. Explains schemes by many examples and pictures. Chapter I has the definitions, and Chapter II has reduced and nonreduced schemes, arithmetic schemes and the spectrum of Z[x].
- [Algebraic Geometry I: Schemes, with Examples and Exercises](https://doi.org/10.1007/978-3-8348-9722-0) - Ulrich Görtz and Torsten Wedhorn, 2010, book, Vieweg+Teubner. A first course on schemes with many worked examples. Chapter 2 introduces sheaves, locally ringed spaces and the spectrum of a ring.
- [The Rising Sea: Foundations of Algebraic Geometry](https://doi.org/10.1515/9780691268682) - Ravi Vakil, 2025, book, Princeton University Press. Foundations of algebraic geometry through exercises. Chapter 2 is about sheaves.
- [Les schémas](https://www.numdam.org/item/SHC_1955-1956__8__A5_0/) - Claude Chevalley, 1955, article (free), Séminaire Henri Cartan. In French. Talk of 12 December 1955. Defines a schéma of a field L as a set of local rings of L that is a finite union of affine schémas, with a condition on pairs.
- [Éléments de géométrie algébrique. I. Le langage des schémas](https://www.numdam.org/item/PMIHES_1960__4__5_0/) - Alexander Grothendieck, 1960, article (free), Publications mathématiques de l'IHÉS. [doi](https://doi.org/10.1007/BF02684778). In French, written with the collaboration of Jean Dieudonné. The first part of the Éléments. It begins with ringed spaces and develops the language of schemes.
- [Faisceaux algébriques cohérents](https://doi.org/10.2307/1969915) - Jean-Pierre Serre, 1955, article, Annals of Mathematics. In French. Founds the theory of coherent sheaves on algebraic varieties, and asks whether every finitely generated projective module over a polynomial ring over a field is free.
- [Gluing schemes and a scheme without closed points](https://doi.org/10.1090/conm/386/07222) - Karl Schwede, 2005, chapter, Recent Progress in Arithmetic and Algebraic Geometry. Studies when schemes that are glued along other schemes give a scheme, and constructs a scheme without closed points.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 4. Morphisms and fibre products

[Read the chapter online](https://math3.tamnd.com/read/g13/fibre-products/).

Key ideas: S-scheme, fibre product of schemes, base change of a scheme, fibre of a morphism, open immersion of schemes, closed immersion of schemes, immersion of schemes, closed subscheme and 5 more.

- [Foundations of Algebraic Geometry](https://doi.org/10.1090/coll/029) - André Weil, 1946, book, American Mathematical Society. Founds intersection theory over any field, and defines abstract varieties that are put together from affine pieces.
- [Algebraic Geometry](https://doi.org/10.1007/978-1-4757-3849-0) - Robin Hartshorne, 1977, book, Springer. Chapter III treats the cohomology of schemes. Section 9 of that chapter is on flat morphisms, with the theorem on Hilbert polynomials in flat projective families.
- [The Geometry of Schemes](https://doi.org/10.1007/b97680) - David Eisenbud and Joe Harris, 2000, book, Springer. Explains schemes by many examples and pictures. Chapter I has the definitions, and Chapter II has reduced and nonreduced schemes, arithmetic schemes and the spectrum of Z[x].
- [Algebraic Geometry I: Schemes, with Examples and Exercises](https://doi.org/10.1007/978-3-8348-9722-0) - Ulrich Görtz and Torsten Wedhorn, 2010, book, Vieweg+Teubner. A first course on schemes with many worked examples. Chapter 2 introduces sheaves, locally ringed spaces and the spectrum of a ring.
- [The Rising Sea: Foundations of Algebraic Geometry](https://doi.org/10.1515/9780691268682) - Ravi Vakil, 2025, book, Princeton University Press. Foundations of algebraic geometry through exercises. Chapter 2 is about sheaves.
- [Éléments de géométrie algébrique. I. Le langage des schémas](https://www.numdam.org/item/PMIHES_1960__4__5_0/) - Alexander Grothendieck, 1960, article (free), Publications mathématiques de l'IHÉS. [doi](https://doi.org/10.1007/BF02684778). In French, written with the collaboration of Jean Dieudonné. The first part of the Éléments. It begins with ringed spaces and develops the language of schemes.
- [The dimension of the tensor product of two field extensions](https://doi.org/10.1112/blms/9.1.42) - Rodney Y. Sharp, 1977, article, Bulletin of the London Mathematical Society. Shows that the Krull dimension of the tensor product of two extension fields is the smaller of the two transcendence degrees.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).
- [The Stacks project](https://stacks.math.columbia.edu) - The Stacks project authors, 2026, web page (free). An open reference work on algebraic geometry with full proofs and permanent tags. The chapter Sheaves on Spaces treats sheaves on a basis, gluing, and direct and inverse images.

### 5. Properties of schemes and of morphisms

[Read the chapter online](https://math3.tamnd.com/read/g13/properties-of-morphisms/).

Key ideas: quasi-compact morphism, affine morphism, morphism of finite type, morphism of finite presentation, Chevalley's theorem on images, finite morphism of schemes, integral morphism, quasi-finite morphism and 6 more.

- [Algebraic Geometry](https://doi.org/10.1007/978-1-4757-3849-0) - Robin Hartshorne, 1977, book, Springer. Chapter III treats the cohomology of schemes. Section 9 of that chapter is on flat morphisms, with the theorem on Hilbert polynomials in flat projective families.
- [Algebraic Geometry I: Schemes, with Examples and Exercises](https://doi.org/10.1007/978-3-8348-9722-0) - Ulrich Görtz and Torsten Wedhorn, 2010, book, Vieweg+Teubner. A first course on schemes with many worked examples. Chapter 2 introduces sheaves, locally ringed spaces and the spectrum of a ring.
- [The Rising Sea: Foundations of Algebraic Geometry](https://doi.org/10.1515/9780691268682) - Ravi Vakil, 2025, book, Princeton University Press. Foundations of algebraic geometry through exercises. Chapter 2 is about sheaves.
- [Foundations of a general theory of birational correspondences](https://doi.org/10.1090/S0002-9947-1943-0008468-9) - Oscar Zariski, 1943, article (free), Transactions of the American Mathematical Society. Studies birational correspondences between algebraic varieties.
- [Schémas normaux ; morphismes ; ensembles constructibles](https://www.numdam.org/item/SHC_1955-1956__8__A7_0/) - Claude Chevalley and Henri Cartan, 1955, article (free), Séminaire Henri Cartan. In French. Defines constructible sets and proves that the image of a constructible set under a morphism is constructible (Theorem 3).
- [Éléments de géométrie algébrique IV : Étude locale des schémas et des morphismes de schémas, première partie](https://www.numdam.org/item/PMIHES_1964__20__5_0/) - Alexander Grothendieck, 1964, article (free), Publications Mathématiques de l'IHÉS. [doi](https://doi.org/10.1007/BF02684747). In French, written with the collaboration of Jean Dieudonné. Section 1 treats morphisms of finite presentation, and Theorem 1.8.4 is Chevalley's theorem on constructible images without a Noetherian condition.
- [Éléments de géométrie algébrique IV : Étude locale des schémas et des morphismes de schémas, troisième partie](https://www.numdam.org/item/PMIHES_1966__28__5_0/) - Alexander Grothendieck, 1966, article (free), Publications Mathématiques de l'IHÉS. [doi](https://doi.org/10.1007/BF02684343). In French, written with the collaboration of Jean Dieudonné. Theorem 8.10.5 spreads out properties of morphisms, Theorem 8.12.6 is Zariski's main theorem, and Theorem 13.1.3 is the semicontinuity of the fibre dimension.
- [Injective endomorphisms of varieties and schemes](https://doi.org/10.2140/pjm.1969.31.1) - James Ax, 1969, article, Pacific Journal of Mathematics. Proves that an injective polynomial map of an algebraic variety into itself is surjective, with a reduction to finite fields.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).
- [The Stacks project](https://stacks.math.columbia.edu) - The Stacks project authors, 2026, web page (free). An open reference work on algebraic geometry with full proofs and permanent tags. The chapter Sheaves on Spaces treats sheaves on a basis, gluing, and direct and inverse images.

### 6. Separated and proper morphisms, the valuative criteria

[Read the chapter online](https://math3.tamnd.com/read/g13/separated-and-proper/).

Key ideas: diagonal morphism, separated morphism, specialization of points, valuative criterion of separatedness, universally closed morphism, proper morphism of schemes, valuative criterion of properness, Nagata's compactification theorem.

- [Foundations of Algebraic Geometry](https://doi.org/10.1090/coll/029) - André Weil, 1946, book, American Mathematical Society. Founds intersection theory over any field, and defines abstract varieties that are put together from affine pieces.
- [Algebraic Geometry](https://doi.org/10.1007/978-1-4757-3849-0) - Robin Hartshorne, 1977, book, Springer. Chapter III treats the cohomology of schemes. Section 9 of that chapter is on flat morphisms, with the theorem on Hilbert polynomials in flat projective families.
- [Algebraic Geometry I: Schemes, with Examples and Exercises](https://doi.org/10.1007/978-3-8348-9722-0) - Ulrich Görtz and Torsten Wedhorn, 2010, book, Vieweg+Teubner. A first course on schemes with many worked examples. Chapter 2 introduces sheaves, locally ringed spaces and the spectrum of a ring.
- [The Rising Sea: Foundations of Algebraic Geometry](https://doi.org/10.1515/9780691268682) - Ravi Vakil, 2025, book, Princeton University Press. Foundations of algebraic geometry through exercises. Chapter 2 is about sheaves.
- [The compactness of the Riemann manifold of an abstract field of algebraic functions](https://doi.org/10.1090/S0002-9904-1944-08206-2) - Oscar Zariski, 1944, article (free), Bulletin of the American Mathematical Society. Puts a topology on the set of valuations of a field of algebraic functions and proves that this space is quasi-compact.
- [Éléments de géométrie algébrique. I. Le langage des schémas](https://www.numdam.org/item/PMIHES_1960__4__5_0/) - Alexander Grothendieck, 1960, article (free), Publications mathématiques de l'IHÉS. [doi](https://doi.org/10.1007/BF02684778). In French, written with the collaboration of Jean Dieudonné. The first part of the Éléments. It begins with ringed spaces and develops the language of schemes.
- [Éléments de géométrie algébrique II : Étude globale élémentaire de quelques classes de morphismes](https://www.numdam.org/item/PMIHES_1961__8__5_0/) - Alexander Grothendieck, 1961, article (free), Publications Mathématiques de l'IHÉS. [doi](https://doi.org/10.1007/BF02699291). In French, written with the collaboration of Jean Dieudonné. Section 5.4 defines proper morphisms, and Section 7 has the valuative criteria.
- [Imbedding of an abstract variety in a complete variety](https://doi.org/10.1215/kjm/1250524969) - Masayoshi Nagata, 1962, article (free), Journal of Mathematics of Kyoto University. Proves that every abstract variety is an open subset of a complete variety.
- [Éléments de géométrie algébrique IV : Étude locale des schémas et des morphismes de schémas, troisième partie](https://www.numdam.org/item/PMIHES_1966__28__5_0/) - Alexander Grothendieck, 1966, article (free), Publications Mathématiques de l'IHÉS. [doi](https://doi.org/10.1007/BF02684343). In French, written with the collaboration of Jean Dieudonné. Theorem 8.10.5 spreads out properties of morphisms, Theorem 8.12.6 is Zariski's main theorem, and Theorem 13.1.3 is the semicontinuity of the fibre dimension.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).
- [The Stacks project](https://stacks.math.columbia.edu) - The Stacks project authors, 2026, web page (free). An open reference work on algebraic geometry with full proofs and permanent tags. The chapter Sheaves on Spaces treats sheaves on a basis, gluing, and direct and inverse images.

### 7. Proj and projective morphisms

[Read the chapter online](https://math3.tamnd.com/read/g13/proj/).

Key ideas: Proj of a graded ring, irrelevant ideal, weighted projective space, saturation of a homogeneous ideal, projective morphism, quasi-projective morphism, blow-up of a closed subscheme, exceptional divisor of a blow-up and 1 more.

- [Algebraic Geometry](https://doi.org/10.1007/978-1-4757-3849-0) - Robin Hartshorne, 1977, book, Springer. Chapter III treats the cohomology of schemes. Section 9 of that chapter is on flat morphisms, with the theorem on Hilbert polynomials in flat projective families.
- [The Geometry of Schemes](https://doi.org/10.1007/b97680) - David Eisenbud and Joe Harris, 2000, book, Springer. Explains schemes by many examples and pictures. Chapter I has the definitions, and Chapter II has reduced and nonreduced schemes, arithmetic schemes and the spectrum of Z[x].
- [Algebraic Geometry I: Schemes, with Examples and Exercises](https://doi.org/10.1007/978-3-8348-9722-0) - Ulrich Görtz and Torsten Wedhorn, 2010, book, Vieweg+Teubner. A first course on schemes with many worked examples. Chapter 2 introduces sheaves, locally ringed spaces and the spectrum of a ring.
- [The Rising Sea: Foundations of Algebraic Geometry](https://doi.org/10.1515/9780691268682) - Ravi Vakil, 2025, book, Princeton University Press. Foundations of algebraic geometry through exercises. Chapter 2 is about sheaves.
- [Éléments de géométrie algébrique II : Étude globale élémentaire de quelques classes de morphismes](https://www.numdam.org/item/PMIHES_1961__8__5_0/) - Alexander Grothendieck, 1961, article (free), Publications Mathématiques de l'IHÉS. [doi](https://doi.org/10.1007/BF02699291). In French, written with the collaboration of Jean Dieudonné. Section 5.4 defines proper morphisms, and Section 7 has the valuative criteria.
- [Faisceaux algébriques cohérents](https://doi.org/10.2307/1969915) - Jean-Pierre Serre, 1955, article, Annals of Mathematics. In French. Founds the theory of coherent sheaves on algebraic varieties, and asks whether every finitely generated projective module over a polynomial ring over a field is free.
- [On the projective embedding of homogeneous varieties](https://doi.org/10.1515/9781400879915-009) - Wei-Liang Chow, 1957, chapter, Algebraic Geometry and Topology. Contains the result now called Chow's lemma, which relates a complete variety to a projective one by a birational morphism.
- [An example of a non-Kählerian complex-analytic deformation of Kählerian complex structures](https://doi.org/10.2307/1970426) - Heisuke Hironaka, 1962, article, Annals of Mathematics. Contains smooth complete threefolds that are not projective, made by blowing up curves in different orders near their common points.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).
- [The Stacks project](https://stacks.math.columbia.edu) - The Stacks project authors, 2026, web page (free). An open reference work on algebraic geometry with full proofs and permanent tags. The chapter Sheaves on Spaces treats sheaves on a basis, gluing, and direct and inverse images.

### 8. Quasi-coherent sheaves

[Read the chapter online](https://math3.tamnd.com/read/g13/quasi-coherent-sheaves/).

Key ideas: sheaf of modules, tensor product of sheaves of modules, sheaf of homomorphisms, pullback of a sheaf of modules, locally free sheaf, sheaf associated with a module, quasi-coherent sheaf, coherent sheaf and 6 more.

- [Algebraic Geometry](https://doi.org/10.1007/978-1-4757-3849-0) - Robin Hartshorne, 1977, book, Springer. Chapter III treats the cohomology of schemes. Section 9 of that chapter is on flat morphisms, with the theorem on Hilbert polynomials in flat projective families.
- [Algebraic Geometry I: Schemes, with Examples and Exercises](https://doi.org/10.1007/978-3-8348-9722-0) - Ulrich Görtz and Torsten Wedhorn, 2010, book, Vieweg+Teubner. A first course on schemes with many worked examples. Chapter 2 introduces sheaves, locally ringed spaces and the spectrum of a ring.
- [The Rising Sea: Foundations of Algebraic Geometry](https://doi.org/10.1515/9780691268682) - Ravi Vakil, 2025, book, Princeton University Press. Foundations of algebraic geometry through exercises. Chapter 2 is about sheaves.
- [Idéaux et modules de fonctions analytiques de variables complexes](http://www.numdam.org/item?id=BSMF_1950__78__29_0) - Henri Cartan, 1950, article (free), Bulletin de la Société Mathématique de France. [doi](https://doi.org/10.24033/bsmf.1409). In French. Gives a simpler proof of Oka's theorem and studies the local notion of coherence for ideals and modules of holomorphic functions.
- [Sur les fonctions analytiques de plusieurs variables. VII. Sur quelques notions arithmétiques](https://doi.org/10.24033/bsmf.1408) - Kiyoshi Oka, 1950, article (free), Bulletin de la Société Mathématique de France. In French. Finitely generated relations between holomorphic functions of several variables, the first theorem on coherence.
- [Sur quelques points d'algèbre homologique](https://doi.org/10.2748/tmj/1178244839) - Alexander Grothendieck, 1957, article (free), Tôhoku Mathematical Journal (2). In French, in two parts. The paper that gives the name abelian category, states the axioms AB3 to AB5 on infinite sums and filtered colimits, and uses them to build derived functors of sheaves.
- [Éléments de géométrie algébrique. I. Le langage des schémas](https://www.numdam.org/item/PMIHES_1960__4__5_0/) - Alexander Grothendieck, 1960, article (free), Publications mathématiques de l'IHÉS. [doi](https://doi.org/10.1007/BF02684778). In French, written with the collaboration of Jean Dieudonné. The first part of the Éléments. It begins with ringed spaces and develops the language of schemes.
- [Éléments de géométrie algébrique III : Étude cohomologique des faisceaux cohérents, première partie](https://doi.org/10.1007/bf02684273) - Alexander Grothendieck, 1961, article (free), Publications Mathématiques de l'IHÉS. In French, written with the collaboration of Jean Dieudonné. Section 10.2 of the preliminary Chapter 0 states the local criteria for flatness.
- [A short elementary proof of Grothendieck's theorem on algebraic vectorbundles over the projective line](https://doi.org/10.1016/0022-4049(82)90037-8) - Michiel Hazewinkel and Clyde F. Martin, 1982, article (free), Journal of Pure and Applied Algebra. Proves with matrices over polynomial rings that a vector bundle on the projective line over a field is a sum of line bundles.
- [Faisceaux algébriques cohérents](https://doi.org/10.2307/1969915) - Jean-Pierre Serre, 1955, article, Annals of Mathematics. In French. Founds the theory of coherent sheaves on algebraic varieties, and asks whether every finitely generated projective module over a polynomial ring over a field is free.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).
- [The Stacks project](https://stacks.math.columbia.edu) - The Stacks project authors, 2026, web page (free). An open reference work on algebraic geometry with full proofs and permanent tags. The chapter Sheaves on Spaces treats sheaves on a basis, gluing, and direct and inverse images.

### 9. Line bundles and divisors

[Read the chapter online](https://math3.tamnd.com/read/g13/line-bundles-and-divisors/).

Key ideas: invertible sheaf, Picard group of a scheme, prime divisor on a scheme, Weil divisor, Weil divisor class group, Cartier divisor, sheaf of a Cartier divisor, effective Cartier divisor and 5 more.

- [Foundations of Algebraic Geometry](https://doi.org/10.1090/coll/029) - André Weil, 1946, book, American Mathematical Society. Founds intersection theory over any field, and defines abstract varieties that are put together from affine pieces.
- [Algebraic Geometry](https://doi.org/10.1007/978-1-4757-3849-0) - Robin Hartshorne, 1977, book, Springer. Chapter III treats the cohomology of schemes. Section 9 of that chapter is on flat morphisms, with the theorem on Hilbert polynomials in flat projective families.
- [Commutative Algebra with a View Toward Algebraic Geometry](https://doi.org/10.1007/978-1-4612-5350-1) - David Eisenbud, 1995, book, Springer. Chapter 20 treats Fitting ideals, with the number of generators of a module and its annihilator.
- [Algebraic Geometry I: Schemes, with Examples and Exercises](https://doi.org/10.1007/978-3-8348-9722-0) - Ulrich Görtz and Torsten Wedhorn, 2010, book, Vieweg+Teubner. A first course on schemes with many worked examples. Chapter 2 introduces sheaves, locally ringed spaces and the spectrum of a ring.
- [The Rising Sea: Foundations of Algebraic Geometry](https://doi.org/10.1515/9780691268682) - Ravi Vakil, 2025, book, Princeton University Press. Foundations of algebraic geometry through exercises. Chapter 2 is about sheaves.
- [Unique factorization in regular local rings](https://doi.org/10.1073/pnas.45.5.733) - Maurice Auslander and David A. Buchsbaum, 1959, article (free), Proceedings of the National Academy of Sciences of the United States of America. Proves that every regular local ring is a unique factorization domain.
- [Éléments de géométrie algébrique II : Étude globale élémentaire de quelques classes de morphismes](https://www.numdam.org/item/PMIHES_1961__8__5_0/) - Alexander Grothendieck, 1961, article (free), Publications Mathématiques de l'IHÉS. [doi](https://doi.org/10.1007/BF02699291). In French, written with the collaboration of Jean Dieudonné. Section 5.4 defines proper morphisms, and Section 7 has the valuative criteria.
- [Every abelian group is a class group](https://doi.org/10.2140/pjm.1966.18.219) - Luther Claborn, 1966, article (free), Pacific Journal of Mathematics. Constructs a Dedekind domain whose class group is a given abelian group.
- [Misconceptions about K_X](https://doi.org/10.5169/seals-50379) - Steven L. Kleiman, 1979, article (free), L'Enseignement Mathématique. Corrects the usual definition of the sheaf of total rings of fractions on a scheme that is not integral.
- [Theorie der algebraischen Functionen einer Veränderlichen](https://doi.org/10.1515/crll.1882.92.181) - Richard Dedekind and Heinrich Weber, 1882, article, Journal für die reine und angewandte Mathematik. In German. Builds the theory of algebraic functions with ideals, as in number theory. Points, divisors and the Riemann-Roch theorem are defined from the field of functions.
- [Faisceaux algébriques cohérents](https://doi.org/10.2307/1969915) - Jean-Pierre Serre, 1955, article, Annals of Mathematics. In French. Founds the theory of coherent sheaves on algebraic varieties, and asks whether every finitely generated projective module over a polynomial ring over a field is free.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).
- [The Stacks project](https://stacks.math.columbia.edu) - The Stacks project authors, 2026, web page (free). An open reference work on algebraic geometry with full proofs and permanent tags. The chapter Sheaves on Spaces treats sheaves on a basis, gluing, and direct and inverse images.

### 10. Differentials and smooth morphisms

[Read the chapter online](https://math3.tamnd.com/read/g13/smooth-morphisms/).

Key ideas: module of Kähler differentials, conormal sheaf, sheaf of differentials, Euler sequence, smooth morphism of schemes, relative dimension, regular scheme, étale morphism and 4 more.

- [Revêtements étales et groupe fondamental (SGA 1)](https://doi.org/10.1007/BFb0058656) - Alexander Grothendieck, 1971, book (free), Springer. In French. The seminar of 1960 to 1961, with two talks by Michèle Raynaud. Exposés I to III treat étale and smooth morphisms and infinitesimal lifting. A corrected edition is arXiv:math/0206203.
- [Algebraic Geometry](https://doi.org/10.1007/978-1-4757-3849-0) - Robin Hartshorne, 1977, book, Springer. Chapter III treats the cohomology of schemes. Section 9 of that chapter is on flat morphisms, with the theorem on Hilbert polynomials in flat projective families.
- [Commutative Ring Theory](https://doi.org/10.1017/CBO9781139171762) - Hideyuki Matsumura, 1986, book, Cambridge University Press. Translated from the Japanese by Miles Reid. It is cited by its copyright year 1986, and Crossref gives the print date of January 1987. It treats flatness, dimension theory, regular sequences and depth, Cohen-Macaulay and Gorenstein rings, regular rings, completion and excellent rings, and it is the reference for the later volumes that continue this book.
- [Algebraic Geometry I: Schemes, with Examples and Exercises](https://doi.org/10.1007/978-3-8348-9722-0) - Ulrich Görtz and Torsten Wedhorn, 2010, book, Vieweg+Teubner. A first course on schemes with many worked examples. Chapter 2 introduces sheaves, locally ringed spaces and the spectrum of a ring.
- [The Rising Sea: Foundations of Algebraic Geometry](https://doi.org/10.1515/9780691268682) - Ravi Vakil, 2025, book, Princeton University Press. Foundations of algebraic geometry through exercises. Chapter 2 is about sheaves.
- [Ueber die positiven quadratischen Formen und über kettenbruchähnliche Algorithmen](https://doi.org/10.1515/crll.1891.107.278) - Hermann Minkowski, 1891, article (free), Journal für die reine und angewandte Mathematik. In German. Puts equal bodies around the points of a lattice to bound the minimum of a positive quadratic form, and applies the bound to ideals. Contains a proof that every discriminant of a number field other than the rational field has a prime factor.
- [The concept of a simple point of an abstract algebraic variety](https://doi.org/10.1090/S0002-9947-1947-0021694-1) - Oscar Zariski, 1947, article (free), Transactions of the American Mathematical Society. On the concept of a simple point of an algebraic variety.
- [Éléments de géométrie algébrique IV : Étude locale des schémas et des morphismes de schémas, quatrième partie](https://doi.org/10.1007/bf02732123) - Alexander Grothendieck, 1967, article (free), Publications Mathématiques de l'IHÉS. In French, written with the collaboration of Jean Dieudonné. Section 16 has the sheaf of differentials, Section 17 smooth, unramified and étale morphisms, with the definition by infinitesimal lifting in 17.3.1.
- [Grothendieck and differential calculus](https://doi.org/10.5802/crmath.764) - Luc Illusie, 2025, article (free), Comptes Rendus. Mathématique. A historical commentary on infinitesimal neighbourhoods, de Rham cohomology and crystalline cohomology. Says that Kähler defined the module of differentials in 1953.
- **Algebra und Differentialrechnung** - Erich Kähler, 1953, paper, Bericht über die Mathematiker-Tagung in Berlin, Januar 1953. In German. Defines the module of differentials of an algebra over a ring, as Illusie states in his article of 2025.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).
- [The Stacks project](https://stacks.math.columbia.edu) - The Stacks project authors, 2026, web page (free). An open reference work on algebraic geometry with full proofs and permanent tags. The chapter Sheaves on Spaces treats sheaves on a basis, gluing, and direct and inverse images.

### 11. Flat morphisms

[Read the chapter online](https://math3.tamnd.com/read/g13/flat-morphisms/).

Key ideas: flat morphism, flat family, faithfully flat morphism, generic freeness, flat limit, Amitsur complex, descent datum, faithfully flat descent and 2 more.

- [Revêtements étales et groupe fondamental (SGA 1)](https://doi.org/10.1007/BFb0058656) - Alexander Grothendieck, 1971, book (free), Springer. In French. The seminar of 1960 to 1961, with two talks by Michèle Raynaud. Exposés I to III treat étale and smooth morphisms and infinitesimal lifting. A corrected edition is arXiv:math/0206203.
- [Algebraic Geometry](https://doi.org/10.1007/978-1-4757-3849-0) - Robin Hartshorne, 1977, book, Springer. Chapter III treats the cohomology of schemes. Section 9 of that chapter is on flat morphisms, with the theorem on Hilbert polynomials in flat projective families.
- [Commutative Ring Theory](https://doi.org/10.1017/CBO9781139171762) - Hideyuki Matsumura, 1986, book, Cambridge University Press. Translated from the Japanese by Miles Reid. It is cited by its copyright year 1986, and Crossref gives the print date of January 1987. It treats flatness, dimension theory, regular sequences and depth, Cohen-Macaulay and Gorenstein rings, regular rings, completion and excellent rings, and it is the reference for the later volumes that continue this book.
- [Commutative Algebra with a View Toward Algebraic Geometry](https://doi.org/10.1007/978-1-4612-5350-1) - David Eisenbud, 1995, book, Springer. Chapter 20 treats Fitting ideals, with the number of generators of a module and its annihilator.
- [The Geometry of Schemes](https://doi.org/10.1007/b97680) - David Eisenbud and Joe Harris, 2000, book, Springer. Explains schemes by many examples and pictures. Chapter I has the definitions, and Chapter II has reduced and nonreduced schemes, arithmetic schemes and the spectrum of Z[x].
- [Algebraic Geometry I: Schemes, with Examples and Exercises](https://doi.org/10.1007/978-3-8348-9722-0) - Ulrich Görtz and Torsten Wedhorn, 2010, book, Vieweg+Teubner. A first course on schemes with many worked examples. Chapter 2 introduces sheaves, locally ringed spaces and the spectrum of a ring.
- [The Rising Sea: Foundations of Algebraic Geometry](https://doi.org/10.1515/9780691268682) - Ravi Vakil, 2025, book, Princeton University Press. Foundations of algebraic geometry through exercises. Chapter 2 is about sheaves.
- [Géométrie algébrique et géométrie analytique](https://doi.org/10.5802/aif.59) - Jean-Pierre Serre, 1956, article (free), Annales de l'Institut Fourier. In French. Compares algebraic and analytic varieties over the complex numbers. It defines flat modules and uses them to compare the local rings of the two kinds.
- [Simple algebras and cohomology groups of arbitrary fields](https://doi.org/10.1090/s0002-9947-1959-0101265-7) - Shimshon A. Amitsur, 1959, article (free), Transactions of the American Mathematical Society. The paper that the Amitsur complex is named after. It studies simple algebras over a field with cohomology groups of field extensions.
- [Éléments de géométrie algébrique IV : Étude locale des schémas et des morphismes de schémas, seconde partie](https://doi.org/10.1007/bf02684322) - Alexander Grothendieck, 1965, article (free), Publications Mathématiques de l'IHÉS. In French, written with the collaboration of Jean Dieudonné. Section 2.3 shows that generizations lift along flat morphisms, and Section 6.1 has the dimension formula for flat local homomorphisms.
- [Éléments de géométrie algébrique IV : Étude locale des schémas et des morphismes de schémas, quatrième partie](https://doi.org/10.1007/bf02732123) - Alexander Grothendieck, 1967, article (free), Publications Mathématiques de l'IHÉS. In French, written with the collaboration of Jean Dieudonné. Section 16 has the sheaf of differentials, Section 17 smooth, unramified and étale morphisms, with the definition by infinitesimal lifting in 17.3.1.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).
- [The Stacks project](https://stacks.math.columbia.edu) - The Stacks project authors, 2026, web page (free). An open reference work on algebraic geometry with full proofs and permanent tags. The chapter Sheaves on Spaces treats sheaves on a basis, gluing, and direct and inverse images.

### 12. The functor of points

[Read the chapter online](https://math3.tamnd.com/read/g13/functor-of-points/).

Key ideas: functor of points, Zariski sheaf, open subfunctor, Grassmannian scheme, projective bundle, tangent space of a functor, group scheme, scheme of n-th roots of unity and 2 more.

- [Algebraic Geometry](https://doi.org/10.1007/978-1-4757-3849-0) - Robin Hartshorne, 1977, book, Springer. Chapter III treats the cohomology of schemes. Section 9 of that chapter is on flat morphisms, with the theorem on Hilbert polynomials in flat projective families.
- [The Red Book of Varieties and Schemes](https://doi.org/10.1007/b62130) - David Mumford, 1999, book, Springer. Lecture notes on varieties and schemes, first issued in 1967. Chapter II draws the spectrum of Z[x] as a plane over the line Spec Z, with its closed points, curves and generic point. The second edition adds Mumford's lectures on curves and their Jacobians.
- [The Geometry of Schemes](https://doi.org/10.1007/b97680) - David Eisenbud and Joe Harris, 2000, book, Springer. Explains schemes by many examples and pictures. Chapter I has the definitions, and Chapter II has reduced and nonreduced schemes, arithmetic schemes and the spectrum of Z[x].
- [Fundamental Algebraic Geometry: Grothendieck's FGA Explained](https://doi.org/10.1090/surv/123) - Barbara Fantechi, Lothar Göttsche and others, 2005, book, American Mathematical Society. Six parts that explain talks of Grothendieck in the Séminaire Bourbaki with full proofs. Nitsure constructs the Hilbert and Quot schemes, and Kleiman the Picard scheme.
- [Algebraic Geometry I: Schemes, with Examples and Exercises](https://doi.org/10.1007/978-3-8348-9722-0) - Ulrich Görtz and Torsten Wedhorn, 2010, book, Vieweg+Teubner. A first course on schemes with many worked examples. Chapter 2 introduces sheaves, locally ringed spaces and the spectrum of a ring.
- [The Rising Sea: Foundations of Algebraic Geometry](https://doi.org/10.1515/9780691268682) - Ravi Vakil, 2025, book, Princeton University Press. Foundations of algebraic geometry through exercises. Chapter 2 is about sheaves.
- [Éléments de géométrie algébrique. I. Le langage des schémas](https://www.numdam.org/item/PMIHES_1960__4__5_0/) - Alexander Grothendieck, 1960, article (free), Publications mathématiques de l'IHÉS. [doi](https://doi.org/10.1007/BF02684778). In French, written with the collaboration of Jean Dieudonné. The first part of the Éléments. It begins with ringed spaces and develops the language of schemes.
- [Éléments de géométrie algébrique III : Étude cohomologique des faisceaux cohérents, première partie](https://doi.org/10.1007/bf02684273) - Alexander Grothendieck, 1961, article (free), Publications Mathématiques de l'IHÉS. In French, written with the collaboration of Jean Dieudonné. Section 10.2 of the preliminary Chapter 0 states the local criteria for flatness.
- [Techniques de construction et théorèmes d'existence en géométrie algébrique. IV : les schémas de Hilbert](https://www.numdam.org/item/SB_1960-1961__6__249_0/) - Alexander Grothendieck, 1961, article (free), Séminaire Bourbaki. In French, exposé 221 of the year 1960/61. Section 3 constructs the scheme of quotients of a coherent sheaf on a projective scheme over a Noetherian base, with the Hilbert scheme as a special case. Corollary 5.3 finds the tangent spaces.
- **On the homology theory of modules** - Nobuo Yoneda, 1954, article, Journal of the Faculty of Science, University of Tokyo, Section I. Studies the groups Ext of modules by classes of extensions, without resolutions. The lemma that carries Yoneda's name appeared in this setting, for the functors of modules to abelian groups.
- **Groupes algébriques et groupes formels** - Pierre Cartier, 1962, paper, Colloque sur la théorie des groupes algébriques, Bruxelles, 1962. In French. Defines an algebraic group as a representable functor from commutative algebras to groups, and describes a duality between commutative algebraic groups and commutative formal groups (review Zbl 0173.49001).
- [Formalising perfectoid spaces](https://doi.org/10.1145/3372885.3373830) - Kevin Buzzard, Johan Commelin and others, 2020, paper, Proceedings of the 9th ACM SIGPLAN International Conference on Certified Programs and Proofs. Describes a formal definition of perfectoid spaces in Lean, and what the authors learned about writing modern definitions in a proof assistant.
- [Liquid tensor experiment](https://doi.org/10.1080/10586458.2021.1926016) - Peter Scholze, 2022, article, Experimental Mathematics. The challenge to formalize the main theorem on liquid real vector spaces of Clausen and Scholze, first posted on the Xena blog on 5 December 2020, in a slightly edited form.
- [lean-liquid: the Liquid Tensor Experiment](https://github.com/leanprover-community/lean-liquid) - Johan Commelin and Adam Topaz, 2022, software (free). The Lean 3 repository of the Liquid Tensor Experiment, with many contributors. Its history from 30 November 2020 gives the data of Section 10.3.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).
- [The Stacks project](https://stacks.math.columbia.edu) - The Stacks project authors, 2026, web page (free). An open reference work on algebraic geometry with full proofs and permanent tags. The chapter Sheaves on Spaces treats sheaves on a basis, gluing, and direct and inverse images.

## People

The people whose works this volume cites most, and the people chosen for it.

- [Jean-Pierre Serre](https://mathshistory.st-andrews.ac.uk/Biographies/Serre/) - Born 1926, Algebraic geometry, number theory and representation theory. Wrote the short texts on linear representations of finite groups, local fields, semisimple Lie algebras and trees that the volumes of shelves A and T cite. Volumes: [F6](../volumes/F6-category-theory.md), [A2](../volumes/A2-advanced-linear-algebra.md), [A5](../volumes/A5-galois-theory.md), [A6](../volumes/A6-modules.md), [A7](../volumes/A7-commutative-algebra.md), [A8](../volumes/A8-representations-of-finite-groups.md), [A9](../volumes/A9-lie-algebras.md), [A10](../volumes/A10-homological-algebra.md) and 11 more. Cited works: 14.
- [Hermann Minkowski](https://mathshistory.st-andrews.ac.uk/Biographies/Minkowski/) - 1864 to 1909, Geometry of numbers and quadratic forms. Founded the geometry of numbers with lattices and convex bodies, used it to bound the ideals of a number field, and gave the invariants of rational quadratic forms. Volumes: [N2](../volumes/N2-multivariable-calculus.md), [N6](../volumes/N6-measure.md), [G2](../volumes/G2-classical-geometry.md), [G12](../volumes/G12-lie-groups.md), [G13](../volumes/G13-schemes.md), [T2](../volumes/T2-algebraic-number-theory.md), [T5](../volumes/T5-local-fields.md), [T8](../volumes/T8-diophantine-approximation.md) and 4 more. Cited works: 4.
- [Johan Commelin](https://leanprover-community.github.io/teams/moderation.html) - Arithmetic geometry and formalized mathematics. Directs the Mathlib Initiative and co-wrote the Lean formalizations of perfectoid spaces, Witt vectors and the Liquid Tensor Experiment. Volumes: [F4](../volumes/F4-formal-mathematics.md), [G13](../volumes/G13-schemes.md), [T5](../volumes/T5-local-fields.md). Cited works: 4.
- [Peter Scholze](https://people.mpim-bonn.mpg.de/scholze/) - Born 1987, Arithmetic geometry. Defined perfectoid fields and spaces and their tilts, and set the challenge of the liquid tensor experiment in Lean. Volumes: [A10](../volumes/A10-homological-algebra.md), [A21](../volumes/A21-representations-of-p-adic-groups.md), [A33](../volumes/A33-trace-methods.md), [G13](../volumes/G13-schemes.md), [T5](../volumes/T5-local-fields.md), [T8](../volumes/T8-diophantine-approximation.md), [T14](../volumes/T14-p-adic-hodge-theory.md). Cited works: 9.
- [Richard Dedekind](https://mathshistory.st-andrews.ac.uk/Biographies/Dedekind/) - 1831 to 1916, Algebraic number theory and the foundations of the numbers. Defined ideals, the ring of integers of a number field and the different, and built the real numbers from cuts of the rationals. Volumes: [S12](../volumes/S12-geometry-and-transformations.md), [S16](../volumes/S16-euclidean-geometry.md), [S18](../volumes/S18-exponentials-and-logarithms.md), [F1](../volumes/F1-proofs.md), [F2](../volumes/F2-logic.md), [F3](../volumes/F3-set-theory.md), [F5](../volumes/F5-computability.md), [A4](../volumes/A4-rings.md) and 9 more. Cited works: 10.
- [Wolfgang Krull](https://mathshistory.st-andrews.ac.uk/Biographies/Krull/) - 1899 to 1971, Commutative algebra. Proved the principal ideal theorem, built the dimension theory of local rings and the theory of general valuations, and gave the Galois theory of infinite extensions with its topology. Volumes: [A4](../volumes/A4-rings.md), [A5](../volumes/A5-galois-theory.md), [A6](../volumes/A6-modules.md), [A7](../volumes/A7-commutative-algebra.md), [G7](../volumes/G7-algebraic-varieties.md), [G13](../volumes/G13-schemes.md), [T5](../volumes/T5-local-fields.md). Cited works: 7.
- **Alexander Grothendieck** - Volumes: [F6](../volumes/F6-category-theory.md), [A7](../volumes/A7-commutative-algebra.md), [A10](../volumes/A10-homological-algebra.md), [G13](../volumes/G13-schemes.md), [P8](../volumes/P8-high-dimensional-probability.md). Cited works: 11.
- **Henri Cartan** - Volumes: [A6](../volumes/A6-modules.md), [A10](../volumes/A10-homological-algebra.md), [G1](../volumes/G1-topology.md), [G5](../volumes/G5-algebraic-topology.md), [G7](../volumes/G7-algebraic-varieties.md), [G13](../volumes/G13-schemes.md). Cited works: 5.
- **Oscar Zariski** - Volumes: [A7](../volumes/A7-commutative-algebra.md), [G7](../volumes/G7-algebraic-varieties.md), [G13](../volumes/G13-schemes.md). Cited works: 7.
- **Claude Chevalley** - Volumes: [A2](../volumes/A2-advanced-linear-algebra.md), [A7](../volumes/A7-commutative-algebra.md), [A10](../volumes/A10-homological-algebra.md), [G4](../volumes/G4-manifolds.md), [G7](../volumes/G7-algebraic-varieties.md), [G12](../volumes/G12-lie-groups.md), [G13](../volumes/G13-schemes.md), [T5](../volumes/T5-local-fields.md) and 1 more. Cited works: 8.
- **David Eisenbud** - Volumes: [A6](../volumes/A6-modules.md), [A7](../volumes/A7-commutative-algebra.md), [A10](../volumes/A10-homological-algebra.md), [A16](../volumes/A16-cohen-macaulay-rings.md), [G7](../volumes/G7-algebraic-varieties.md), [G13](../volumes/G13-schemes.md). Cited works: 6.
- **Luc Illusie** - Volumes: [G13](../volumes/G13-schemes.md). Cited works: 2.

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).
- [The Stacks project](https://stacks.math.columbia.edu) - The Stacks project authors, 2026, web page (free). An open reference work on algebraic geometry with full proofs and permanent tags. The chapter Sheaves on Spaces treats sheaves on a basis, gluing, and direct and inverse images.
- [Grothendieck and differential calculus](https://doi.org/10.5802/crmath.764) - Luc Illusie, 2025, article (free), Comptes Rendus. Mathématique. A historical commentary on infinitesimal neighbourhoods, de Rham cohomology and crystalline cohomology. Says that Kähler defined the module of differentials in 1953.
- [lean-liquid: the Liquid Tensor Experiment](https://github.com/leanprover-community/lean-liquid) - Johan Commelin and Adam Topaz, 2022, software (free). The Lean 3 repository of the Liquid Tensor Experiment, with many contributors. Its history from 30 November 2020 gives the data of Section 10.3.
- [Liquid tensor experiment](https://doi.org/10.1080/10586458.2021.1926016) - Peter Scholze, 2022, article, Experimental Mathematics. The challenge to formalize the main theorem on liquid real vector spaces of Clausen and Scholze, first posted on the Xena blog on 5 December 2020, in a slightly edited form.
- [Formalising perfectoid spaces](https://doi.org/10.1145/3372885.3373830) - Kevin Buzzard, Johan Commelin and others, 2020, paper, Proceedings of the 9th ACM SIGPLAN International Conference on Certified Programs and Proofs. Describes a formal definition of perfectoid spaces in Lean, and what the authors learned about writing modern definitions in a proof assistant.

### Recent research in the plan

Schemes, their morphisms and the valuative criteria in Mathlib, and the definition of perfectoid spaces in Lean (Buzzard, Commelin and Massot, 2020). The Liquid Tensor Experiment, which checked a theorem of Clausen and Scholze in Lean (2022). Condensed mathematics (Clausen and Scholze) as a common setting for algebraic and analytic geometry.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/AlgebraicGeometry` (`Scheme.lean`, `Spec`, `Gluing.lean`, `Pullbacks.lean`, `Morphisms` with `Proper.lean`, `Separated.lean`, `Smooth.lean`, `Flat.lean`, `ProjectiveSpectrum`, `Modules`, `ValuativeCriterion.lean`), `Mathlib/Topology/Sheaves`. Mathlib covers much of this volume.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
