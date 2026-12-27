# T5 Local Fields

[Awesome Math 3.0](../README.md) / [Number theory](../shelves/T-number-theory.md) / T5

Graduate. Status: released. Size: 510 pages.

## Read it

- [Read online](https://math3.tamnd.com/read/t5/) - The handbook volume on the website, chapter by chapter.
- [PDF](https://github.com/tamnd/math3-handbook/releases/latest/download/T5-local-fields.pdf) - The handbook volume as one PDF, from the latest release.
- [EPUB](https://github.com/tamnd/math3-handbook/releases/latest/download/T5-local-fields.epub) - The handbook volume as an e-book, from the latest release.
- [PDF in Vietnamese](https://github.com/tamnd/math3-handbook/releases/latest/download/T5-local-fields-vi.pdf) - The Vietnamese edition as one PDF.
- [EPUB in Vietnamese](https://github.com/tamnd/math3-handbook/releases/latest/download/T5-local-fields-vi.epub) - The Vietnamese edition as an e-book.

## Before and after

Read first: [T2 Algebraic Number Theory](../volumes/T2-algebraic-number-theory.md), [G1 Topology](../volumes/G1-topology.md).

Read next: [A21 Representations of p-adic Groups](../volumes/A21-representations-of-p-adic-groups.md), [T6 Class Field Theory](../volumes/T6-class-field-theory.md).

## Why read it

To solve an equation in integers, first solve it modulo every power of every prime. The p-adic numbers collect that information into one field, where analysis works and Hensel's lemma lifts solutions. This volume studies the fields $\mathbb{Q}_p$ and their extensions, and proves the first local-global principle.

**Milestone.** The Hasse-Minkowski theorem: a quadratic form over $\mathbb{Q}$ represents zero if and only if it does so over $\mathbb{R}$ and over every $\mathbb{Q}_p$.

## Start here

The books that most chapters of this volume cite.

- **Algebraic Number Theory** - Jürgen Neukirch, 1999, book, Springer. A graduate text on number fields, local fields, class field theory and zeta functions. Section 13 of Chapter VII proves Chebotarev's density theorem with Dirichlet densities.
- [Local Fields](https://doi.org/10.1007/978-1-4757-5673-9) - Jean-Pierre Serre, 1979, book, Springer. Translated from the French by Marvin Jay Greenberg. Its third part treats group cohomology and Galois cohomology, and the fourth part uses them for local class field theory.
- [Local Fields](https://doi.org/10.1017/CBO9781139171885) - J. W. S. Cassels, 1986, book, Cambridge University Press. A course on fields with a valuation, with many applications to equations. Chapters 1 to 3 treat general valuations, the theorems of Ostrowski and weak approximation, and archimedean valuations.
- **Theorie der algebraischen Zahlen** - Kurt Hensel, 1908, book (free), B. G. Teubner. In German. The first volume, and the only one that appeared (Leipzig, xi + 349 pages). It builds the theory of algebraic numbers on the p-adic numbers.
- [A Course in Arithmetic](https://doi.org/10.1007/978-1-4684-9884-4) - Jean-Pierre Serre, 1973, book, Springer. Chapter IV classifies the quadratic forms over the finite fields, the p-adic fields and the rational numbers. Over a finite field of odd order the rank and the discriminant decide the class.

## Chapters

### 1. Absolute values and Ostrowski's theorem

[Read the chapter online](https://math3.tamnd.com/read/t5/absolute-values/).

Key ideas: valued field, place of a field, residue field of a valued field, weak approximation theorem, Gauss norm, Ostrowski's theorem on complete fields.

- [Local Fields](https://doi.org/10.1017/CBO9781139171885) - J. W. S. Cassels, 1986, book, Cambridge University Press. A course on fields with a valuation, with many applications to equations. Chapters 1 to 3 treat general valuations, the theorems of Ostrowski and weak approximation, and archimedean valuations.
- **p-adic Numbers: An Introduction** - Fernando Q. Gouvêa, 1997, book, Springer. A first course on the p-adic numbers. It starts from the p-adic absolute value, proves Ostrowski's theorem and builds the p-adic numbers as a completion.
- **Algebraic Number Theory** - Jürgen Neukirch, 1999, book, Springer. A graduate text on number fields, local fields, class field theory and zeta functions. Section 13 of Chapter VII proves Chebotarev's density theorem with Dirichlet densities.
- [Axiomatic characterization of fields by the product formula for valuations](https://doi.org/10.1090/S0002-9904-1945-08383-9) - Emil Artin and George Whaples, 1945, article (free), Bulletin of the American Mathematical Society. Shows that the product formula, together with one condition on a place, characterizes the finite extensions of the rational numbers and the fields of algebraic functions of one variable. It also proves the approximation theorem for finitely many absolute values.
- [Theorie der algebraischen Functionen einer Veränderlichen](https://doi.org/10.1515/crll.1882.92.181) - Richard Dedekind and Heinrich Weber, 1882, article, Journal für die reine und angewandte Mathematik. In German. Builds the theory of algebraic functions with ideals, as in number theory. Points, divisors and the Riemann-Roch theorem are defined from the field of functions.
- [Über Limesbildung und allgemeine Körpertheorie](https://doi.org/10.1515/crll.1913.142.211) - József Kürschák, 1913, article, Journal für die reine und angewandte Mathematik. In German. Defines an absolute value on an arbitrary field and completes a field with an absolute value.
- [Über einige Fragen der allgemeinen Körpertheorie](https://doi.org/10.1515/crll.1913.143.255) - Alexander Ostrowski, 1913, article, Journal für die reine und angewandte Mathematik. In German. An early paper on the general fields with an absolute value that Kürschák had defined in the same journal.
- [Über einige Lösungen der Funktionalgleichung φ(x)·φ(y) = φ(xy)](https://doi.org/10.1007/BF02422947) - Alexander Ostrowski, 1916, article, Acta Mathematica. In German. Proves that each absolute value on the rational numbers is trivial, a power of the usual one, or a power of a p-adic one.
- [Allgemeine Bewertungstheorie](https://doi.org/10.1515/crll.1932.167.160) - Wolfgang Krull, 1932, article, Journal für die reine und angewandte Mathematik. In German. Defines valuations with values in an arbitrary ordered abelian group, and shows that an integrally closed domain is an intersection of valuation rings of its field of fractions.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 2. Completions

[Read the chapter online](https://math3.tamnd.com/read/t5/completions/).

Key ideas: formal Laurent series, expansion in a uniformizer, local field, normalized absolute value, global field.

- **Theorie der algebraischen Zahlen** - Kurt Hensel, 1908, book (free), B. G. Teubner. In German. The first volume, and the only one that appeared (Leipzig, xi + 349 pages). It builds the theory of algebraic numbers on the p-adic numbers.
- [Local Fields](https://doi.org/10.1007/978-1-4757-5673-9) - Jean-Pierre Serre, 1979, book, Springer. Translated from the French by Marvin Jay Greenberg. Its third part treats group cohomology and Galois cohomology, and the fourth part uses them for local class field theory.
- [Local Fields](https://doi.org/10.1017/CBO9781139171885) - J. W. S. Cassels, 1986, book, Cambridge University Press. A course on fields with a valuation, with many applications to equations. Chapters 1 to 3 treat general valuations, the theorems of Ostrowski and weak approximation, and archimedean valuations.
- **Algebraic Number Theory** - Jürgen Neukirch, 1999, book, Springer. A graduate text on number fields, local fields, class field theory and zeta functions. Section 13 of Chapter VII proves Chebotarev's density theorem with Dirichlet densities.
- **Über eine neue Begründung der Theorie der algebraischen Zahlen** - Kurt Hensel, 1897, article (free), Jahresbericht der Deutschen Mathematiker-Vereinigung. In German. The first note on the p-adic numbers, written as expansions in powers of a prime by analogy with power series.
- [Axiomatic characterization of fields by the product formula for valuations](https://doi.org/10.1090/S0002-9904-1945-08383-9) - Emil Artin and George Whaples, 1945, article (free), Bulletin of the American Mathematical Society. Shows that the product formula, together with one condition on a place, characterizes the finite extensions of the rational numbers and the fields of algebraic functions of one variable. It also proves the approximation theorem for finitely many absolute values.
- **Über die nichtarchimedischen Größensysteme** - Hans Hahn, 1907, article, Sitzungsberichte der Akademie der Wissenschaften in Wien, Mathematisch-Naturwissenschaftliche Klasse, Abteilung IIa. In German. Represents ordered groups without the axiom of Archimedes by sums over well-ordered systems of units, and shows that certain complete systems also have a multiplication. Reprinted in his Collected Works, volume 1 (1995), pages 445 to 499.
- [Über Limesbildung und allgemeine Körpertheorie](https://doi.org/10.1515/crll.1913.142.211) - József Kürschák, 1913, article, Journal für die reine und angewandte Mathematik. In German. Defines an absolute value on an arbitrary field and completes a field with an absolute value.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 3. Hensel's lemma

[Read the chapter online](https://math3.tamnd.com/read/t5/hensels-lemma/).

Key ideas: Hensel's lemma for factorizations, primitive zero of a form, henselian ring.

- **Theorie der algebraischen Zahlen** - Kurt Hensel, 1908, book (free), B. G. Teubner. In German. The first volume, and the only one that appeared (Leipzig, xi + 349 pages). It builds the theory of algebraic numbers on the p-adic numbers.
- [Local Rings](https://openlibrary.org/books/OL5855875M) - Masayoshi Nagata, 1962, book, Interscience Publishers. A monograph of 234 pages on Noetherian local rings, published in New York. The library record is Library of Congress 62017459. It is cited for Nagata's Noetherian ring of infinite dimension.
- [A Course in Arithmetic](https://doi.org/10.1007/978-1-4684-9884-4) - Jean-Pierre Serre, 1973, book, Springer. Chapter IV classifies the quadratic forms over the finite fields, the p-adic fields and the rational numbers. Over a finite field of odd order the rank and the discriminant decide the class.
- [Local Fields](https://doi.org/10.1017/CBO9781139171885) - J. W. S. Cassels, 1986, book, Cambridge University Press. A course on fields with a valuation, with many applications to equations. Chapters 1 to 3 treat general valuations, the theorems of Ostrowski and weak approximation, and archimedean valuations.
- **Algebraic Number Theory** - Jürgen Neukirch, 1999, book, Springer. A graduate text on number fields, local fields, class field theory and zeta functions. Section 13 of Chapter VII proves Chebotarev's density theorem with Dirichlet densities.
- **Über eine neue Begründung der Theorie der algebraischen Zahlen** - Kurt Hensel, 1897, article (free), Jahresbericht der Deutschen Mathematiker-Vereinigung. In German. The first note on the p-adic numbers, written as expansions in powers of a prime by analogy with power series.
- [Zur Bewertungstheorie der algebraischen Körper](https://doi.org/10.1515/crll.1924.153.94) - Karel Rychlík, 1924, article, Journal für die reine und angewandte Mathematik. Works with complete valued fields in general, and extends the absolute value to algebraic extensions. In German.
- [Allgemeine Bewertungstheorie](https://doi.org/10.1515/crll.1932.167.160) - Wolfgang Krull, 1932, article, Journal für die reine und angewandte Mathematik. In German. Defines valuations with values in an arbitrary ordered abelian group, and shows that an integrally closed domain is an intersection of valuation rings of its field of fractions.
- [Mehrfach perfekte Körper](https://doi.org/10.1007/BF01452819) - Friedrich Karl Schmidt, 1933, article, Mathematische Annalen. Studies fields that are complete for more than one absolute value. In German.
- [On Maximally Central Algebras](https://doi.org/10.1017/S0027763000010114) - Gorô Azumaya, 1951, article, Nagoya Mathematical Journal. Introduces the algebras now called Azumaya algebras. Nakayama's lemma for noncommutative rings appears here, as Nakayama's note of the same year says.
- [The diophantine equation ax^3 + by^3 + cz^3 = 0](https://doi.org/10.1007/BF02395746) - Ernst S. Selmer, 1951, article, Acta Mathematica. Studies the cubic curves ax^3 + by^3 + cz^3 = 0 by descent, with large tables, and finds 3x^3 + 4y^3 + 5z^3 = 0, which has points over the reals and every p-adic field but no rational point.
- [On Hensel factorization, I](https://doi.org/10.1016/0022-314X(69)90047-X) - Hans Zassenhaus, 1969, article, Journal of Number Theory. Factors a polynomial with integer coefficients by factoring it modulo a prime, lifting the factors to a high power of the prime with Hensel's lemma, and testing products of the lifted factors for true divisors.
- [Factoring polynomials with rational coefficients](https://doi.org/10.1007/BF01457454) - Arjen K. Lenstra, Hendrik W. Lenstra and others, 1982, article, Mathematische Annalen. Gives an algorithm that finds a reduced basis of a lattice in polynomial time, and uses it to factor polynomials with rational coefficients in polynomial time.
- [The Unpublished Section Eight: On the Way to Function Fields over a Finite Field](https://doi.org/10.1007/978-3-540-34720-0_6) - Günther Frei, 2007, paper, The Shaping of Arithmetic after C. F. Gauss's Disquisitiones Arithmeticae. Describes the part of the Disquisitiones on congruences for polynomials that Gauss did not print, with his lifting of factorizations.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 4. Complete discrete valuation rings

[Read the chapter online](https://math3.tamnd.com/read/t5/complete-dvrs/).

Key ideas: Teichmüller representative, equal characteristic, mixed characteristic, higher unit group, p-adic logarithm, p-adic exponential.

- **Theorie der algebraischen Zahlen** - Kurt Hensel, 1908, book (free), B. G. Teubner. In German. The first volume, and the only one that appeared (Leipzig, xi + 349 pages). It builds the theory of algebraic numbers on the p-adic numbers.
- [Local Fields](https://doi.org/10.1007/978-1-4757-5673-9) - Jean-Pierre Serre, 1979, book, Springer. Translated from the French by Marvin Jay Greenberg. Its third part treats group cohomology and Galois cohomology, and the fourth part uses them for local class field theory.
- **p-adic Numbers: An Introduction** - Fernando Q. Gouvêa, 1997, book, Springer. A first course on the p-adic numbers. It starts from the p-adic absolute value, proves Ostrowski's theorem and builds the p-adic numbers as a completion.
- [Introduction to Cyclotomic Fields](https://doi.org/10.1007/978-1-4612-1934-7) - Lawrence C. Washington, 1997, book, Springer. The standard book on cyclotomic fields. Treats Fermat's last theorem, Bernoulli numbers, p-adic L-functions, cyclotomic units and Iwasawa theory. The Crossref and Open Library records were read, not the book.
- **Algebraic Number Theory** - Jürgen Neukirch, 1999, book, Springer. A graduate text on number fields, local fields, class field theory and zeta functions. Section 13 of Chapter VII proves Chebotarev's density theorem with Dirichlet densities.
- [A Course in p-adic Analysis](https://doi.org/10.1007/978-1-4757-3254-2) - Alain M. Robert, 2000, book, Springer. A course on analysis over the p-adic numbers and larger fields, with continuous and differentiable functions, the logarithm and the exponential.
- [On the structure and ideal theory of complete local rings](https://doi.org/10.1090/S0002-9947-1946-0016094-3) - Irvin S. Cohen, 1946, article (free), Transactions of the American Mathematical Society. Proves the structure theorem for complete local rings, as quotients of power series rings over a field or over a complete discrete valuation ring.
- [Die multiplikative Darstellung der algebraischen Zahlen für den Bereich eines beliebigen Primteilers](https://doi.org/10.1515/crll.1916.146.189) - Kurt Hensel, 1916, article, Journal für die reine und angewandte Mathematik. In German. Writes the numbers of a finite extension of the p-adic numbers as products of powers of fixed generators.
- [Die Struktur diskret bewerteter Körper](https://doi.org/10.1515/crll.1934.170.4) - Helmut Hasse and Friedrich Karl Schmidt, 1934, article, Journal für die reine und angewandte Mathematik. In German. The structure of fields that are complete for a discrete valuation, in terms of the residue field.
- **Über die Struktur diskret bewerteter perfekter Körper** - Oswald Teichmüller, 1936, article, Nachrichten von der Gesellschaft der Wissenschaften zu Göttingen, Mathematisch-Physikalische Klasse, Fachgruppe I, Neue Folge. In German. Uses multiplicative representatives of the residue field for the structure of complete fields with a discrete valuation.
- [The conjectures of Leopoldt and Gross-Kuz'min](https://github.com/openai/math/blob/main/preprints/The-conjectures-of-Leopoldt-and-Gross-Kuzmin-December-11-2026/paper.pdf) - OpenAI, 2026, report (free), OpenAI. Claims both conjectures for each number field and each prime. Not refereed.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 5. Extensions of local fields

[Read the chapter online](https://math3.tamnd.com/read/t5/extensions/).

Key ideas: ramification index of an extension, residue degree of an extension, defect of an extension, Newton polygon, Krasner's lemma, p-adic complex numbers.

- [Local Fields](https://doi.org/10.1007/978-1-4757-5673-9) - Jean-Pierre Serre, 1979, book, Springer. Translated from the French by Marvin Jay Greenberg. Its third part treats group cohomology and Galois cohomology, and the fourth part uses them for local class field theory.
- [p-adic Numbers, p-adic Analysis, and Zeta-Functions](https://doi.org/10.1007/978-1-4612-1112-9) - Neal Koblitz, 1984, book, Springer. Builds the p-adic numbers as the completion of the rationals, proves Hensel's lemma, and goes on to p-adic analysis and the zeta function.
- [Local Fields](https://doi.org/10.1017/CBO9781139171885) - J. W. S. Cassels, 1986, book, Cambridge University Press. A course on fields with a valuation, with many applications to equations. Chapters 1 to 3 treat general valuations, the theorems of Ostrowski and weak approximation, and archimedean valuations.
- **Algebraic Number Theory** - Jürgen Neukirch, 1999, book, Springer. A graduate text on number fields, local fields, class field theory and zeta functions. Section 13 of Chapter VII proves Chebotarev's density theorem with Dirichlet densities.
- [A Course in p-adic Analysis](https://doi.org/10.1007/978-1-4757-3254-2) - Alain M. Robert, 2000, book, Springer. A course on analysis over the p-adic numbers and larger fields, with continuous and differentiable functions, the logarithm and the exponential.
- **Sur quelques cas d'irréductibilité des polynômes à coefficients rationnels** - Gustave Dumas, 1906, article (free), Journal de Mathématiques Pures et Appliquées. In French. Uses the Newton polygon of a polynomial for a prime number to prove irreducibility. Listed in zbMATH as JFM 37.0096.01.
- **Théorie non abélienne des corps de classes pour les extensions finies et séparables des corps valués complets: principes fondamentaux; espaces de polynomes et transformation T; lois d'unicité, d'ordination et d'existence** - Marc Krasner, 1946, article (free), Comptes rendus hebdomadaires des séances de l'Académie des sciences. In French. The first of a series of notes on the extensions of a complete valued field. Listed in zbMATH as Zbl 0061.06208.
- [Newton polygons of higher order in algebraic number theory](https://doi.org/10.1090/s0002-9947-2011-05442-5) - Jordi Guàrdia, Jesús Montes and others, 2012, article (free), Transactions of the American Mathematical Society. A complete algorithm for the primes over p in a number field, which goes on where the polygons and residual polynomials of Ore do not decide. Preprint arXiv 0807.2620.
- [Über Limesbildung und allgemeine Körpertheorie](https://doi.org/10.1515/crll.1913.142.211) - József Kürschák, 1913, article, Journal für die reine und angewandte Mathematik. In German. Defines an absolute value on an arbitrary field and completes a field with an absolute value.
- [Über einige Fragen der allgemeinen Körpertheorie](https://doi.org/10.1515/crll.1913.143.255) - Alexander Ostrowski, 1913, article, Journal für die reine und angewandte Mathematik. In German. An early paper on the general fields with an absolute value that Kürschák had defined in the same journal.
- [Newtonsche Polygone in der Theorie der algebraischen Körper](https://doi.org/10.1007/bf01459087) - Øystein Ore, 1928, article, Mathematische Annalen. In German. Finds the primes over p in a number field from the Newton polygons of its polynomial and the residual polynomials of their sides.
- [Untersuchungen zur arithmetischen Theorie der Körper: Die Theorie der Teilbarkeit in allgemeinen Körpern](https://doi.org/10.1007/bf01201361) - Alexander Ostrowski, 1935, article, Mathematische Zeitschrift. In German. The general theory of valuations in three parts, with the defect of an extension. The DOI is the one of Part I. Parts II and III, pages 321-404, have the DOI 10.1007/bf01201362.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 6. Unramified and totally ramified extensions

[Read the chapter online](https://math3.tamnd.com/read/t5/unramified-ramified/).

Key ideas: unramified extension, maximal unramified extension, totally ramified extension, Eisenstein polynomial, tamely ramified extension, Serre's mass formula.

- **Theorie der algebraischen Zahlen** - Kurt Hensel, 1908, book (free), B. G. Teubner. In German. The first volume, and the only one that appeared (Leipzig, xi + 349 pages). It builds the theory of algebraic numbers on the p-adic numbers.
- [Local Fields](https://doi.org/10.1007/978-1-4757-5673-9) - Jean-Pierre Serre, 1979, book, Springer. Translated from the French by Marvin Jay Greenberg. Its third part treats group cohomology and Galois cohomology, and the fourth part uses them for local class field theory.
- [Local Fields](https://doi.org/10.1017/CBO9781139171885) - J. W. S. Cassels, 1986, book, Cambridge University Press. A course on fields with a valuation, with many applications to equations. Chapters 1 to 3 treat general valuations, the theorems of Ostrowski and weak approximation, and archimedean valuations.
- **Algebraic Number Theory** - Jürgen Neukirch, 1999, book, Springer. A graduate text on number fields, local fields, class field theory and zeta functions. Section 13 of Chapter VII proves Chebotarev's density theorem with Dirichlet densities.
- **Une « formule de masse » pour les extensions totalement ramifiées de degré donné d'un corps local** - Jean-Pierre Serre, 1978, article (free), Comptes rendus hebdomadaires des séances de l'Académie des sciences, Série A. In French. Reprinted in Serre's collected papers, volume III, pages 447-452. Two proofs of the mass formula.
- [A database of local fields](https://doi.org/10.1016/j.jsc.2005.09.003) - John W. Jones and David P. Roberts, 2006, article (free), Journal of Symbolic Computation. Tables of the extensions of the p-adic numbers of small degree, with the discriminant, the Galois group and the ramification of each field.
- [Von denjenigen Moduln, welche Potenzen von Primzahlen sind (Fortsetzung)](https://doi.org/10.1515/crll.1846.32.93) - Theodor Schönemann, 1846, article, Journal für die reine und angewandte Mathematik. In German. Studies congruences modulo powers of a prime, and proves that a polynomial of the form (x - a)^n + p F(x) is irreducible modulo p^2 and over the integers when F(a) is not divisible by p. This is the criterion that Eisenstein published four years later.
- [Über die Irreductibilität und einige andere Eigenschaften der Gleichung, von welcher die Theilung der ganzen Lemniscate abhängt](https://doi.org/10.1515/crll.1850.39.160) - Gotthold Eisenstein, 1850, article, Journal für die reine und angewandte Mathematik. In German. Proves the irreducibility of the equation for the division of the lemniscate into equal arcs, by the criterion now named after Eisenstein, stated for the Gaussian integers as well as for the integers.
- **Nombre des extensions d'un degré donné d'un corps p-adique** - Marc Krasner, 1966, chapter, Les tendances géométriques en algèbre et théorie des nombres. In French. Counts the extensions of each degree and discriminant of a p-adic field, with the measure of sets of Eisenstein polynomials.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 7. Ramification groups

[Read the chapter online](https://math3.tamnd.com/read/t5/ramification-groups/).

Key ideas: ramification group, wild inertia group, ramification break, Herbrand function, upper numbering, Hasse-Arf theorem.

- [Local Fields](https://doi.org/10.1007/978-1-4757-5673-9) - Jean-Pierre Serre, 1979, book, Springer. Translated from the French by Marvin Jay Greenberg. Its third part treats group cohomology and Galois cohomology, and the fourth part uses them for local class field theory.
- **Algebraic Number Theory** - Jürgen Neukirch, 1999, book, Springer. A graduate text on number fields, local fields, class field theory and zeta functions. Section 13 of Chapter VII proves Chebotarev's density theorem with Dirichlet densities.
- **Grundzüge einer Theorie des Galoisschen Zahlkörpers** - David Hilbert, 1894, article (free), Nachrichten von der Königlichen Gesellschaft der Wissenschaften und der Georg-Augustus-Universität zu Göttingen. In German. Defines the decomposition group and the inertia group of a prime ideal in a Galois extension (Zerlegungsgruppe, Trägheitsgruppe) and their fixed fields. Reprinted in the Gesammelte Abhandlungen, volume I.
- **Sur la théorie des groupes de décomposition, d'inertie et de ramification** - Jacques Herbrand, 1931, article (free), Journal de Mathématiques Pures et Appliquées. In French. Finds the ramification groups of a quotient of the Galois group, with the function that now has the name of Herbrand.
- [Führer, Diskriminante und Verzweigungskörper relativ-Abelscher Zahlkörper](https://doi.org/10.1515/crll.1930.162.169) - Helmut Hasse, 1930, article, Journal für die reine und angewandte Mathematik. In German. The conductor, the discriminant and the ramification groups of an abelian extension of number fields.
- [Untersuchungen über reinverzweigte Erweiterungen diskret bewerteter perfekter Körper](https://doi.org/10.1515/crll.1940.181.1) - Cahit Arf, 1940, article, Journal für die reine und angewandte Mathematik. In German. Proves that the upper breaks of an abelian extension are whole numbers, for each separable residue extension.
- [Ramification of local fields with imperfect residue fields](https://doi.org/10.1353/ajm.2002.0026) - Ahmed Abbes and Takeshi Saito, 2002, article, American Journal of Mathematics. Defines an upper numbering of ramification groups when the residue field is not perfect, with rigid geometry.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 8. The different and the discriminant

[Read the chapter online](https://math3.tamnd.com/read/t5/different-discriminant/).

Key ideas: different of an extension, discriminant of an extension, Hilbert's formula for the different.

- [Local Fields](https://doi.org/10.1007/978-1-4757-5673-9) - Jean-Pierre Serre, 1979, book, Springer. Translated from the French by Marvin Jay Greenberg. Its third part treats group cohomology and Galois cohomology, and the fourth part uses them for local class field theory.
- [A Course in Computational Algebraic Number Theory](https://doi.org/10.1007/978-3-662-02945-9) - Henri Cohen, 1993, book, Springer. Volume 138 of the series. Chapter 5, "Algorithms for Quadratic Fields", pages 218 to 296, computes class groups and units of quadratic fields with forms. The Crossref records of the book and of its chapters were read.
- **Algebraic Number Theory** - Jürgen Neukirch, 1999, book, Springer. A graduate text on number fields, local fields, class field theory and zeta functions. Section 13 of Chapter VII proves Chebotarev's density theorem with Dirichlet densities.
- **Über die Discriminanten endlicher Körper** - Richard Dedekind, 1882, article (free), Abhandlungen der Königlichen Gesellschaft der Wissenschaften zu Göttingen. In German. The paper that introduces the different (Grundideal) of a number field and relates its norm to the discriminant.
- **Über eine neue Begründung der Theorie der algebraischen Zahlen** - Kurt Hensel, 1897, article (free), Jahresbericht der Deutschen Mathematiker-Vereinigung. In German. The first note on the p-adic numbers, written as expansions in powers of a prime by analogy with power series.
- **Die Theorie der algebraischen Zahlkörper** - David Hilbert, 1897, article (free), Jahresbericht der Deutschen Mathematiker-Vereinigung. In German. Hilbert's report on algebraic number theory, which organized the work of Kummer, Dedekind and Kronecker. Its Satz 90 says that in a cyclic extension every element of norm 1 is a quotient of an element by its conjugate.
- [Bemerkungen zur Theorie der Differente](https://doi.org/10.1007/bf01283823) - Öystein Ore, 1926, article, Mathematische Zeitschrift. In German. Determines which exponents of a prime ideal occur in the different of a field.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 9. Witt vectors

[Read the chapter online](https://math3.tamnd.com/read/t5/witt-vectors/).

Key ideas: Witt polynomial, ghost component, Witt vector, truncated Witt vector, Verschiebung, strict p-ring.

- [Local Fields](https://doi.org/10.1007/978-1-4757-5673-9) - Jean-Pierre Serre, 1979, book, Springer. Translated from the French by Marvin Jay Greenberg. Its third part treats group cohomology and Galois cohomology, and the fourth part uses them for local class field theory.
- **Algebraic Number Theory** - Jürgen Neukirch, 1999, book, Springer. A graduate text on number fields, local fields, class field theory and zeta functions. Section 13 of Chapter VII proves Chebotarev's density theorem with Dirichlet densities.
- [Courbes et fibrés vectoriels en théorie de Hodge p-adique](https://doi.org/10.24033/ast.1056) - Laurent Fargues and Jean-Marc Fontaine, 2018, book, Société Mathématique de France. In French, with a preface by Pierre Colmez. Works with the ring of Witt vectors of the ring of integers of a perfectoid field of characteristic p.
- [On the structure and ideal theory of complete local rings](https://doi.org/10.1090/S0002-9947-1946-0016094-3) - Irvin S. Cohen, 1946, article (free), Transactions of the American Mathematical Society. Proves the structure theorem for complete local rings, as quotients of power series rings over a field or over a complete discrete valuation ring.
- [Ramification groups in Artin-Schreier-Witt extensions](https://doi.org/10.5802/jtnb.514) - Lara Thomas, 2005, article (free), Journal de théorie des nombres de Bordeaux. Describes the ramification groups of the abelian extensions of p-power degree of a local field of characteristic p by the theory of Artin, Schreier and Witt and by local class field theory.
- [Die Struktur diskret bewerteter Körper](https://doi.org/10.1515/crll.1934.170.4) - Helmut Hasse and Friedrich Karl Schmidt, 1934, article, Journal für die reine und angewandte Mathematik. In German. The structure of fields that are complete for a discrete valuation, in terms of the residue field.
- **Über die Struktur diskret bewerteter perfekter Körper** - Oswald Teichmüller, 1936, article, Nachrichten von der Gesellschaft der Wissenschaften zu Göttingen, Mathematisch-Physikalische Klasse, Fachgruppe I, Neue Folge. In German. Uses multiplicative representatives of the residue field for the structure of complete fields with a discrete valuation.
- [Zyklische Körper und Algebren der Charakteristik p vom Grad p^n. Struktur diskret bewerteter perfekter Körper mit vollkommenem Restklassenkörper der Charakteristik p](https://doi.org/10.1515/crll.1937.176.126) - Ernst Witt, 1937, article, Journal für die reine und angewandte Mathematik. In German. Introduces the vectors that carry Witt's name, and uses them for the cyclic extensions of degree p^n in characteristic p and for complete fields with a discrete valuation and a perfect residue field.
- [Sur certains types de représentations p-adiques du groupe de Galois d'un corps local; construction d'un anneau de Barsotti-Tate](https://doi.org/10.2307/2007012) - Jean-Marc Fontaine, 1982, article, Annals of Mathematics. In French. Constructs a complete discrete valuation field with the residue field C, the completion of an algebraic closure of a p-adic field, for the study of p-adic representations.
- [Witt vectors. Part 1](https://doi.org/10.1016/s1570-7954(08)00207-6) - Michiel Hazewinkel, 2009, chapter, Handbook of Algebra, Volume 6. A long survey of the rings of Witt vectors and of their operations.
- [Perfectoid spaces](https://doi.org/10.1007/s10240-012-0042-x) - Peter Scholze, 2012, article, Publications mathématiques de l'IHÉS. Defines perfectoid fields and spaces and their tilts, and compares the finite extensions of a perfectoid field with those of its tilt.
- [Formalizing the ring of Witt vectors](https://doi.org/10.1145/3437992.3439919) - Johan Commelin and Robert Y. Lewis, 2021, paper, CPP 2021: Proceedings of the 10th ACM SIGPLAN International Conference on Certified Programs and Proofs. Describes the construction of the ring of Witt vectors in Lean, with the isomorphism between the Witt vectors over F_p and the p-adic integers.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 10. Local fields of positive characteristic

[Read the chapter online](https://math3.tamnd.com/read/t5/positive-characteristic/).

Key ideas: reciprocity law for polynomials, Carlitz module, Chevalley-Warning theorem, C_r field.

- **Sur les courbes algébriques et les variétés qui s'en déduisent** - André Weil, 1948, book, Hermann. In French. Contains the proof of the Riemann hypothesis for curves over finite fields.
- **Lectures on Forms in Many Variables** - Marvin J. Greenberg, 1969, book, W. A. Benjamin. Covers C_i fields, the theorem of Lang, the theorem of Ax and Kochen and the example of Terjanian.
- [A Course in Arithmetic](https://doi.org/10.1007/978-1-4684-9884-4) - Jean-Pierre Serre, 1973, book, Springer. Chapter IV classifies the quadratic forms over the finite fields, the p-adic fields and the rational numbers. Over a finite field of odd order the rank and the discriminant decide the class.
- [Local Fields](https://doi.org/10.1007/978-1-4757-5673-9) - Jean-Pierre Serre, 1979, book, Springer. Translated from the French by Marvin Jay Greenberg. Its third part treats group cohomology and Galois cohomology, and the fourth part uses them for local class field theory.
- [Number Theory in Function Fields](https://doi.org/10.1007/978-1-4757-6046-0) - Michael Rosen, 2002, book, Springer. Begins with polynomials over a finite field and leads to zeta functions, cyclotomic function fields and Drinfeld modules.
- [Abriß einer Theorie der höheren Congruenzen in Bezug auf einen reellen Primzahl-Modulus](https://doi.org/10.1515/crll.1857.54.1) - Richard Dedekind, 1857, article, Journal für die reine und angewandte Mathematik. In German. The arithmetic of polynomials over the field with p elements, with the quadratic law of reciprocity.
- [Quadratische Körper im Gebiete der höheren Kongruenzen. I](https://doi.org/10.1007/BF01181074) - Emil Artin, 1924, article, Mathematische Zeitschrift. In German. Artin's thesis, with part II in the same volume (pages 207-246, DOI 10.1007/BF01181075). It treats the quadratic extensions of F_p(x) as analogues of quadratic number fields, defines their zeta functions, and states the analogue of the Riemann hypothesis, which it checks for many hyperelliptic curves.
- [On certain functions connected with polynomials in a Galois field](https://doi.org/10.1215/S0012-7094-35-00114-4) - Leonard Carlitz, 1935, article, Duke Mathematical Journal. Introduces an analog of the exponential function for polynomials over a finite field, and with it the action of F_q[t] that has his name.
- [Démonstration d'une hypothèse de M. Artin](https://doi.org/10.1007/BF02940714) - Claude Chevalley, 1935, article, Abhandlungen aus dem Mathematischen Seminar der Universität Hamburg. In French. Proves that a form over a finite field with more variables than its degree has a nontrivial zero.
- [Bemerkung zur vorstehenden Arbeit von Herrn Chevalley](https://doi.org/10.1007/BF02940715) - Ewald Warning, 1935, article, Abhandlungen aus dem Mathematischen Seminar der Universität Hamburg. In German. Shows that the number of zeros is divisible by the characteristic.
- **Zur Stufentheorie der Quasi-algebraisch-Abgeschlossenheit kommutativer Körper** - Chiungtze C. Tsen, 1936, article, Journal of the Chinese Mathematical Society. In German. Introduces the levels of quasi-algebraic closedness that are now called C_i.
- [A class of polynomials](https://doi.org/10.1090/S0002-9947-1938-1501937-X) - Leonard Carlitz, 1938, article, Transactions of the American Mathematical Society. Studies the polynomials whose zeros are the division points of the action, as analogs of the cyclotomic polynomials.
- [On quasi algebraic closure](https://doi.org/10.2307/1969785) - Serge Lang, 1952, article, Annals of Mathematics. The theory of C_i fields, with the theorem that the field of Laurent series over a finite field is a C_2 field.
- [Cubic homogeneous polynomials over p-adic number fields](https://doi.org/10.2307/1969655) - Donald J. Lewis, 1952, article, Annals of Mathematics. Proves that a cubic form in ten variables over a p-adic field has a nontrivial zero.
- [Diophantine problems over local fields. I](https://doi.org/10.2307/2373065) - James Ax and Simon Kochen, 1965, article, American Journal of Mathematics. Proves with model theory that for a given degree d the conjecture of Artin on forms holds over Q_p for almost all primes p.
- **Un contre-exemple à une conjecture d'Artin** - Guy Terjanian, 1966, article, Comptes rendus hebdomadaires des séances de l'Académie des sciences, Série A. In French. A form of degree 4 in 18 variables over Q_2 with only the trivial zero.
- [Explicit class field theory for rational function fields](https://doi.org/10.1090/S0002-9947-1974-0330106-6) - David R. Hayes, 1974, article, Transactions of the American Mathematical Society. Describes all abelian extensions of F_q(t) with the action of Carlitz.
- **Le "corps des normes" de certaines extensions algébriques de corps locaux** - Jean-Marc Fontaine and Jean-Pierre Wintenberger, 1979, article, Comptes rendus hebdomadaires des séances de l'Académie des sciences, Série A. In French. Compares certain infinite extensions of local fields of characteristic 0 with fields of characteristic p.
- [Perfectoid spaces](https://doi.org/10.1007/s10240-012-0042-x) - Peter Scholze, 2012, article, Publications mathématiques de l'IHÉS. Defines perfectoid fields and spaces and their tilts, and compares the finite extensions of a perfectoid field with those of its tilt.
- [The Extended Riemann Hypothesis for Dedekind Zeta Functions](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/paper.pdf) - OpenAI, 2026, report (free), OpenAI. Claims that every zero of the Dedekind zeta function of a number field in the open critical strip has real part 1/2, with the same for Hecke L-functions of finite order and for Artin L-functions. Not refereed.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 11. Quadratic forms over Q_p and the Hilbert symbol

[Read the chapter online](https://math3.tamnd.com/read/t5/hilbert-symbol/).

Key ideas: isotropic form, universal form, hyperbolic form, Witt's cancellation theorem, Witt index, Hilbert symbol, Hasse invariant.

- [A Course in Arithmetic](https://doi.org/10.1007/978-1-4684-9884-4) - Jean-Pierre Serre, 1973, book, Springer. Chapter IV classifies the quadratic forms over the finite fields, the p-adic fields and the rational numbers. Over a finite field of odd order the rank and the discriminant decide the class.
- **Rational Quadratic Forms** - J. W. S. Cassels, 1978, book, Academic Press. Quadratic forms over the rational numbers and the whole numbers. Chapters 1 to 4 treat forms over a field, the p-adic numbers and the forms over them. Later chapters have the theorem of Hasse and Minkowski, forms over the p-adic integers, genera and reduction.
- [Introduction to Quadratic Forms over Fields](https://doi.org/10.1090/gsm/067) - T. Y. Lam, 2005, book, American Mathematical Society. The algebraic theory of quadratic forms over fields of characteristic not 2. Chapter I has the theorems of Witt, and Chapter VI has the forms over local and global fields. The book also treats quaternion algebras, Clifford algebras and the Witt ring.
- **Die Theorie der algebraischen Zahlkörper** - David Hilbert, 1897, article (free), Jahresbericht der Deutschen Mathematiker-Vereinigung. In German. Hilbert's report on algebraic number theory, which organized the work of Kummer, Dedekind and Kronecker. Its Satz 90 says that in a cyclic extension every element of norm 1 is a quotient of an element by its conjugate.
- [Über die Darstellbarkeit von Zahlen durch quadratische Formen im Körper der rationalen Zahlen](https://doi.org/10.1515/crll.1923.152.129) - Helmut Hasse, 1923, article, Journal für die reine und angewandte Mathematik. In German. On the numbers that a quadratic form with rational coefficients represents, by a comparison with the representations over the real numbers and all p-adic fields.
- [Darstellbarkeit von Zahlen durch quadratische Formen in einem beliebigen algebraischen Zahlkörper](https://doi.org/10.1515/crll.1924.153.113) - Helmut Hasse, 1924, article, Journal für die reine und angewandte Mathematik. In German. Extends the results on the numbers that a quadratic form represents from the rational numbers to any number field, by a comparison with the completions of the field.
- [Theorie der quadratischen Formen in beliebigen Körpern](https://doi.org/10.1515/crll.1937.176.31) - Ernst Witt, 1937, article, Journal für die reine und angewandte Mathematik. In German. Quadratic forms over any field of characteristic not 2. Proves the cancellation theorem and builds the ring of classes of forms now called the Witt ring.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 12. The Hasse-Minkowski theorem

[Read the chapter online](https://math3.tamnd.com/read/t5/hasse-minkowski/).

Key ideas: product formula for the Hilbert symbol, Meyer's theorem, Davenport-Cassels lemma, equation of Lind and Reichardt.

- [Essai sur la théorie des nombres](https://archive.org/details/essaisurlathor00lege) - Adrien-Marie Legendre, 1798, book (free), Duprat. In French, dated an VI of the revolutionary calendar. Introduces the symbol (a/p) for the quadratic character of a modulo a prime and states the law of quadratic reciprocity in that notation.
- [Disquisitiones Arithmeticae](https://doi.org/10.1007/978-1-4939-7560-0) - Carl Friedrich Gauss, 1801, book, Springer. In Latin, Leipzig, 1801. The English translation by Arthur A. Clarke appeared at Yale University Press in 1966; the record is the Springer edition of 1986. Section 2 treats congruences of the first degree and the Chinese remainder theorem, Section 3 the residues of powers; article 42 proves that if two monic polynomials with rational coefficients, not all integers, are multiplied, then the coefficients of the product are not all integers (Gauss's lemma), article 43 proves that a congruence of degree m modulo a prime has at most m roots and credits the theorem to Lagrange, article 51 proves that (a + b + c + ...)^p is congruent to a^p + b^p + c^p + ... modulo a prime p and deduces Fermat's theorem, and articles 76 to 78 give Wilson's theorem, its history and the product of the units modulo any number. Section VII treats the division of the circle and the construction of regular polygons, including the 17-gon.
- [A Course in Arithmetic](https://doi.org/10.1007/978-1-4684-9884-4) - Jean-Pierre Serre, 1973, book, Springer. Chapter IV classifies the quadratic forms over the finite fields, the p-adic fields and the rational numbers. Over a finite field of odd order the rank and the discriminant decide the class.
- **Rational Quadratic Forms** - J. W. S. Cassels, 1978, book, Academic Press. Quadratic forms over the rational numbers and the whole numbers. Chapters 1 to 4 treat forms over a field, the p-adic numbers and the forms over them. Later chapters have the theorem of Hasse and Minkowski, forms over the p-adic integers, genera and reduction.
- **Number Theory: An Approach Through History from Hammurapi to Legendre** - André Weil, 1984, book, Birkhäuser. A history of number theory up to Legendre, with the work of Fermat, Euler, Lagrange and Legendre in detail. It tells how Waring published Wilson's theorem in 1770 and how Lagrange proved it.
- [Lectures on Elliptic Curves](https://doi.org/10.1017/CBO9781139172530) - J. W. S. Cassels, 1991, book, Cambridge University Press. A short course on the arithmetic of elliptic curves over the rationals and over the p-adic numbers, from the group law of a cubic to the weak Mordell theorem and the groups of Selmer and of Tate and Shafarevich.
- **Die Theorie der algebraischen Zahlkörper** - David Hilbert, 1897, article (free), Jahresbericht der Deutschen Mathematiker-Vereinigung. In German. Hilbert's report on algebraic number theory, which organized the work of Kummer, Dedekind and Kronecker. Its Satz 90 says that in a cyclic extension every element of norm 1 is a quotient of an element by its conjugate.
- **Ueber die Auflösung der Gleichung ax^2 + by^2 + cz^2 + du^2 + ev^2 = 0 in ganzen Zahlen** - Arnold Meyer, 1884, article, Vierteljahrsschrift der Naturforschenden Gesellschaft in Zürich. In German. Each indefinite quadratic equation of this form in five variables has a solution in whole numbers that are not all 0.
- [Ueber die Bedingungen, unter welchen zwei quadratische Formen mit rationalen Coefficienten in einander rational transformirt werden können](https://doi.org/10.1515/crll.1890.106.5) - Hermann Minkowski, 1890, article, Journal für die reine und angewandte Mathematik. In German. Gives the invariants that decide if two quadratic forms with rational coefficients are equivalent over the rational numbers, with one sign for each prime.
- [Über die Darstellbarkeit von Zahlen durch quadratische Formen im Körper der rationalen Zahlen](https://doi.org/10.1515/crll.1923.152.129) - Helmut Hasse, 1923, article, Journal für die reine und angewandte Mathematik. In German. On the numbers that a quadratic form with rational coefficients represents, by a comparison with the representations over the real numbers and all p-adic fields.
- [Darstellbarkeit von Zahlen durch quadratische Formen in einem beliebigen algebraischen Zahlkörper](https://doi.org/10.1515/crll.1924.153.113) - Helmut Hasse, 1924, article, Journal für die reine und angewandte Mathematik. In German. Extends the results on the numbers that a quadratic form represents from the rational numbers to any number field, by a comparison with the completions of the field.
- [Einige im Kleinen überall lösbare, im Großen unlösbare diophantische Gleichungen](https://doi.org/10.1515/crll.1942.184.12) - Hans Reichardt, 1942, article, Journal für die reine und angewandte Mathematik. In German. Equations of the form a z^2 = x^4 - b y^4 with a solution over the real numbers and all p-adic numbers and none over the rational numbers.
- [The diophantine equation ax^3 + by^3 + cz^3 = 0](https://doi.org/10.1007/BF02395746) - Ernst S. Selmer, 1951, article, Acta Mathematica. Studies the cubic curves ax^3 + by^3 + cz^3 = 0 by descent, with large tables, and finds 3x^3 + 4y^3 + 5z^3 = 0, which has points over the reals and every p-adic field but no rational point.
- [The u-invariant of the function fields of p-adic curves](https://doi.org/10.4007/annals.2010.172.1391) - Raman Parimala and Venapally Suresh, 2010, article, Annals of Mathematics. Each quadratic form in at least nine variables over the function field of a curve over a p-adic field has a nontrivial zero, for p not 2.
- **Untersuchungen über die rationalen Punkte der ebenen kubischen Kurven vom Geschlecht Eins** - Carl-Erik Lind, 1940, thesis, University of Uppsala. In German. Doctoral thesis on the rational points of plane cubic curves of genus one. It contains an equation of degree 4 with solutions at all places and no rational solution.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

## People

The people whose works this volume cites most, and the people chosen for it.

- [Johan Commelin](https://leanprover-community.github.io/teams/moderation.html) - Arithmetic geometry and formalized mathematics. Directs the Mathlib Initiative and co-wrote the Lean formalizations of perfectoid spaces, Witt vectors and the Liquid Tensor Experiment. Volumes: [F4](../volumes/F4-formal-mathematics.md), [G13](../volumes/G13-schemes.md), [T5](../volumes/T5-local-fields.md). Cited works: 4.
- **Helmut Hasse** - Volumes: [A6](../volumes/A6-modules.md), [A10](../volumes/A10-homological-algebra.md), [T2](../volumes/T2-algebraic-number-theory.md), [T4](../volumes/T4-elliptic-curves.md), [T5](../volumes/T5-local-fields.md). Cited works: 6.
- **Alexander M. Ostrowski** - Volumes: [N2](../volumes/N2-multivariable-calculus.md), [N3](../volumes/N3-real-analysis.md), [T2](../volumes/T2-algebraic-number-theory.md), [T5](../volumes/T5-local-fields.md), [C1](../volumes/C1-numerical-analysis.md), [C3](../volumes/C3-numerical-linear-algebra.md). Cited works: 7.
- **J. W. S. Cassels** - Volumes: [G12](../volumes/G12-lie-groups.md), [T4](../volumes/T4-elliptic-curves.md), [T5](../volumes/T5-local-fields.md), [T8](../volumes/T8-diophantine-approximation.md), [C9](../volumes/C9-cryptography.md). Cited works: 6.
- **Jean-Marc Fontaine** - Volumes: [T5](../volumes/T5-local-fields.md). Cited works: 3.
- **Jean-Pierre Serre** - Volumes: [F6](../volumes/F6-category-theory.md), [A2](../volumes/A2-advanced-linear-algebra.md), [A5](../volumes/A5-galois-theory.md), [A6](../volumes/A6-modules.md), [A7](../volumes/A7-commutative-algebra.md), [A8](../volumes/A8-representations-of-finite-groups.md), [A9](../volumes/A9-lie-algebras.md), [A10](../volumes/A10-homological-algebra.md) and 11 more. Cited works: 14.
- **Kurt Hensel** - Volumes: [A7](../volumes/A7-commutative-algebra.md), [N3](../volumes/N3-real-analysis.md), [T1](../volumes/T1-elementary-number-theory.md), [T2](../volumes/T2-algebraic-number-theory.md), [T5](../volumes/T5-local-fields.md). Cited works: 4.
- [Richard Dedekind](https://mathshistory.st-andrews.ac.uk/Biographies/Dedekind/) - Volumes: [S12](../volumes/S12-geometry-and-transformations.md), [S16](../volumes/S16-euclidean-geometry.md), [S18](../volumes/S18-exponentials-and-logarithms.md), [F1](../volumes/F1-proofs.md), [F2](../volumes/F2-logic.md), [F3](../volumes/F3-set-theory.md), [F5](../volumes/F5-computability.md), [A4](../volumes/A4-rings.md) and 9 more. Cited works: 10.
- **André Weil** - Volumes: [N6](../volumes/N6-measure.md), [N8](../volumes/N8-fourier-analysis.md), [G1](../volumes/G1-topology.md), [G4](../volumes/G4-manifolds.md), [G6](../volumes/G6-riemann-surfaces.md), [G7](../volumes/G7-algebraic-varieties.md), [G12](../volumes/G12-lie-groups.md), [G13](../volumes/G13-schemes.md) and 4 more. Cited works: 12.
- **David Hilbert** - Volumes: [S12](../volumes/S12-geometry-and-transformations.md), [S16](../volumes/S16-euclidean-geometry.md), [S18](../volumes/S18-exponentials-and-logarithms.md), [F5](../volumes/F5-computability.md), [A1](../volumes/A1-linear-algebra.md), [A4](../volumes/A4-rings.md), [A5](../volumes/A5-galois-theory.md), [A6](../volumes/A6-modules.md) and 20 more. Cited works: 19.
- **Emil Artin** - Volumes: [F14](../volumes/F14-monoidal-categories.md), [A3](../volumes/A3-groups.md), [A5](../volumes/A5-galois-theory.md), [A6](../volumes/A6-modules.md), [A8](../volumes/A8-representations-of-finite-groups.md), [N5](../volumes/N5-complex-analysis.md), [N16](../volumes/N16-ergodic-theory.md), [N23](../volumes/N23-special-functions-asymptotics-approximation.md) and 5 more. Cited works: 11.
- **Ernst Witt** - Volumes: [A2](../volumes/A2-advanced-linear-algebra.md), [A4](../volumes/A4-rings.md), [A6](../volumes/A6-modules.md), [A9](../volumes/A9-lie-algebras.md), [T5](../volumes/T5-local-fields.md), [D5](../volumes/D5-coding-theory.md), [D7](../volumes/D7-extremal-combinatorics.md). Cited works: 5.

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).
- [The Extended Riemann Hypothesis for Dedekind Zeta Functions](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/paper.pdf) - OpenAI, 2026, report (free), OpenAI. Claims that every zero of the Dedekind zeta function of a number field in the open critical strip has real part 1/2, with the same for Hecke L-functions of finite order and for Artin L-functions. Not refereed.
- [The conjectures of Leopoldt and Gross-Kuz'min](https://github.com/openai/math/blob/main/preprints/The-conjectures-of-Leopoldt-and-Gross-Kuzmin-December-11-2026/paper.pdf) - OpenAI, 2026, report (free), OpenAI. Claims both conjectures for each number field and each prime. Not refereed.
- [Formalizing the ring of Witt vectors](https://doi.org/10.1145/3437992.3439919) - Johan Commelin and Robert Y. Lewis, 2021, paper, CPP 2021: Proceedings of the 10th ACM SIGPLAN International Conference on Certified Programs and Proofs. Describes the construction of the ring of Witt vectors in Lean, with the isomorphism between the Witt vectors over F_p and the p-adic integers.

### Recent research in the plan

Scholze's tilting equivalence (2012) between perfectoid fields of characteristic 0 and of characteristic $p$, which extends the theorem of Fontaine and Wintenberger (T14); the ramification theory of local fields with imperfect residue field (Abbes and Saito); the formalization of Witt vectors (Commelin and Lewis, 2021) and of local fields in Mathlib.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/NumberTheory/Padics` (`PadicNumbers.lean`, `Hensel.lean`, `RingHoms.lean`), `Mathlib/NumberTheory/LocalField`, `Mathlib/RingTheory/Valuation` (`RamificationGroup.lean`), `Mathlib/RingTheory/DiscreteValuationRing`, `Mathlib/RingTheory/WittVector`, `Mathlib/Topology/Algebra/Valued`.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
