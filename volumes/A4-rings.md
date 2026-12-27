# A4 Rings

[Awesome Math 3.0](../README.md) / [Algebra](../shelves/A-algebra.md) / A4

Undergraduate, year 2. Status: released. Size: 400 pages.

## Read it

- [Read online](https://math3.tamnd.com/read/a4/) - The handbook volume on the website, chapter by chapter.
- [PDF](https://github.com/tamnd/math3-handbook/releases/latest/download/A4-rings.pdf) - The handbook volume as one PDF, from the latest release.
- [EPUB](https://github.com/tamnd/math3-handbook/releases/latest/download/A4-rings.epub) - The handbook volume as an e-book, from the latest release.
- [PDF in Vietnamese](https://github.com/tamnd/math3-handbook/releases/latest/download/A4-rings-vi.pdf) - The Vietnamese edition as one PDF.
- [EPUB in Vietnamese](https://github.com/tamnd/math3-handbook/releases/latest/download/A4-rings-vi.epub) - The Vietnamese edition as an e-book.

## Before and after

Read first: [A2 Advanced Linear Algebra](../volumes/A2-advanced-linear-algebra.md), [A3 Groups](../volumes/A3-groups.md).

Read next: [F6 Category Theory](../volumes/F6-category-theory.md), [A5 Galois Theory](../volumes/A5-galois-theory.md), [A6 Modules](../volumes/A6-modules.md), [A14 Lattices and Universal Algebra](../volumes/A14-lattices-universal-algebra.md), [G5 Algebraic Topology](../volumes/G5-algebraic-topology.md).

## Why read it

The integers and the polynomials share one theory: ideals, factorization and quotients. This volume makes it precise and shows where it breaks, as in $\mathbb{Z}[\sqrt{-5}]$, where $6 = 2 \cdot 3 = (1+\sqrt{-5})(1-\sqrt{-5})$. Its last result, the structure theorem over a principal ideal domain, explains at once finite abelian groups and the canonical forms of A2.

**Milestone.** The structure theorem for finitely generated modules over a principal ideal domain, with the classification of finitely generated abelian groups and the canonical forms of A2 as corollaries.

## Start here

The books that most chapters of this volume cite.

- **Abstract Algebra** - David S. Dummit and Richard M. Foote, 2004, book, Wiley. A long standard text on groups, rings, modules and fields. Chapter 2 treats subgroups, cyclic groups, generated subgroups and the lattice of subgroups; Section 3.2 treats cosets and Lagrange's theorem; Proposition 18 of Section 9.5 proves that a finite subgroup of the multiplicative group of a field is cyclic. Chapter 10 treats modules, and Section 10.5 exact sequences and projective, injective and flat modules. Chapter 12 proves the structure theorem for finitely generated modules over a principal ideal domain, and derives the rational canonical form and the Jordan form from it.
- [Disquisitiones Arithmeticae](https://doi.org/10.1007/978-1-4939-7560-0) - Carl Friedrich Gauss, 1801, book, Springer. In Latin, Leipzig, 1801. The English translation by Arthur A. Clarke appeared at Yale University Press in 1966; the record is the Springer edition of 1986. Section 2 treats congruences of the first degree and the Chinese remainder theorem, Section 3 the residues of powers; article 42 proves that if two monic polynomials with rational coefficients, not all integers, are multiplied, then the coefficients of the product are not all integers (Gauss's lemma), article 43 proves that a congruence of degree m modulo a prime has at most m roots and credits the theorem to Lagrange, article 51 proves that (a + b + c + ...)^p is congruent to a^p + b^p + c^p + ... modulo a prime p and deduces Fermat's theorem, and articles 76 to 78 give Wilson's theorem, its history and the product of the units modulo any number. Section VII treats the division of the circle and the construction of regular polygons, including the 17-gon.
- **The Art of Computer Programming, Volume 2: Seminumerical Algorithms** - Donald E. Knuth, 1997, book, Addison-Wesley. Section 4.3.2 treats modular arithmetic, the Chinese remainder theorem with its history from Sunzi and Qin Jiushao, and Garner's conversion from residues to mixed-radix digits. Section 4.5.2 treats Euclid's algorithm and its history, and Section 4.5.3 analyses the number of steps, with Lamé's theorem and the average count. Section 4.6.2 factors polynomials over finite fields, with Berlekamp's method, and over the integers, with factors modulo a prime and a bound on the coefficients of a factor.
- [Theory of Algebraic Integers](https://doi.org/10.1017/CBO9780511623639) - Richard Dedekind, 1996, book, Cambridge University Press. The English translation by John Stillwell, with his introduction, of Sur la théorie des nombres entiers algébriques (1877). Dedekind recalls Kummer's ideal numbers, shows with the numbers a + b sqrt(-5) why factorization into primes fails, and replaces ideal numbers by ideals, sets of numbers closed under sums and under products by the integers of the field. Its first chapter gives auxiliary theorems on modules, sets of numbers closed under sums and differences.

## Chapters

### 1. Rings, ideals and homomorphisms

[Read the chapter online](https://math3.tamnd.com/read/a4/rings-ideals/).

Key ideas: ring, commutative ring, unit of a ring, zero divisor, nilpotent element, idempotent element, division ring, subring and 6 more.

- **Abstract Algebra** - David S. Dummit and Richard M. Foote, 2004, book, Wiley. A long standard text on groups, rings, modules and fields. Chapter 2 treats subgroups, cyclic groups, generated subgroups and the lattice of subgroups; Section 3.2 treats cosets and Lagrange's theorem; Proposition 18 of Section 9.5 proves that a finite subgroup of the multiplicative group of a field is cyclic. Chapter 10 treats modules, and Section 10.5 exact sequences and projective, injective and flat modules. Chapter 12 proves the structure theorem for finitely generated modules over a principal ideal domain, and derives the rational canonical form and the Jordan form from it.
- [A theorem on finite algebras](https://doi.org/10.1090/S0002-9947-1905-1500717-7) - J. H. Maclagan-Wedderburn, 1905, article (free), Transactions of the American Mathematical Society. Proves that a finite division algebra is commutative, so that each finite division ring is a field.
- [On quaternions; or on a new system of imaginaries in algebra](https://doi.org/10.1080/14786444408644923) - William Rowan Hamilton, 1844, article, The London, Edinburgh, and Dublin Philosophical Magazine and Journal of Science. The first part of the series of papers in which Hamilton published the quaternions, with the rules for the products of the units i, j and k.
- [Idealtheorie in Ringbereichen](https://doi.org/10.1007/BF01464225) - Emmy Noether, 1921, article, Mathematische Annalen. In German. Founds the theory of ideals of commutative rings on the ascending chain condition, and uses the abstract ring as its object.
- [Über die Kommutativität endlicher Schiefkörper](https://doi.org/10.1007/BF02941019) - Ernst Witt, 1931, article, Abhandlungen aus dem Mathematischen Seminar der Universität Hamburg. In German. A proof on one page that a finite division ring is commutative, by the class equation of its group of units and the cyclotomic polynomials.
- [From numbers to rings: the early history of ring theory](https://doi.org/10.1007/s000170050029) - Israel Kleiner, 1998, article, Elemente der Mathematik. A survey of the sources of ring theory, from the algebraic integers of Kummer and Dedekind and the hypercomplex numbers of Hamilton to the abstract rings of Fraenkel and Noether.

### 2. Quotient rings and the isomorphism theorems

[Read the chapter online](https://math3.tamnd.com/read/a4/quotient-rings/).

Key ideas: quotient ring, prime ideal, maximal ideal, adjoined root.

- **Abstract Algebra** - David S. Dummit and Richard M. Foote, 2004, book, Wiley. A long standard text on groups, rings, modules and fields. Chapter 2 treats subgroups, cyclic groups, generated subgroups and the lattice of subgroups; Section 3.2 treats cosets and Lagrange's theorem; Proposition 18 of Section 9.5 proves that a finite subgroup of the multiplicative group of a field is cyclic. Chapter 10 treats modules, and Section 10.5 exact sequences and projective, injective and flat modules. Chapter 12 proves the structure theorem for finitely generated modules over a principal ideal domain, and derives the rational canonical form and the Jordan form from it.
- [A remark on method in transfinite algebra](https://doi.org/10.1090/S0002-9904-1935-06166-X) - Max Zorn, 1935, article (free), Bulletin of the American Mathematical Society. Four pages that propose a maximum principle in place of well-ordering for proofs in algebra; the principle is now called Zorn's lemma.
- [Ein Fundamentalsatz der allgemeinen Arithmetik](https://doi.org/10.1515/crll.1887.100.490) - Leopold Kronecker, 1887, article, Journal für die reine und angewandte Mathematik. In German. Replaces computation with algebraic numbers by computation with polynomials modulo systems of moduli, such as a prime together with a polynomial, so that no field of roots is needed in advance.
- [Algebraische Theorie der Körper](https://doi.org/10.1515/crll.1910.137.167) - Ernst Steinitz, 1910, article, Journal für die reine und angewandte Mathematik. In German. The first abstract theory of fields, with the characteristic, the prime field and the degree of an extension.
- [Abstrakter Aufbau der Idealtheorie in algebraischen Zahl- und Funktionenkörpern](https://doi.org/10.1007/BF01209152) - Emmy Noether, 1927, article, Mathematische Annalen. Builds the theory of ideals from axioms on modules; the isomorphism theorems for modules are stated and used in their general form.
- [Idealtheorie in Ringen ohne Endlichkeitsbedingung](https://doi.org/10.1007/BF01454872) - Wolfgang Krull, 1929, article, Mathematische Annalen. In German. Proves with transfinite methods that every proper ideal of a commutative ring with one lies in a maximal ideal.

### 3. Integral domains and fields of fractions

[Read the chapter online](https://math3.tamnd.com/read/a4/domains-fractions/).

Key ideas: integral domain, quadratic integer ring, norm, Frobenius map, field of fractions, multiplicative set, ring of fractions.

- [Disquisitiones Arithmeticae](https://doi.org/10.1007/978-1-4939-7560-0) - Carl Friedrich Gauss, 1801, book, Springer. In Latin, Leipzig, 1801. The English translation by Arthur A. Clarke appeared at Yale University Press in 1966; the record is the Springer edition of 1986. Section 2 treats congruences of the first degree and the Chinese remainder theorem, Section 3 the residues of powers; article 42 proves that if two monic polynomials with rational coefficients, not all integers, are multiplied, then the coefficients of the product are not all integers (Gauss's lemma), article 43 proves that a congruence of degree m modulo a prime has at most m roots and credits the theorem to Lagrange, article 51 proves that (a + b + c + ...)^p is congruent to a^p + b^p + c^p + ... modulo a prime p and deduces Fermat's theorem, and articles 76 to 78 give Wilson's theorem, its history and the product of the units modulo any number. Section VII treats the division of the circle and the construction of regular polygons, including the 17-gon.
- **Abstract Algebra** - David S. Dummit and Richard M. Foote, 2004, book, Wiley. A long standard text on groups, rings, modules and fields. Chapter 2 treats subgroups, cyclic groups, generated subgroups and the lattice of subgroups; Section 3.2 treats cosets and Lagrange's theorem; Proposition 18 of Section 9.5 proves that a finite subgroup of the multiplicative group of a field is cyclic. Chapter 10 treats modules, and Section 10.5 exact sequences and projective, injective and flat modules. Chapter 12 proves the structure theorem for finitely generated modules over a principal ideal domain, and derives the rational canonical form and the Jordan form from it.
- [Solving the Pell equation](https://www.ams.org/notices/200202/fea-lenstra.pdf) - Hendrik W. Lenstra, Jr., 2002, article (free), Notices of the American Mathematical Society. A survey of the Pell equation and its history. Euler wrongly named it after Pell; Brouncker solved Fermat's challenge; Lagrange gave the first published proof of solvability. Treats the cattle problem of Archimedes, published by Lessing in 1773, with d = 410286423278424, Amthor's solution of 1880 with 206545 digits, and a table of all its solutions.
- [Algebraische Theorie der Körper](https://doi.org/10.1515/crll.1910.137.167) - Ernst Steinitz, 1910, article, Journal für die reine und angewandte Mathematik. In German. The first abstract theory of fields, with the characteristic, the prime field and the degree of an extension.
- [From numbers to rings: the early history of ring theory](https://doi.org/10.1007/s000170050029) - Israel Kleiner, 1998, article, Elemente der Mathematik. A survey of the sources of ring theory, from the algebraic integers of Kummer and Dedekind and the hypercomplex numbers of Hamilton to the abstract rings of Fraenkel and Noether.

### 4. Euclidean domains, principal ideal domains and unique factorization domains

[Read the chapter online](https://math3.tamnd.com/read/a4/factorization-domains/).

Key ideas: associates, greatest common divisor in a domain, irreducible element, prime element, Euclidean domain, principal ideal domain, unique factorization domain.

- [Vollständige Anleitung zur Algebra, Zweyter Theil](https://scholarlycommons.pacific.edu/euler-works/388/) - Leonhard Euler, 1770, book (free), Kayserliche Akademie der Wissenschaften. In German, Enestroem number E388. The second part treats indeterminate equations. It solves x^2 + 2 = y^3 by computing with numbers a + b sqrt(-2) as if they factored uniquely, and proves Fermat's last theorem for n = 3 with a gap of the same kind.
- [A Classical Introduction to Modern Number Theory](https://doi.org/10.1007/978-1-4757-2103-4) - Kenneth Ireland and Michael Rosen, 1990, book, Springer. Chapters 3 and 4 treat congruences, the ring Z/nZ and the structure of its group of units.
- [Theory of Algebraic Integers](https://doi.org/10.1017/CBO9780511623639) - Richard Dedekind, 1996, book, Cambridge University Press. The English translation by John Stillwell, with his introduction, of Sur la théorie des nombres entiers algébriques (1877). Dedekind recalls Kummer's ideal numbers, shows with the numbers a + b sqrt(-5) why factorization into primes fails, and replaces ideal numbers by ideals, sets of numbers closed under sums and under products by the integers of the field. Its first chapter gives auxiliary theorems on modules, sets of numbers closed under sums and differences.
- [Reciprocity Laws: From Euler to Eisenstein](https://doi.org/10.1007/978-3-662-12893-0) - Franz Lemmermeyer, 2000, book, Springer. The history and the proofs of the quadratic, cubic and quartic reciprocity laws; an appendix lists the 196 proofs of quadratic reciprocity known at the time, with their methods.
- **Abstract Algebra** - David S. Dummit and Richard M. Foote, 2004, book, Wiley. A long standard text on groups, rings, modules and fields. Chapter 2 treats subgroups, cyclic groups, generated subgroups and the lattice of subgroups; Section 3.2 treats cosets and Lagrange's theorem; Proposition 18 of Section 9.5 proves that a finite subgroup of the multiplicative group of a field is cyclic. Chapter 10 treats modules, and Section 10.5 exact sequences and projective, injective and flat modules. Chapter 12 proves the structure theorem for finitely generated modules over a principal ideal domain, and derives the rational canonical form and the Jordan form from it.
- [The Euclidean algorithm](https://doi.org/10.1090/S0002-9904-1949-09344-8) - Theodore S. Motzkin, 1949, article (free), Bulletin of the American Mathematical Society. Describes the Euclidean domains by a chain of sets of elements built from the units, and uses it to show that the ring Z[(1 + sqrt(-19))/2], in which every ideal is principal, has no Euclidean function.
- [Über die Zerlegung der aus Wurzeln der Einheit gebildeten complexen Zahlen in ihre Primfactoren](https://doi.org/10.1515/crll.1847.35.327) - Ernst Eduard Kummer, 1847, article, Journal für die reine und angewandte Mathematik. In German. Factors the integers built from a primitive root of unity of prime order into prime factors. Where actual prime factors are missing, Kummer brings in ideal prime factors, defined by the divisibility tests they would satisfy, and proves that factorization into them is unique.
- [A principal ideal domain that is not a Euclidean domain](https://doi.org/10.2307/2322908) - Oscar A. Campoli, 1988, article, The American Mathematical Monthly. A short proof, at the level of a first course, that the ring Z[(1 + sqrt(-19))/2] is a principal ideal domain with no Euclidean function.
- [From numbers to rings: the early history of ring theory](https://doi.org/10.1007/s000170050029) - Israel Kleiner, 1998, article, Elemente der Mathematik. A survey of the sources of ring theory, from the algebraic integers of Kummer and Dedekind and the hypercomplex numbers of Hamilton to the abstract rings of Fraenkel and Noether.

### 5. Polynomial rings and Gauss's lemma

[Read the chapter online](https://math3.tamnd.com/read/a4/polynomial-rings/).

Key ideas: polynomial ring, polynomial ring in several variables, content of a polynomial, primitive polynomial, Gauss's lemma for polynomials.

- [Disquisitiones Arithmeticae](https://doi.org/10.1007/978-1-4939-7560-0) - Carl Friedrich Gauss, 1801, book, Springer. In Latin, Leipzig, 1801. The English translation by Arthur A. Clarke appeared at Yale University Press in 1966; the record is the Springer edition of 1986. Section 2 treats congruences of the first degree and the Chinese remainder theorem, Section 3 the residues of powers; article 42 proves that if two monic polynomials with rational coefficients, not all integers, are multiplied, then the coefficients of the product are not all integers (Gauss's lemma), article 43 proves that a congruence of degree m modulo a prime has at most m roots and credits the theorem to Lagrange, article 51 proves that (a + b + c + ...)^p is congruent to a^p + b^p + c^p + ... modulo a prime p and deduces Fermat's theorem, and articles 76 to 78 give Wilson's theorem, its history and the product of the units modulo any number. Section VII treats the division of the circle and the construction of regular polygons, including the 17-gon.
- **Abstract Algebra** - David S. Dummit and Richard M. Foote, 2004, book, Wiley. A long standard text on groups, rings, modules and fields. Chapter 2 treats subgroups, cyclic groups, generated subgroups and the lattice of subgroups; Section 3.2 treats cosets and Lagrange's theorem; Proposition 18 of Section 9.5 proves that a finite subgroup of the multiplicative group of a field is cyclic. Chapter 10 treats modules, and Section 10.5 exact sequences and projective, injective and flat modules. Chapter 12 proves the structure theorem for finitely generated modules over a principal ideal domain, and derives the rational canonical form and the Jordan form from it.

### 6. Irreducibility tests for polynomials

[Read the chapter online](https://math3.tamnd.com/read/a4/irreducibility/).

Key ideas: reduction modulo p, Eisenstein's criterion, number of irreducible polynomials.

- [Disquisitiones Arithmeticae](https://doi.org/10.1007/978-1-4939-7560-0) - Carl Friedrich Gauss, 1801, book, Springer. In Latin, Leipzig, 1801. The English translation by Arthur A. Clarke appeared at Yale University Press in 1966; the record is the Springer edition of 1986. Section 2 treats congruences of the first degree and the Chinese remainder theorem, Section 3 the residues of powers; article 42 proves that if two monic polynomials with rational coefficients, not all integers, are multiplied, then the coefficients of the product are not all integers (Gauss's lemma), article 43 proves that a congruence of degree m modulo a prime has at most m roots and credits the theorem to Lagrange, article 51 proves that (a + b + c + ...)^p is congruent to a^p + b^p + c^p + ... modulo a prime p and deduces Fermat's theorem, and articles 76 to 78 give Wilson's theorem, its history and the product of the units modulo any number. Section VII treats the division of the circle and the construction of regular polygons, including the 17-gon.
- **The Art of Computer Programming, Volume 2: Seminumerical Algorithms** - Donald E. Knuth, 1997, book, Addison-Wesley. Section 4.3.2 treats modular arithmetic, the Chinese remainder theorem with its history from Sunzi and Qin Jiushao, and Garner's conversion from residues to mixed-radix digits. Section 4.5.2 treats Euclid's algorithm and its history, and Section 4.5.3 analyses the number of steps, with Lamé's theorem and the average count. Section 4.6.2 factors polynomials over finite fields, with Berlekamp's method, and over the integers, with factors modulo a prime and a bound on the coefficients of a factor.
- [Finite Fields](https://doi.org/10.1017/CBO9780511525926) - Rudolf Lidl and Harald Niederreiter, 1997, book, Cambridge University Press. The standard reference on finite fields; Chapter 2 builds the fields with p^n elements and proves that they are the only finite fields. Chapter 3 counts the irreducible polynomials of each degree, and Chapter 4 factors polynomials over finite fields.
- **Abstract Algebra** - David S. Dummit and Richard M. Foote, 2004, book, Wiley. A long standard text on groups, rings, modules and fields. Chapter 2 treats subgroups, cyclic groups, generated subgroups and the lattice of subgroups; Section 3.2 treats cosets and Lagrange's theorem; Proposition 18 of Section 9.5 proves that a finite subgroup of the multiplicative group of a field is cyclic. Chapter 10 treats modules, and Section 10.5 exact sequences and projective, injective and flat modules. Chapter 12 proves the structure theorem for finitely generated modules over a principal ideal domain, and derives the rational canonical form and the Jordan form from it.
- [Von denjenigen Moduln, welche Potenzen von Primzahlen sind (Fortsetzung)](https://doi.org/10.1515/crll.1846.32.93) - Theodor Schönemann, 1846, article, Journal für die reine und angewandte Mathematik. In German. Studies congruences modulo powers of a prime, and proves that a polynomial of the form (x - a)^n + p F(x) is irreducible modulo p^2 and over the integers when F(a) is not divisible by p. This is the criterion that Eisenstein published four years later.
- [Über die Irreductibilität und einige andere Eigenschaften der Gleichung, von welcher die Theilung der ganzen Lemniscate abhängt](https://doi.org/10.1515/crll.1850.39.160) - Gotthold Eisenstein, 1850, article, Journal für die reine und angewandte Mathematik. In German. Proves the irreducibility of the equation for the division of the lemniscate into equal arcs, by the criterion now named after Eisenstein, stated for the Gaussian integers as well as for the integers.
- [Factoring Polynomials Over Finite Fields](https://doi.org/10.1002/j.1538-7305.1967.tb03174.x) - Elwyn R. Berlekamp, 1967, article, Bell System Technical Journal. Factors a polynomial over a finite field by linear algebra. The polynomials g with g^p congruent to g modulo f form a vector space whose dimension is the number of irreducible factors of a squarefree f, and gcds with f of the elements of this space split f.
- [On Hensel factorization, I](https://doi.org/10.1016/0022-314X(69)90047-X) - Hans Zassenhaus, 1969, article, Journal of Number Theory. Factors a polynomial with integer coefficients by factoring it modulo a prime, lifting the factors to a high power of the prime with Hensel's lemma, and testing products of the lifted factors for true divisors.
- [Why Eisenstein Proved the Eisenstein Criterion and Why Schönemann Discovered It First](https://doi.org/10.4169/amer.math.monthly.118.01.003) - David A. Cox, 2011, article, The American Mathematical Monthly. Tells the history of the criterion. Schönemann found it in 1846 while studying congruences modulo prime powers, and Eisenstein found it in 1850 for the division of the lemniscate, where he needed it over the Gaussian integers.

### 7. The Chinese remainder theorem for rings

[Read the chapter online](https://math3.tamnd.com/read/a4/chinese-remainder-rings/).

Key ideas: coprime ideals, product of rings, Chinese remainder theorem for rings.

- [Disquisitiones Arithmeticae](https://doi.org/10.1007/978-1-4939-7560-0) - Carl Friedrich Gauss, 1801, book, Springer. In Latin, Leipzig, 1801. The English translation by Arthur A. Clarke appeared at Yale University Press in 1966; the record is the Springer edition of 1986. Section 2 treats congruences of the first degree and the Chinese remainder theorem, Section 3 the residues of powers; article 42 proves that if two monic polynomials with rational coefficients, not all integers, are multiplied, then the coefficients of the product are not all integers (Gauss's lemma), article 43 proves that a congruence of degree m modulo a prime has at most m roots and credits the theorem to Lagrange, article 51 proves that (a + b + c + ...)^p is congruent to a^p + b^p + c^p + ... modulo a prime p and deduces Fermat's theorem, and articles 76 to 78 give Wilson's theorem, its history and the product of the units modulo any number. Section VII treats the division of the circle and the construction of regular polygons, including the 17-gon.
- **The Art of Computer Programming, Volume 2: Seminumerical Algorithms** - Donald E. Knuth, 1997, book, Addison-Wesley. Section 4.3.2 treats modular arithmetic, the Chinese remainder theorem with its history from Sunzi and Qin Jiushao, and Garner's conversion from residues to mixed-radix digits. Section 4.5.2 treats Euclid's algorithm and its history, and Section 4.5.3 analyses the number of steps, with Lamé's theorem and the average count. Section 4.6.2 factors polynomials over finite fields, with Berlekamp's method, and over the integers, with factors modulo a prime and a bound on the coefficients of a factor.
- **Abstract Algebra** - David S. Dummit and Richard M. Foote, 2004, book, Wiley. A long standard text on groups, rings, modules and fields. Chapter 2 treats subgroups, cyclic groups, generated subgroups and the lattice of subgroups; Section 3.2 treats cosets and Lagrange's theorem; Proposition 18 of Section 9.5 proves that a finite subgroup of the multiplicative group of a field is cyclic. Chapter 10 treats modules, and Section 10.5 exact sequences and projective, injective and flat modules. Chapter 12 proves the structure theorem for finitely generated modules over a principal ideal domain, and derives the rational canonical form and the Jordan form from it.
- [The Residue Number System](https://doi.org/10.1109/TEC.1959.5219515) - Harvey L. Garner, 1959, article, IRE Transactions on Electronic Computers. Represents an integer by its residues modulo several coprime moduli, so that sums and products are computed one modulus at a time, and gives the conversion back to the ordinary form through mixed-radix digits, the method now named after Garner.
- [Qin Jiushao](https://mathshistory.st-andrews.ac.uk/Biographies/Qin_Jiushao/) - John J. O'Connor and Edmund F. Robertson, 2003, web page (free). The biography of Qin Jiushao, 1202 to 1261, author of the Shushu Jiuzhang (Mathematical Treatise in Nine Sections) of 1247. The treatise opens with the Chinese remainder theorem, and Qin replaces moduli that are not pairwise coprime by pairwise coprime moduli with the same solutions.
- [Sun Zi](https://mathshistory.st-andrews.ac.uk/Biographies/Sun_Zi/) - John J. O'Connor and Edmund F. Robertson, 2003, web page (free). The biography of the Chinese author of the Sunzi suanjing, about 400 to 460 AD. It quotes problem 26 of chapter 3, of things that leave 2 when counted in threes, 3 in fives and 2 in sevens, with the answer 23.

### 8. Modules and their homomorphisms

[Read the chapter online](https://math3.tamnd.com/read/a4/modules/).

Key ideas: module, module homomorphism, submodule, cyclic module, quotient module, direct sum of modules, free module, rank of a free module and 4 more.

- [Theory of Algebraic Integers](https://doi.org/10.1017/CBO9780511623639) - Richard Dedekind, 1996, book, Cambridge University Press. The English translation by John Stillwell, with his introduction, of Sur la théorie des nombres entiers algébriques (1877). Dedekind recalls Kummer's ideal numbers, shows with the numbers a + b sqrt(-5) why factorization into primes fails, and replaces ideal numbers by ideals, sets of numbers closed under sums and under products by the integers of the field. Its first chapter gives auxiliary theorems on modules, sets of numbers closed under sums and differences.
- **Abstract Algebra** - David S. Dummit and Richard M. Foote, 2004, book, Wiley. A long standard text on groups, rings, modules and fields. Chapter 2 treats subgroups, cyclic groups, generated subgroups and the lattice of subgroups; Section 3.2 treats cosets and Lagrange's theorem; Proposition 18 of Section 9.5 proves that a finite subgroup of the multiplicative group of a field is cyclic. Chapter 10 treats modules, and Section 10.5 exact sequences and projective, injective and flat modules. Chapter 12 proves the structure theorem for finitely generated modules over a principal ideal domain, and derives the rational canonical form and the Jordan form from it.
- [Abstrakter Aufbau der Idealtheorie in algebraischen Zahl- und Funktionenkörpern](https://doi.org/10.1007/BF01209152) - Emmy Noether, 1927, article, Mathematische Annalen. Builds the theory of ideals from axioms on modules; the isomorphism theorems for modules are stated and used in their general form.

### 9. Modules over a principal ideal domain and the Smith normal form

[Read the chapter online](https://math3.tamnd.com/read/a4/pid-modules/).

Key ideas: Smith normal form over a PID, stacked bases, invariant factors of a module, elementary divisors of a module, structure theorem for finitely generated modules.

- **Abstract Algebra** - David S. Dummit and Richard M. Foote, 2004, book, Wiley. A long standard text on groups, rings, modules and fields. Chapter 2 treats subgroups, cyclic groups, generated subgroups and the lattice of subgroups; Section 3.2 treats cosets and Lagrange's theorem; Proposition 18 of Section 9.5 proves that a finite subgroup of the multiplicative group of a field is cyclic. Chapter 10 treats modules, and Section 10.5 exact sequences and projective, injective and flat modules. Chapter 12 proves the structure theorem for finitely generated modules over a principal ideal domain, and derives the rational canonical form and the Jordan form from it.
- [On systems of linear indeterminate equations and congruences](https://doi.org/10.1098/rstl.1861.0016) - Henry John Stephen Smith, 1861, article (free), Philosophical Transactions of the Royal Society of London. The diagonal form of a matrix of integers under unimodular operations, with the gcds of the minors as its invariants.
- [Elementary divisors and modules](https://doi.org/10.1090/S0002-9947-1949-0031470-3) - Irving Kaplansky, 1949, article (free), Transactions of the American Mathematical Society. Defines the elementary divisor rings, the commutative rings over which every matrix is equivalent to a diagonal matrix whose entries divide one another in turn, and studies the modules over them.
- [Theorie der linearen Formen mit ganzen Coefficienten](https://doi.org/10.1515/crll.1879.86.146) - Ferdinand Georg Frobenius, 1879, article, Journal für die reine und angewandte Mathematik. In German. Reduces a matrix of integers or of polynomials to a diagonal form by elementary operations, and shows that two matrices are similar exactly when their characteristic matrices have the same invariant factors.

### 10. The canonical forms of A2 recovered

[Read the chapter online](https://math3.tamnd.com/read/a4/canonical-forms/).

Key ideas: presentation of an operator, similarity invariants.

- [Traité des substitutions et des équations algébriques](https://gallica.bnf.fr/ark:/12148/bpt6k26515m) - Camille Jordan, 1870, book (free), Gauthier-Villars, Paris. In French. Book II, sections 157 to 160, reduces a linear substitution over a finite field to its canonical form, the first statement of the Jordan form.
- **Linear Algebra** - Kenneth Hoffman and Ray Kunze, 1971, book, Prentice-Hall. Chapter 5 defines the determinant as the unique alternating n-linear function with value 1 on the identity, as this book does.
- [Algebra](https://doi.org/10.1007/978-1-4613-0041-0) - Serge Lang, 2002, book, Springer. Revised third edition. Chapter XIV treats one endomorphism through modules over a polynomial ring, with the Cayley-Hamilton theorem over a commutative ring. Chapter XVI treats the tensor product of modules by its universal property, with extension of the base ring.
- **Abstract Algebra** - David S. Dummit and Richard M. Foote, 2004, book, Wiley. A long standard text on groups, rings, modules and fields. Chapter 2 treats subgroups, cyclic groups, generated subgroups and the lattice of subgroups; Section 3.2 treats cosets and Lagrange's theorem; Proposition 18 of Section 9.5 proves that a finite subgroup of the multiplicative group of a field is cyclic. Chapter 10 treats modules, and Section 10.5 exact sequences and projective, injective and flat modules. Chapter 12 proves the structure theorem for finitely generated modules over a principal ideal domain, and derives the rational canonical form and the Jordan form from it.
- **Zur Theorie der bilinearen und quadratischen Formen** - Karl Weierstrass, 1868, article (free), Monatsberichte der Königlich Preussischen Akademie der Wissenschaften zu Berlin. In German. The elementary divisors of a pencil of bilinear forms, the invariants that decide equivalence over the complex numbers.
- **La controverse de 1874 entre Camille Jordan et Leopold Kronecker** - Frédéric Brechenmacher, 2007, article (free), Revue d'histoire des mathématiques. In French. The dispute between Jordan and Kronecker on the canonical form and the invariants of Weierstrass.
- [Theorie der linearen Formen mit ganzen Coefficienten](https://doi.org/10.1515/crll.1879.86.146) - Ferdinand Georg Frobenius, 1879, article, Journal für die reine und angewandte Mathematik. In German. Reduces a matrix of integers or of polynomials to a diagonal form by elementary operations, and shows that two matrices are similar exactly when their characteristic matrices have the same invariant factors.
- [Abstrakter Aufbau der Idealtheorie in algebraischen Zahl- und Funktionenkörpern](https://doi.org/10.1007/BF01209152) - Emmy Noether, 1927, article, Mathematische Annalen. Builds the theory of ideals from axioms on modules; the isomorphism theorems for modules are stated and used in their general form.

### 11. Noetherian rings and Hilbert's basis theorem

[Read the chapter online](https://math3.tamnd.com/read/a4/noetherian-rings/).

Key ideas: ascending chain condition, Noetherian module, Noetherian ring, Hilbert's basis theorem, monomial ideal, affine variety, primary ideal, Artinian ring.

- **Abstract Algebra** - David S. Dummit and Richard M. Foote, 2004, book, Wiley. A long standard text on groups, rings, modules and fields. Chapter 2 treats subgroups, cyclic groups, generated subgroups and the lattice of subgroups; Section 3.2 treats cosets and Lagrange's theorem; Proposition 18 of Section 9.5 proves that a finite subgroup of the multiplicative group of a field is cyclic. Chapter 10 treats modules, and Section 10.5 exact sequences and projective, injective and flat modules. Chapter 12 proves the structure theorem for finitely generated modules over a principal ideal domain, and derives the rational canonical form and the Jordan form from it.
- [Ueber die Theorie der algebraischen Formen](https://doi.org/10.1007/BF01208503) - David Hilbert, 1890, article, Mathematische Annalen. In German. Proves that every ideal of a polynomial ring in finitely many variables over a field or over the integers has a finite basis, and uses this to show that the invariants of a system of forms are generated by finitely many of them.
- [Zur Theorie der Moduln und Ideale](https://doi.org/10.1007/BF01447495) - Emanuel Lasker, 1905, article, Mathematische Annalen. In German. Proves that every ideal of a polynomial ring with complex or integer coefficients is an intersection of finitely many primary ideals.
- [Idealtheorie in Ringbereichen](https://doi.org/10.1007/BF01464225) - Emmy Noether, 1921, article, Mathematische Annalen. In German. Founds the theory of ideals of commutative rings on the ascending chain condition, and uses the abstract ring as its object.

## People

The people whose works this volume cites most, and the people chosen for it.

- **Emmy Noether** - Volumes: [A2](../volumes/A2-advanced-linear-algebra.md), [A3](../volumes/A3-groups.md), [A4](../volumes/A4-rings.md), [A6](../volumes/A6-modules.md), [A7](../volumes/A7-commutative-algebra.md), [A8](../volumes/A8-representations-of-finite-groups.md), [A10](../volumes/A10-homological-algebra.md), [G5](../volumes/G5-algebraic-topology.md) and 2 more. Cited works: 8.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/RingTheory` (`Ideal`, `UniqueFactorizationDomain`, `PrincipalIdealDomain.lean`, `Polynomial/GaussLemma.lean`, `Noetherian`), `Mathlib/Algebra/Module/PID.lean`, `Mathlib/Data/ZMod`.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
