# D2 Combinatorics

[Awesome Math 3.0](../README.md) / [Discrete mathematics](../shelves/D-discrete-mathematics.md) / D2

Undergraduate, year 2. Status: released. Size: 400 pages.

## Read it

- [Read online](https://math3.tamnd.com/read/d2/) - The handbook volume on the website, chapter by chapter.
- [PDF](https://github.com/tamnd/math3-handbook/releases/latest/download/D2-combinatorics.pdf) - The handbook volume as one PDF, from the latest release.
- [EPUB](https://github.com/tamnd/math3-handbook/releases/latest/download/D2-combinatorics.epub) - The handbook volume as an e-book, from the latest release.
- [PDF in Vietnamese](https://github.com/tamnd/math3-handbook/releases/latest/download/D2-combinatorics-vi.pdf) - The Vietnamese edition as one PDF.
- [EPUB in Vietnamese](https://github.com/tamnd/math3-handbook/releases/latest/download/D2-combinatorics-vi.epub) - The Vietnamese edition as an e-book.

## Before and after

Read first: [D1 Discrete Mathematics](../volumes/D1-discrete-mathematics.md), [A1 Linear Algebra](../volumes/A1-linear-algebra.md).

Read next: [D5 Coding Theory](../volumes/D5-coding-theory.md), [D6 Algebraic Combinatorics](../volumes/D6-algebraic-combinatorics.md), [D13 Posets, Lattices and Matroids](../volumes/D13-posets-lattices-matroids.md).

## Why read it

D1 taught you to count with bijections, recurrences and simple generating functions. This volume turns those tools into a method: a counting problem becomes an equation for a power series, and you solve the equation, invert it or read its singularities. After it you can count trees, partitions, permutations by their statistics, paths that do not cross and necklaces up to symmetry, and estimate how fast such counts grow.

**Milestone.** The Lagrange inversion formula, with the counts of labelled forests, plane trees and trees with given degrees as its first uses, and a second proof of Cayley's formula n^(n-2) (D1 proves it by Prüfer codes).

## Start here

The books that most chapters of this volume cite.

- [Enumerative Combinatorics, Volume 1](https://math.mit.edu/~rstan/ec/) - Richard P. Stanley, 2012, book, Cambridge University Press. The standard graduate text on counting. Chapter 1 has the basic methods, the twelvefold way and many exercises; Chapter 4 counts the matrices with given row and column sums.
- [Analytic Combinatorics](https://algo.inria.fr/flajolet/Publications/book.pdf) - Philippe Flajolet and Robert Sedgewick, 2009, book (free), Cambridge University Press. [doi](https://doi.org/10.1017/CBO9780511801655). The symbolic method and the asymptotics of the coefficients of generating functions. Chapter V treats rational functions, transfer matrices, automata and words that avoid patterns.
- [Enumerative Combinatorics, Volume 2](https://doi.org/10.1017/CBO9780511609589) - Richard P. Stanley, 1999, book, Cambridge University Press. With an appendix by Sergey Fomin. Chapter 7 treats symmetric functions, semistandard tableaux, the Jacobi-Trudi identity by paths that do not meet, and plane partitions with MacMahon's formula.
- [generatingfunctionology](https://www2.math.upenn.edu/~wilf/DownldGF.html) - Herbert S. Wilf, 2006, book (free), A K Peters. A short book on generating functions as a tool for counting. The author made the second edition free to download; Chapters 1 and 2 treat formal power series and the solution of recurrences.
- **Combinatory Analysis, Volume II** - Percy A. MacMahon, 1916, book (free), Cambridge University Press. The second volume of MacMahon's treatise. It counts the plane partitions in a box and finds the product formula for their number.

## Chapters

### 1. Bijections and sign-reversing involutions

[Read the chapter online](https://math3.tamnd.com/read/d2/involutions/).

Key ideas: weighted set, signed set, involution, sign-reversing involution, involution principle, Dyck path, plane tree, noncrossing partition and 1 more.

- [Enumerative Combinatorics, Volume 1](https://math.mit.edu/~rstan/ec/) - Richard P. Stanley, 2012, book, Cambridge University Press. The standard graduate text on counting. Chapter 1 has the basic methods, the twelvefold way and many exercises; Chapter 4 counts the matrices with given row and column sums.
- **Catalan Numbers** - Richard P. Stanley, 2015, book, Cambridge University Press. A list of 214 kinds of objects that the Catalan numbers count, with proofs, exercises and a chapter on the history of the numbers.
- **Note sur une équation aux différences finies** - Eugène Catalan, 1838, article (free), Journal de Mathématiques Pures et Appliquées. In French. Counts the ways to put brackets in a product of n factors and finds the numbers now named after Catalan.
- [Functional composition patterns and power series reversion](https://doi.org/10.1090/S0002-9947-1960-0114765-9) - George N. Raney, 1960, article (free), Transactions of the American Mathematical Society. Counts the coefficients of the inverse of a power series by a lemma on the cyclic shifts of sequences.
- [Sur les partitions non croisées d'un cycle](https://doi.org/10.1016/0012-365X(72)90041-6) - G. Kreweras, 1972, article (free), Discrete Mathematics. In French. Introduces the noncrossing partitions of a cycle, their lattice and the complement map named after Kreweras.
- [A Rogers-Ramanujan bijection](https://doi.org/10.1016/0097-3165(81)90062-5) - Adriano M. Garsia and Stephen C. Milne, 1981, article (free), Journal of Combinatorial Theory, Series A. The first bijective proof of the Rogers-Ramanujan identities, built with the involution principle.
- [Method for constructing bijections for classical partition identities](https://doi.org/10.1073/pnas.78.4.2026) - Adriano M. Garsia and Stephen C. Milne, 1981, article (free), Proceedings of the National Academy of Sciences of the USA. States the involution principle, which turns two sign-reversing involutions and a bijection into a bijection between the fixed points.
- [A combinatorial proof of the Cayley-Hamilton theorem](https://doi.org/10.1016/0012-365X(83)90164-4) - Howard Straubing, 1983, article (free), Discrete Mathematics. Proves the Cayley-Hamilton theorem by a sign-reversing involution on weighted permutations and paths.
- [A problem of arrangements](https://doi.org/10.1215/S0012-7094-47-01423-3) - A. Dvoretzky and Th. Motzkin, 1947, article, Duke Mathematical Journal. Proves the cycle lemma, which counts the cyclic shifts of a sequence whose partial sums stay positive.
- [Tournaments and Vandermonde's determinant](https://doi.org/10.1002/jgt.3190030315) - Ira M. Gessel, 1979, article, Journal of Graph Theory. Proves the Vandermonde determinant by a sign-reversing involution on tournaments.

### 2. Non-crossing lattice paths and the Lindström-Gessel-Viennot lemma

[Read the chapter online](https://math3.tamnd.com/read/d2/lgv/).

Key ideas: path matrix, path family, nonintersecting path family, Lindström-Gessel-Viennot lemma, plane partition, lozenge tiling, Hankel determinant, semistandard tableau.

- **Combinatory Analysis, Volume II** - Percy A. MacMahon, 1916, book (free), Cambridge University Press. The second volume of MacMahon's treatise. It counts the plane partitions in a box and finds the product formula for their number.
- [Enumerative Combinatorics, Volume 2](https://doi.org/10.1017/CBO9780511609589) - Richard P. Stanley, 1999, book, Cambridge University Press. With an appendix by Sergey Fomin. Chapter 7 treats symmetric functions, semistandard tableaux, the Jacobi-Trudi identity by paths that do not meet, and plane partitions with MacMahon's formula.
- [Enumerative Combinatorics, Volume 1](https://math.mit.edu/~rstan/ec/) - Richard P. Stanley, 2012, book, Cambridge University Press. The standard graduate text on counting. Chapter 1 has the basic methods, the twelvefold way and many exercises; Chapter 4 counts the matrices with given row and column sums.
- [Proofs from THE BOOK](https://doi.org/10.1007/978-3-662-57265-8) - Martin Aigner and Günter M. Ziegler, 2018, book, Springer. A collection of short proofs. Chapter 1 gives six proofs of the infinity of the primes, among them Erdős's counting proof that the sum of the reciprocals of the primes diverges. Chapter 11 proves the Sylvester-Gallai theorem by Kelly's argument, together with the theorem of de Bruijn and Erdős on the number of lines.
- [Coincidence probabilities](https://doi.org/10.2140/pjm.1959.9.1141) - Samuel Karlin and James McGregor, 1959, article (free), Pacific Journal of Mathematics. Gives the probability that several independent Markov processes never meet as a determinant of transition probabilities, the probabilistic form of the lemma on paths that do not meet.
- [Sylvester's identity and multistep integer-preserving Gaussian elimination](https://doi.org/10.1090/S0025-5718-1968-0226829-0) - Erwin H. Bareiss, 1968, article (free), Mathematics of Computation. Gives Gaussian elimination for integer matrices in which each division is exact, so that all intermediate entries are integers.
- [Binomial determinants, paths, and hook length formulae](https://doi.org/10.1016/0001-8708(85)90121-5) - Ira Gessel and Gérard Viennot, 1985, article (free), Advances in Mathematics. Counts families of lattice paths that do not meet by a determinant of binomial coefficients.
- [On the vector representations of induced matroids](https://doi.org/10.1112/blms/5.1.85) - Bernt Lindström, 1973, article, Bulletin of the London Mathematical Society. Contains the lemma on paths in a graph and determinants that Gessel and Viennot later used for lattice paths.
- [A combinatorial theory for general orthogonal polynomials with extensions and applications](https://doi.org/10.1007/BFb0076539) - Gérard Viennot, 1985, chapter, Polynômes Orthogonaux et Applications. Interprets the moments of orthogonal polynomials as weighted Motzkin paths and their Hankel determinants as families of paths that do not meet.
- [The problem of the calissons](https://doi.org/10.1080/00029890.1989.11972212) - Guy David and Carlos Tomei, 1989, article, American Mathematical Monthly. Proves that every lozenge tiling of a regular hexagon uses the same number of lozenges of each of the three kinds, by reading the tiling as a stack of cubes.

### 3. Permutation statistics: inversions, descents and the Eulerian numbers

[Read the chapter online](https://math3.tamnd.com/read/d2/permutation-statistics/).

Key ideas: permutation statistic, inversion of a permutation, Lehmer code, descent of a permutation, major index, Mahonian statistic, Eulerian number, excedance and 3 more.

- [Institutiones calculi differentialis cum eius usu in analysi finitorum ac doctrina serierum](https://scholarlycommons.pacific.edu/euler-works/212/) - Leonhard Euler, 1755, book (free), Academia Imperialis Scientiarum Petropolitana. In Latin. Enestroem number E212, Opera Omnia series 1, volume 10. Euler's textbook of the differential calculus; the first part treats functions of several variables and their differentials, with the theorem on homogeneous functions. An English translation of the first part is Foundations of Differential Calculus (Springer, 2000).
- [Théorie géométrique des polynômes eulériens](https://doi.org/10.1007/BFb0060799) - Dominique Foata and Marcel-Paul Schützenberger, 1970, book (free), Springer. In French. Studies the Eulerian polynomials by combinatorial transformations of permutations, among them the fundamental transformation from cycles to words.
- **The Art of Computer Programming, Volume 1: Fundamental Algorithms** - Donald E. Knuth, 1968, book, Addison-Wesley. Section 2.2.1 on stacks and queues asks which permutations one stack can produce, and shows that their number is the Catalan number.
- **The Art of Computer Programming, Volume 3: Sorting and Searching** - Donald E. Knuth, 1998, book, Addison-Wesley. Section 5.2.1 analyses insertion sort with inversions, Section 5.2.4 merge sort, Section 5.3.1 the minimum number of comparisons for sorting, with the method of Ford and Johnson, and Section 6.2.1 binary search.
- [Combinatorics of Permutations](https://doi.org/10.1201/b12210) - Miklós Bóna, 2012, book, CRC Press. A textbook on permutations. It covers inversions, descents and the Eulerian numbers, the cycles, and pattern avoidance with the Stanley-Wilf limit.
- [Enumerative Combinatorics, Volume 1](https://math.mit.edu/~rstan/ec/) - Richard P. Stanley, 2012, book, Cambridge University Press. The standard graduate text on counting. Chapter 1 has the basic methods, the twelvefold way and many exercises; Chapter 4 counts the matrices with given row and column sums.
- [Eulerian Numbers](https://doi.org/10.1007/978-1-4939-3091-3) - T. Kyle Petersen, 2015, book, Birkhäuser. A book on the Eulerian numbers and their many relatives, with descents, excedances, the Worpitzky identity and the geometry of the Eulerian polynomials.
- [On the Netto inversion number of a sequence](https://doi.org/10.1090/S0002-9939-1968-0223256-9) - Dominique Foata, 1968, article (free), Proceedings of the American Mathematical Society. Gives a bijection of the words of a multiset to themselves that takes the major index to the number of inversions, the second fundamental transformation.
- [Studien über die Bernoullischen und Eulerschen Zahlen](https://doi.org/10.1515/crll.1883.94.203) - Julius Worpitzky, 1883, article, Journal für die reine und angewandte Mathematik. In German. Contains the expansion of the power x^n in binomial coefficients with the Eulerian numbers as coefficients.
- [The indices of permutations and the derivation therefrom of functions of a single variable associated with the permutations of any assemblage of objects](https://doi.org/10.2307/2370312) - Percy A. MacMahon, 1913, article, American Journal of Mathematics. Introduces the index of a permutation, now the major index, the sum of the descent positions, and finds its generating function over the permutations of a multiset.
- [Two applications of general theorems in combinatory analysis: (1) to the theory of inversions of permutations; (2) to the ascertainment of the numbers of terms in the development of a determinant which has amongst its elements an arbitrary number of zeros](https://doi.org/10.1112/plms/s2-15.1.314) - Percy A. MacMahon, 1917, article, Proceedings of the London Mathematical Society. Shows that the number of inversions has the same generating function as the major index, also for words with repeated letters.
- [Restricted permutations](https://doi.org/10.1016/S0195-6698(85)80052-4) - Rodica Simion and Frank W. Schmidt, 1985, article, European Journal of Combinatorics. Counts the permutations that avoid one or more patterns of length 3, with a bijection between the avoiders of 123 and of 132.
- [Exact enumeration of 1342-avoiding permutations: a close link with labeled trees and planar maps](https://doi.org/10.1006/jcta.1997.2800) - Miklós Bóna, 1997, article, Journal of Combinatorial Theory, Series A. Counts the permutations that avoid 1342 by a bijection with labelled trees; the growth rate of their number is 8.
- [Excluded permutation matrices and the Stanley-Wilf conjecture](https://doi.org/10.1016/j.jcta.2004.04.002) - Adam Marcus and Gábor Tardos, 2004, article, Journal of Combinatorial Theory, Series A. Proves the Füredi-Hajnal conjecture that an n by n 0-1 matrix that avoids a given permutation matrix has at most cn ones. The Stanley-Wilf conjecture follows, so the avoiders of a pattern grow at most exponentially.

### 4. q-analogues and the Gaussian binomial coefficients

[Read the chapter online](https://math3.tamnd.com/read/d2/q-analogues/).

Key ideas: q-analogue, q-integer, q-factorial, Gaussian binomial coefficient, q-binomial theorem, q-multinomial coefficient.

- [Introductio in analysin infinitorum, tomus primus](https://scholarlycommons.pacific.edu/euler-works/101/) - Leonhard Euler, 1748, book (free), Marcum-Michaelem Bousquet. In Latin. Enestroem number E101. Chapter 16, De partitione numerorum, counts the partitions of a number with infinite products and proves that the partitions into odd parts and into distinct parts are equal in number. An English translation by John Blanton is Introduction to Analysis of the Infinite (Springer, 1988).
- **The Theory of Partitions** - George E. Andrews, 1976, book, Addison-Wesley. The standard book on integer partitions, reprinted by Cambridge University Press in 1998 (the ISBN is of the reprint). Chapter 1 has Euler's product, the theorem on odd and distinct parts and the pentagonal number theorem.
- [Quantum Calculus](https://doi.org/10.1007/978-1-4613-0071-7) - Victor Kac and Pokman Cheung, 2002, book, Springer. A short book on the q-derivative, the q-integers and Gaussian coefficients, the q-binomial theorems and their use in partitions, at the level of a first course in analysis.
- [Enumerative Combinatorics, Volume 1](https://math.mit.edu/~rstan/ec/) - Richard P. Stanley, 2012, book, Cambridge University Press. The standard graduate text on counting. Chapter 1 has the basic methods, the twelvefold way and many exercises; Chapter 4 counts the matrices with given row and column sums.
- [Proof of the hitherto undemonstrated fundamental theorem of invariants](https://doi.org/10.1080/14786447808639408) - James Joseph Sylvester, 1878, article, The London, Edinburgh, and Dublin Philosophical Magazine and Journal of Science. Proves that the coefficients of the Gaussian polynomials are unimodal, as a step in the count of the invariants of binary forms that Cayley had conjectured.
- [Two applications of general theorems in combinatory analysis: (1) to the theory of inversions of permutations; (2) to the ascertainment of the numbers of terms in the development of a determinant which has amongst its elements an arbitrary number of zeros](https://doi.org/10.1112/plms/s2-15.1.314) - Percy A. MacMahon, 1917, article, Proceedings of the London Mathematical Society. Shows that the number of inversions has the same generating function as the major index, also for words with repeated letters.
- [Orthogonal matrices over finite fields](https://doi.org/10.2307/2317262) - Jessie MacWilliams, 1969, article, The American Mathematical Monthly. Counts the symmetric matrices of each rank over a finite field, and the orthogonal matrices, by recurrences in the size of the matrix.
- [On the foundations of combinatorial theory IV: finite vector spaces and Eulerian generating functions](https://doi.org/10.1002/sapm1970493239) - Jay Goldman and Gian-Carlo Rota, 1970, article, Studies in Applied Mathematics. Counts subspaces, flags and linear maps over a finite field, and makes the Gaussian coefficients the basis of a calculus of generating functions in q.
- [Unimodality of Gaussian coefficients: a constructive proof](https://doi.org/10.1016/0097-3165(90)90018-R) - Kathleen M. O'Hara, 1990, article, Journal of Combinatorial Theory, Series A. Gives the first proof of the unimodality of the Gaussian coefficients by an explicit injection of partitions, without invariant theory or linear algebra.

### 5. Partition identities: Euler's pentagonal number theorem and the Jacobi triple product

[Read the chapter online](https://math3.tamnd.com/read/d2/partition-identities/).

Key ideas: q-Pochhammer symbol, Durfee square, pentagonal number, pentagonal number theorem, Franklin's involution, Jacobi triple product, Rogers-Ramanujan identities.

- [Introductio in analysin infinitorum, tomus primus](https://scholarlycommons.pacific.edu/euler-works/101/) - Leonhard Euler, 1748, book (free), Marcum-Michaelem Bousquet. In Latin. Enestroem number E101. Chapter 16, De partitione numerorum, counts the partitions of a number with infinite products and proves that the partitions into odd parts and into distinct parts are equal in number. An English translation by John Blanton is Introduction to Analysis of the Infinite (Springer, 1988).
- **Combinatory Analysis, Volume II** - Percy A. MacMahon, 1916, book (free), Cambridge University Press. The second volume of MacMahon's treatise. It counts the plane partitions in a box and finds the product formula for their number.
- **The Theory of Partitions** - George E. Andrews, 1976, book, Addison-Wesley. The standard book on integer partitions, reprinted by Cambridge University Press in 1998 (the ISBN is of the reprint). Chapter 1 has Euler's product, the theorem on odd and distinct parts and the pentagonal number theorem.
- [Enumerative Combinatorics, Volume 1](https://math.mit.edu/~rstan/ec/) - Richard P. Stanley, 2012, book, Cambridge University Press. The standard graduate text on counting. Chapter 1 has the basic methods, the twelvefold way and many exercises; Chapter 4 counts the matrices with given row and column sums.
- **Sur le développement du produit infini (1 - x)(1 - x^2)(1 - x^3)(1 - x^4)...** - Fabian Franklin, 1881, article (free), Comptes Rendus de l'Académie des Sciences. In French. A proof of Euler's pentagonal number theorem by a bijection on the partitions into distinct parts, which moves the smallest part or the last diagonal of the Ferrers diagram.
- **A theorem in partitions** - James W. L. Glaisher, 1883, article (free), Messenger of Mathematics. Gives a bijection between the partitions into parts not divisible by k and the partitions in which no part occurs k or more times; for k = 2 it matches odd parts with distinct parts.
- [A Rogers-Ramanujan bijection](https://doi.org/10.1016/0097-3165(81)90062-5) - Adriano M. Garsia and Stephen C. Milne, 1981, article (free), Journal of Combinatorial Theory, Series A. The first bijective proof of the Rogers-Ramanujan identities, built with the involution principle.
- [A constructive theory of partitions, arranged in three acts, an interact and an exodion](https://doi.org/10.2307/2369545) - James Joseph Sylvester and Fabian Franklin, 1882, article, American Journal of Mathematics. Builds the theory of partitions on Ferrers diagrams. It contains Sylvester's bijection between the partitions into odd parts and into distinct parts, the Durfee square and Franklin's proof of the pentagonal number theorem.
- [Second memoir on the expansion of certain infinite products](https://doi.org/10.1112/plms/s1-25.1.318) - Leonard James Rogers, 1893, article, Proceedings of the London Mathematical Society. Proves the two identities now named after Rogers and Ramanujan, in a study of infinite products with q-series; the paper was overlooked for twenty years.
- **Ein Beitrag zur additiven Zahlentheorie und zur Theorie der Kettenbrüche** - Issai Schur, 1917, article, Sitzungsberichte der Preussischen Akademie der Wissenschaften, Physikalisch-Mathematische Klasse. In German. Finds and proves the Rogers-Ramanujan identities independently of Rogers, states them as identities between classes of partitions, and proves them with polynomials that approximate the two sums.
- [Asymptotic formulae in combinatory analysis](https://doi.org/10.1112/plms/s2-17.1.75) - Godfrey H. Hardy and Srinivasa Ramanujan, 1918, article, Proceedings of the London Mathematical Society. Proves the asymptotic formula for the number p(n) of partitions of n and gives a series that computes p(n) exactly for large n.
- [An enumerative proof of an identity of Jacobi](https://doi.org/10.1112/jlms/s1-40.1.55) - Edward M. Wright, 1965, article, Journal of the London Mathematical Society. Proves the Jacobi triple product by counting, with a bijection between pairs of partitions into distinct parts and single partitions.
- [Two enumerative proofs of an identity of Jacobi](https://doi.org/10.1017/S0013091500013377) - Culbreth Sudler Jr., 1966, article, Proceedings of the Edinburgh Mathematical Society. Gives two more proofs of the Jacobi triple product by counting partitions, one of them a bijection.
- [Partition bijections, a survey](https://doi.org/10.1007/s11139-006-9576-1) - Igor Pak, 2006, article, The Ramanujan Journal. Surveys the bijective proofs of partition identities, among them the maps of Glaisher, Sylvester and Franklin, the proofs of the Jacobi triple product, and the bijections for the Rogers-Ramanujan identities.

### 6. Rational generating functions and the transfer matrix method

[Read the chapter online](https://math3.tamnd.com/read/d2/transfer-matrix/).

Key ideas: quasipolynomial, transfer matrix, transfer matrix method, domino tiling, finite automaton, regular language, correlation polynomial.

- [Analytic Combinatorics](https://algo.inria.fr/flajolet/Publications/book.pdf) - Philippe Flajolet and Robert Sedgewick, 2009, book (free), Cambridge University Press. [doi](https://doi.org/10.1017/CBO9780511801655). The symbolic method and the asymptotics of the coefficients of generating functions. Chapter V treats rational functions, transfer matrices, automata and words that avoid patterns.
- [Enumerative Combinatorics, Volume 1](https://math.mit.edu/~rstan/ec/) - Richard P. Stanley, 2012, book, Cambridge University Press. The standard graduate text on counting. Chapter 1 has the basic methods, the twelvefold way and many exercises; Chapter 4 counts the matrices with given row and column sums.
- [Zur Theorie der Matrices](https://doi.org/10.1007/BF01449896) - Oskar Perron, 1907, article, Mathematische Annalen. The theorem that a matrix with positive entries has a positive eigenvalue of largest size with a positive eigenvector, the theorem of Perron of Section 9.1.
- **Über Matrizen aus nicht negativen Elementen** - Georg Frobenius, 1912, article, Sitzungsberichte der Königlich Preussischen Akademie der Wissenschaften zu Berlin. In German. Extends the theorem of Perron to the irreducible nonnegative matrices, with the period and the eigenvalues on the circle of radius r.
- [Representation of Events in Nerve Nets and Finite Automata](https://doi.org/10.1515/9781400882618-002) - S. C. Kleene, 1956, chapter, Automata Studies. Introduces the regular events, now called regular languages, and proves that they are the languages of finite automata.
- [Finite Automata and Their Decision Problems](https://doi.org/10.1147/rd.32.0114) - M. O. Rabin and D. Scott, 1959, article, IBM Journal of Research and Development. Defines finite automata as machines with a finite set of states, and proves that nondeterministic automata accept the same languages as deterministic ones.
- [The statistics of dimers on a lattice: I. The number of dimer arrangements on a quadratic lattice](https://doi.org/10.1016/0031-8914(61)90063-5) - P. W. Kasteleyn, 1961, article, Physica. Counts the domino tilings of an m by n board by a Pfaffian, and gives the product formula with cosines. It finds 12,988,816 tilings of the 8 by 8 board.
- [Dimer problem in statistical mechanics: an exact result](https://doi.org/10.1080/14786436108243366) - H. N. V. Temperley and Michael E. Fisher, 1961, article, Philosophical Magazine. Finds the number of domino tilings of an m by n board, found at the same time as Kasteleyn and in a different way.
- [Fast Pattern Matching in Strings](https://doi.org/10.1137/0206024) - Donald E. Knuth, James H. Morris Jr. and others, 1977, article, SIAM Journal on Computing. Finds the occurrences of a pattern in a text in linear time, with a table of failure links computed from the pattern.
- [String overlaps, pattern matching, and nontransitive games](https://doi.org/10.1016/0097-3165(81)90005-4) - L. J. Guibas and A. M. Odlyzko, 1981, article, Journal of Combinatorial Theory, Series A. Introduces the correlation polynomial of a word, finds the generating function of the words that avoid a pattern, and proves Conway's rule for Penney's game.

### 7. The symbolic method for unlabelled structures

[Read the chapter online](https://math3.tamnd.com/read/d2/symbolic-method/).

Key ideas: combinatorial class, admissible construction, sequence construction, composition of an integer, multiset construction, powerset construction, cycle construction, Motzkin number and 4 more.

- [Analytic Combinatorics](https://algo.inria.fr/flajolet/Publications/book.pdf) - Philippe Flajolet and Robert Sedgewick, 2009, book (free), Cambridge University Press. [doi](https://doi.org/10.1017/CBO9780511801655). The symbolic method and the asymptotics of the coefficients of generating functions. Chapter V treats rational functions, transfer matrices, automata and words that avoid patterns.
- [Enumerative Combinatorics, Volume 2](https://doi.org/10.1017/CBO9780511609589) - Richard P. Stanley, 1999, book, Cambridge University Press. With an appendix by Sergey Fomin. Chapter 7 treats symmetric functions, semistandard tableaux, the Jacobi-Trudi identity by paths that do not meet, and plane partitions with MacMahon's formula.
- **Catalan Numbers** - Richard P. Stanley, 2015, book, Cambridge University Press. A list of 214 kinds of objects that the Catalan numbers count, with proofs, exercises and a chapter on the history of the numbers.
- [Relations between hypersurface cross ratios, and a combinatorial formula for partitions of a polygon, for permanent preponderance, and for non-associative products](https://doi.org/10.1090/S0002-9904-1948-09002-4) - Theodore Motzkin, 1948, article (free), Bulletin of the American Mathematical Society. Studies several counting problems, among them the partitions of a polygon and the products of factors without the associative law, with the numbers now named after Motzkin.
- [On the theory of the analytical forms called trees](https://doi.org/10.1080/14786445708642275) - Arthur Cayley, 1857, article, Philosophical Magazine. Counts the unlabelled rooted trees by an infinite product, the first use of a generating function for trees.
- [Kombinatorische Anzahlbestimmungen für Gruppen, Graphen und chemische Verbindungen](https://doi.org/10.1007/BF02546665) - George Pólya, 1937, article, Acta Mathematica. In German. Counts the colourings of a set up to the action of a group by the cycle index, and applies the count to graphs and to chemical compounds.
- [The Number of Trees](https://doi.org/10.2307/1969046) - Richard Otter, 1948, article, Annals of Mathematics. Proves the dissimilarity characteristic theorem, which counts the free trees from the rooted trees, and finds the growth of both counts.
- [Hipparchus, Plutarch, Schröder, and Hough](https://doi.org/10.2307/2974582) - Richard P. Stanley, 1997, article, American Mathematical Monthly. Tells how D. Hough found that the number 103049 of Hipparchus, quoted by Plutarch, is a little Schröder number.

### 8. Labelled structures and the exponential formula

[Read the chapter online](https://math3.tamnd.com/read/d2/labelled-structures/).

Key ideas: labelled class, labelled product, set construction, labelled cycle construction, exponential formula, connected labelled graph, functional graph, alternating permutation and 1 more.

- [generatingfunctionology](https://www2.math.upenn.edu/~wilf/DownldGF.html) - Herbert S. Wilf, 2006, book (free), A K Peters. A short book on generating functions as a tool for counting. The author made the second edition free to download; Chapters 1 and 2 treat formal power series and the solution of recurrences.
- [Analytic Combinatorics](https://algo.inria.fr/flajolet/Publications/book.pdf) - Philippe Flajolet and Robert Sedgewick, 2009, book (free), Cambridge University Press. [doi](https://doi.org/10.1017/CBO9780511801655). The symbolic method and the asymptotics of the coefficients of generating functions. Chapter V treats rational functions, transfer matrices, automata and words that avoid patterns.
- [Enumerative Combinatorics, Volume 2](https://doi.org/10.1017/CBO9780511609589) - Richard P. Stanley, 1999, book, Cambridge University Press. With an appendix by Sergey Fomin. Chapter 7 treats symmetric functions, semistandard tableaux, the Jacobi-Trudi identity by paths that do not meet, and plane partitions with MacMahon's formula.
- [Enumerative Combinatorics, Volume 1](https://math.mit.edu/~rstan/ec/) - Richard P. Stanley, 2012, book, Cambridge University Press. The standard graduate text on counting. Chapter 1 has the basic methods, the twelvefold way and many exercises; Chapter 4 counts the matrices with given row and column sums.
- **Summirung der Reihe Σ n^m/n! für m = 1, 2, 3, 4, 5, ...** - G. Dobiński, 1877, article (free), Archiv der Mathematik und Physik. In German. Sums the series of m^n/m! for small n and finds the numbers now called the Bell numbers, times e.
- **Développements de sec x et de tang x** - D. André, 1879, article (free), Comptes rendus hebdomadaires des séances de l'Académie des sciences. In French. A short note that counts the alternating permutations and shows that their exponential generating function is sec x + tan x. Free on Gallica.
- [Une théorie combinatoire des séries formelles](https://doi.org/10.1016/0001-8708(81)90052-9) - A. Joyal, 1981, article (free), Advances in Mathematics. In French. Introduces the species of structures, a functorial foundation for labelled counting with exponential generating functions.
- [A New Operation on Sequences: The Boustrophedon Transform](https://doi.org/10.1006/jcta.1996.0087) - J. Millar, N. J. A. Sloane and others, 1996, article (free), Journal of Combinatorial Theory, Series A. Names the boustrophedon transform, traces the triangle for the Euler zigzag numbers back to Seidel in 1877, and studies the transform of many sequences.
- **A theorem on trees** - Arthur Cayley, 1889, article, Quarterly Journal of Pure and Applied Mathematics. States that there are n^(n-2) trees on n labelled vertices, with an argument for small n. Borchardt had found the same number in 1860 by determinants.
- [On the Theory of the Virial Development of the Equation of State of Monoatomic Gases](https://doi.org/10.1063/1.1698742) - R. J. Riddell Jr. and G. E. Uhlenbeck, 1953, article, The Journal of Chemical Physics. Counts labelled graphs and their connected parts for the virial expansion, with the logarithm relation between the two series.
- [Enumeration of Labelled Graphs](https://doi.org/10.4153/CJM-1956-046-2) - E. N. Gilbert, 1956, article, Canadian Journal of Mathematics. Counts the connected graphs on labelled vertices by their number of lines, with variants that allow slings and multiple lines.

### 9. Posets, incidence algebras and Möbius inversion

[Read the chapter online](https://math3.tamnd.com/read/d2/mobius-inversion/).

Key ideas: chain, antichain, interval, locally finite poset, graded poset, lattice, Boolean lattice, divisor lattice and 7 more.

- [Analytic Combinatorics](https://algo.inria.fr/flajolet/Publications/book.pdf) - Philippe Flajolet and Robert Sedgewick, 2009, book (free), Cambridge University Press. [doi](https://doi.org/10.1017/CBO9780511801655). The symbolic method and the asymptotics of the coefficients of generating functions. Chapter V treats rational functions, transfer matrices, automata and words that avoid patterns.
- [Finite Fields](https://doi.org/10.1017/CBO9780511525926) - Rudolf Lidl and Harald Niederreiter, 1997, book, Cambridge University Press. The standard reference on finite fields; Chapter 2 builds the fields with p^n elements and proves that they are the only finite fields. Chapter 3 counts the irreducible polynomials of each degree, and Chapter 4 factors polynomials over finite fields.
- [Enumerative Combinatorics, Volume 1](https://math.mit.edu/~rstan/ec/) - Richard P. Stanley, 2012, book, Cambridge University Press. The standard graduate text on counting. Chapter 1 has the basic methods, the twelvefold way and many exercises; Chapter 4 counts the matrices with given row and column sums.
- [Abstract theory of inversion of finite series](https://doi.org/10.1090/S0002-9947-1935-1501822-0) - Louis Weisner, 1935, article (free), Transactions of the American Mathematical Society. Inverts finite sums over the elements of a lattice, a first general form of Möbius inversion beyond the divisors.
- [On Burnside's problem](https://doi.org/10.1090/S0002-9947-1954-0064049-X) - R. C. Lyndon, 1954, article (free), Transactions of the American Mathematical Society. Introduces the standard sequences, now called Lyndon words, and uses them to build bases for the quotients of the lower central series of a free group.
- [The Möbius function of a lattice](https://doi.org/10.1016/S0021-9800(66)80009-1) - Henry H. Crapo, 1966, article (free), Journal of Combinatorial Theory. Proves the complementation theorem, which writes the Möbius function of a finite lattice as a sum over the pairs of complements of an element.
- [Über eine besondere Art von Umkehrung der Reihen](https://doi.org/10.1515/crll.1832.9.105) - August Ferdinand Möbius, 1832, article, Journal für die reine und angewandte Mathematik. In German. On a special kind of inversion of series. It inverts the relation between the coefficients of a power series and of the series of its values at x, x^2, x^3 and so on, and the coefficients that appear are the values of the function now called mu(n).
- [The Eulerian functions of a group](https://doi.org/10.1093/qmath/os-7.1.134) - P. Hall, 1936, article, The Quarterly Journal of Mathematics. Counts the generating sets of a finite group by inversion over its lattice of subgroups, and expresses the Möbius function as an alternating count of chains.
- [Free Differential Calculus, IV. The Quotient Groups of the Lower Central Series](https://doi.org/10.2307/1970044) - K.-T. Chen, R. H. Fox and others, 1958, article, Annals of Mathematics. Proves that each word factors in one way as a nonincreasing product of Lyndon words, the factorization now named after the three authors.
- [On the foundations of combinatorial theory I. Theory of Möbius Functions](https://doi.org/10.1007/BF00531932) - Gian-Carlo Rota, 1964, article, Zeitschrift für Wahrscheinlichkeitstheorie und Verwandte Gebiete. Founds the theory of Möbius functions of locally finite posets, with the incidence algebra, the product theorem, Galois connections and the chromatic polynomial through the lattice of bonds.
- [Factorizing words over an ordered alphabet](https://doi.org/10.1016/0196-6774(83)90017-2) - Jean-Pierre Duval, 1983, article, Journal of Algorithms. Gives a linear time algorithm for the factorization of a word into a nonincreasing product of Lyndon words, and an algorithm that lists the Lyndon words in order.

### 10. Counting up to symmetry: Burnside's lemma and Pólya's theorem

[Read the chapter online](https://math3.tamnd.com/read/d2/polya/).

Key ideas: permutation group, necklace, bracelet, cycle index, pattern inventory, Pólya enumeration theorem.

- [Theory of Groups of Finite Order](https://archive.org/details/cu31924086163726) - William Burnside, 1897, book (free), Cambridge University Press. The first book in English on finite groups. It proves the count of the orbits of a group action as the average number of fixed points, a lemma known before to Cauchy and to Frobenius.
- [Analytic Combinatorics](https://algo.inria.fr/flajolet/Publications/book.pdf) - Philippe Flajolet and Robert Sedgewick, 2009, book (free), Cambridge University Press. [doi](https://doi.org/10.1017/CBO9780511801655). The symbolic method and the asymptotics of the coefficients of generating functions. Chapter V treats rational functions, transfer matrices, automata and words that avoid patterns.
- **Graphical Enumeration** - Frank Harary and Edgar M. Palmer, 1973, book, Academic Press. The standard reference for counting graphs, digraphs and trees up to isomorphism with the cycle index, with Redfield's and Pólya's methods, the asymptotics of the counts and many tables.
- [Enumerative Combinatorics, Volume 2](https://doi.org/10.1017/CBO9780511609589) - Richard P. Stanley, 1999, book, Cambridge University Press. With an appendix by Sergey Fomin. Chapter 7 treats symmetric functions, semistandard tableaux, the Jacobi-Trudi identity by paths that do not meet, and plane partitions with MacMahon's formula.
- [On Cayley's Enumeration of Alkanes (or 4-Valent Trees)](https://cs.uwaterloo.ca/journals/JIS/cayley.html) - Eric M. Rains and N. J. A. Sloane, 1999, article (free), Journal of Integer Sequences. Corrects and extends Cayley's counts of the alkanes of 1875, with the centred and bicentred trees counted separately. The correct totals for 12 and 13 carbon atoms are 355 and 802.
- [On the theory of the analytical forms called trees](https://doi.org/10.1080/14786445708642275) - Arthur Cayley, 1857, article, Philosophical Magazine. Counts the unlabelled rooted trees by an infinite product, the first use of a generating function for trees.
- [Ueber die analytischen Figuren, welche in der Mathematik Bäume genannt werden und ihre Anwendung auf die Theorie chemischer Verbindungen](https://doi.org/10.1002/cber.18750080252) - Arthur Cayley, 1875, article, Berichte der deutschen chemischen Gesellschaft. In German. Counts the alkanes with up to 13 carbon atoms as the trees whose vertices have at most 4 neighbours, by their centres. The totals for 12 and 13 carbon atoms are wrong.
- [Ueber die Congruenz nach einem aus zwei endlichen Gruppen gebildeten Doppelmodul](https://doi.org/10.1515/crll.1887.101.273) - Ferdinand Georg Frobenius, 1887, article, Journal für die reine und angewandte Mathematik. In German. Burnside's book of 1897 attributes to this paper the count of the orbits of a finite group as the average number of fixed points, the formula now often called Burnside's lemma.
- [The Theory of Group-Reduced Distributions](https://doi.org/10.2307/2370675) - J. Howard Redfield, 1927, article, American Journal of Mathematics. Counts the classes of distributions under a group with the cycle index, ten years before Pólya. The paper went almost unnoticed until Harary and Palmer explained its methods in 1967.
- [Kombinatorische Anzahlbestimmungen für Gruppen, Graphen und chemische Verbindungen](https://doi.org/10.1007/BF02546665) - George Pólya, 1937, article, Acta Mathematica. In German. Counts the colourings of a set up to the action of a group by the cycle index, and applies the count to graphs and to chemical compounds.
- [The Number of Trees](https://doi.org/10.2307/1969046) - Richard Otter, 1948, article, Annals of Mathematics. Proves the dissimilarity characteristic theorem, which counts the free trees from the rooted trees, and finds the growth of both counts.

### 11. Asymptotics of coefficients: poles, saddle points and a first look at singularity analysis

[Read the chapter online](https://math3.tamnd.com/read/d2/coefficient-asymptotics/).

Key ideas: exponential growth rate, dominant singularity, saddle point bound, saddle point method, singularity analysis, transfer theorem.

- **Methodus Differentialis: sive Tractatus de Summatione et Interpolatione Serierum Infinitarum** - James Stirling, 1730, book (free), London. In Latin. Example 2 of Proposition 28 computes the logarithm of a factorial with a series and finds the constant as the square root of twice pi, which completes the formula that de Moivre found with an unknown constant. An annotated English translation by Ian Tweddle, James Stirling's Methodus Differentialis, appeared with Springer in 2003.
- **Cours d'analyse de l'École royale polytechnique. Première partie: Analyse algébrique** - Augustin-Louis Cauchy, 1821, book (free), Debure. In French. Defines a limit in words, as a value that the successive values of a variable approach as close as one wants, and uses inequalities in its proofs. An English translation by Robert E. Bradley and C. Edward Sandifer appeared with Springer in 2009.
- [generatingfunctionology](https://www2.math.upenn.edu/~wilf/DownldGF.html) - Herbert S. Wilf, 2006, book (free), A K Peters. A short book on generating functions as a tool for counting. The author made the second edition free to download; Chapters 1 and 2 treat formal power series and the solution of recurrences.
- [Analytic Combinatorics](https://algo.inria.fr/flajolet/Publications/book.pdf) - Philippe Flajolet and Robert Sedgewick, 2009, book (free), Cambridge University Press. [doi](https://doi.org/10.1017/CBO9780511801655). The symbolic method and the asymptotics of the coefficients of generating functions. Chapter V treats rational functions, transfer matrices, automata and words that avoid patterns.
- **Asymptotic Methods in Analysis** - N. G. de Bruijn, 1958, book, North-Holland. A short book on asymptotic estimates, with the saddle point method, Laplace's method and the asymptotics of sums and of implicit functions. Dover reprinted the third edition in 1981.
- [Essai sur l'étude des fonctions données par leur développement de Taylor](http://www.numdam.org/item/JMPA_1892_4_8__101_0/) - Jacques Hadamard, 1892, article (free), Journal de Mathématiques Pures et Appliquées (4e série). In French. Hadamard's thesis, with the formula for the radius of convergence.
- [Asymptotic formulae in combinatory analysis](https://doi.org/10.1112/plms/s2-17.1.75) - Godfrey H. Hardy and Srinivasa Ramanujan, 1918, article, Proceedings of the London Mathematical Society. Proves the asymptotic formula for the number p(n) of partitions of n and gives a series that computes p(n) exactly for large n.
- [Kombinatorische Anzahlbestimmungen für Gruppen, Graphen und chemische Verbindungen](https://doi.org/10.1007/BF02546665) - George Pólya, 1937, article, Acta Mathematica. In German. Counts the colourings of a set up to the action of a group by the cycle index, and applies the count to graphs and to chemical compounds.
- [On an Elementary Proof of Some Asymptotic Formulas in the Theory of Partitions](https://doi.org/10.2307/1968802) - Paul Erdős, 1942, article, Annals of Mathematics. Proves log p(n) ~ π √(2n/3) without complex analysis, from the identity n p(n) = Σ σ(k) p(n - k), and shows that p(n) n e^(-π √(2n/3)) tends to a constant, without finding the constant.
- [The Number of Trees](https://doi.org/10.2307/1969046) - Richard Otter, 1948, article, Annals of Mathematics. Proves the dissimilarity characteristic theorem, which counts the free trees from the rooted trees, and finds the growth of both counts.
- **An asymptotic formula for the Bell numbers** - Leo Moser and Max Wyman, 1955, article, Transactions of the Royal Society of Canada, Section III. Finds the asymptotic expansion of the Bell numbers from the integral of the coefficient over a circle through the saddle point r, with r e^r = n. MR 0078489.
- [A Generalisation of Stirling's Formula](https://doi.org/10.1515/crll.1956.196.67) - W. K. Hayman, 1956, article, Journal für die reine und angewandte Mathematik. Defines the admissible functions and proves the saddle point formula for their coefficients, with Stirling's formula as the case of e^z. Shows that the class contains e^z and is closed under the exponential.
- [Singularity Analysis of Generating Functions](https://doi.org/10.1137/0403019) - Philippe Flajolet and Andrew Odlyzko, 1990, article, SIAM Journal on Discrete Mathematics. Proves the transfer theorems, which turn an expansion of a function near its dominant singularity in powers of (1 - z) and of log 1/(1 - z) into an expansion of its coefficients, for functions analytic in a Delta domain.

### 12. Lagrange inversion and the enumeration of trees

[Read the chapter online](https://math3.tamnd.com/read/d2/lagrange-inversion/).

Key ideas: compositional inverse, Lagrange inversion formula, Łukasiewicz word, Fuss-Catalan number, rooted labelled tree, Lagrange-Bürmann formula, Lambert W function, Galton-Watson tree.

- [Analytic Combinatorics](https://algo.inria.fr/flajolet/Publications/book.pdf) - Philippe Flajolet and Robert Sedgewick, 2009, book (free), Cambridge University Press. [doi](https://doi.org/10.1017/CBO9780511801655). The symbolic method and the asymptotics of the coefficients of generating functions. Chapter V treats rational functions, transfer matrices, automata and words that avoid patterns.
- [Enumerative Combinatorics, Volume 2](https://doi.org/10.1017/CBO9780511609589) - Richard P. Stanley, 1999, book, Cambridge University Press. With an appendix by Sergey Fomin. Chapter 7 treats symmetric functions, semistandard tableaux, the Jacobi-Trudi identity by paths that do not meet, and plane partitions with MacMahon's formula.
- **Nouvelle méthode pour résoudre les équations littérales par le moyen des séries** - Joseph-Louis Lagrange, 1770, article (free), Mémoires de l'Académie royale des sciences et belles-lettres de Berlin. In French. The volume for 1768, printed in 1770; reprinted in Œuvres de Lagrange, volume 3, pages 5-73. Gives the root of an equation as a series, the inversion formula that carries Lagrange's name.
- **Solutio quaestionis, quot modis polygonum n laterum in polygona m laterum, per diagonales resolvi queat** - Nicolas Fuss, 1791, article (free), Nova Acta Academiae Scientiarum Imperialis Petropolitanae. In Latin. Counts the ways to cut a polygon by diagonals into polygons with a given number of sides, which gives the numbers now called the Fuss-Catalan numbers.
- **Rapport sur deux mémoires d'analyse du professeur Burmann** - Joseph-Louis Lagrange and Adrien-Marie Legendre, 1799, article (free), Mémoires de l'Institut national des sciences et arts: Sciences mathématiques et physiques. In French. The report to the Institut national on two memoirs of H. H. Bürmann, with his expansion of a function H(T) of the root in powers of a series, the form now called the Lagrange-Bürmann formula.
- [On the probability of the extinction of families](https://doi.org/10.2307/2841222) - Henry William Watson and Francis Galton, 1875, article (free), The Journal of the Anthropological Institute of Great Britain and Ireland. Galton states the problem of the extinction of family names, and Watson solves it by iterating the generating function of the number of sons. Watson's conclusion that every name dies out was wrong; the smallest fixed point gives the answer.
- [The multiplicative process](https://doi.org/10.1214/aoms/1177730031) - Richard Otter, 1949, article (free), The Annals of Mathematical Statistics. Studies branching processes with generating functions and finds the law of the total progeny by Lagrange's series, with its decay n^(-3/2) in the critical case.
- [Functional composition patterns and power series reversion](https://doi.org/10.1090/S0002-9947-1960-0114765-9) - George N. Raney, 1960, article (free), Transactions of the American Mathematical Society. Counts the coefficients of the inverse of a power series by a lemma on the cyclic shifts of sequences.
- [Lagrange inversion](https://doi.org/10.1016/j.jcta.2016.06.018) - Ira M. Gessel, 2016, article (free), Journal of Combinatorial Theory, Series A. A survey of the many forms and proofs of Lagrange inversion, with its history and its uses in enumeration.
- [Beweis eines Ausdruckes, von welchem die Binomial-Formel ein einzelner Fall ist](https://doi.org/10.1515/crll.1826.1.159) - Niels Henrik Abel, 1826, article, Journal für die reine und angewandte Mathematik. In German. Proves the identity now called Abel's binomial identity, which reduces to the binomial theorem when one parameter is 0.
- [Ueber eine der Interpolation entsprechende Darstellung der Eliminations-Resultante](https://doi.org/10.1515/crll.1860.57.111) - Carl Wilhelm Borchardt, 1860, article, Journal für die reine und angewandte Mathematik. In German. Computes a determinant as a sum over trees, and finds by this the number n^(n-2) of trees on n labelled vertices. Cayley refers to this paper in his note of 1889.
- **A theorem on trees** - Arthur Cayley, 1889, article, Quarterly Journal of Pure and Applied Mathematics. States that there are n^(n-2) trees on n labelled vertices, with an argument for small n. Borchardt had found the same number in 1860 by determinants.
- [The total progeny in a branching process and a related random walk](https://doi.org/10.2307/3212112) - Meyer Dwass, 1969, article, Journal of Applied Probability. Proves that the total progeny of a branching process started by k individuals is n with the probability (k/n) P(S_n = n - k), where S_n is a sum of n offspring numbers.
- [On the Lambert W function](https://doi.org/10.1007/BF02124750) - Robert M. Corless, Gaston H. Gonnet and others, 1996, article, Advances in Computational Mathematics. Names the function W with w e^w = x, collects its branches, series and history, and its uses from trees to delay equations.

## People

The people whose works this volume cites most, and the people chosen for it.

- [Dana Scott](https://www.cmu.edu/math/people/faculty/scott.html) - Born 1932, Logic, set theory and semantics. Shared the Turing Award with Rabin for their work on finite automata, proved that a measurable cardinal contradicts the axiom of constructibility, and used Boolean-valued models to prove the continuum hypothesis independent. Volumes: [F5](../volumes/F5-computability.md), [F9](../volumes/F9-forcing.md), [D2](../volumes/D2-combinatorics.md). Cited works: 4.
- [Michael O. Rabin](https://en.wikipedia.org/wiki/Michael_O._Rabin) - 1931 to 2026, Automata, algorithms and cryptography. Wrote with Dana Scott the paper on finite automata and their decision problems, found the Miller-Rabin randomized primality test, and gave a signature scheme that is as hard to break as factoring. Volumes: [F5](../volumes/F5-computability.md), [A5](../volumes/A5-galois-theory.md), [T1](../volumes/T1-elementary-number-theory.md), [D2](../volumes/D2-combinatorics.md), [D12](../volumes/D12-algorithms.md), [C9](../volumes/C9-cryptography.md). Cited works: 6.
- [Stephen Cole Kleene](https://mathshistory.st-andrews.ac.uk/Biographies/Kleene/) - 1909 to 1994, Recursion theory. Developed recursion theory, with the arithmetical hierarchy, degrees of computability, finite automata and regular sets, and recursive realizability, and wrote Introduction to Metamathematics. Volumes: [F5](../volumes/F5-computability.md), [F7](../volumes/F7-type-theory.md), [D2](../volumes/D2-combinatorics.md). Cited works: 9.
- **Donald E. Knuth** - Volumes: [S17](../volumes/S17-functions-and-graphs.md), [S20](../volumes/S20-sequences-and-series.md), [S21](../volumes/S21-counting-and-probability.md), [S24](../volumes/S24-precalculus.md), [F1](../volumes/F1-proofs.md), [F5](../volumes/F5-computability.md), [A4](../volumes/A4-rings.md), [N1](../volumes/N1-calculus.md) and 11 more. Cited works: 10.
- **Richard P. Stanley** - Volumes: [A2](../volumes/A2-advanced-linear-algebra.md), [A9](../volumes/A9-lie-algebras.md), [D1](../volumes/D1-discrete-mathematics.md), [D2](../volumes/D2-combinatorics.md), [D3](../volumes/D3-graph-theory.md), [D11](../volumes/D11-olympiad-combinatorics.md). Cited works: 6.
- **Arthur Cayley** - Volumes: [F6](../volumes/F6-category-theory.md), [A1](../volumes/A1-linear-algebra.md), [A2](../volumes/A2-advanced-linear-algebra.md), [A3](../volumes/A3-groups.md), [N2](../volumes/N2-multivariable-calculus.md), [N10](../volumes/N10-dynamical-systems.md), [G2](../volumes/G2-classical-geometry.md), [G17](../volumes/G17-geometric-group-theory.md) and 2 more. Cited works: 8.
- **Ira M. Gessel** - Volumes: [A1](../volumes/A1-linear-algebra.md), [D2](../volumes/D2-combinatorics.md). Cited works: 3.
- **Percy A. MacMahon** - Volumes: [D2](../volumes/D2-combinatorics.md). Cited works: 3.
- **Adriano M. Garsia** - Volumes: [N16](../volumes/N16-ergodic-theory.md), [D2](../volumes/D2-combinatorics.md), [D11](../volumes/D11-olympiad-combinatorics.md). Cited works: 3.
- **Andrew Odlyzko** - Volumes: [D2](../volumes/D2-combinatorics.md), [D5](../volumes/D5-coding-theory.md), [P3](../volumes/P3-probability-theory.md). Cited works: 3.
- **Dominique Foata** - Volumes: [D2](../volumes/D2-combinatorics.md). Cited works: 2.
- **Fabian Franklin** - Volumes: [D1](../volumes/D1-discrete-mathematics.md), [D2](../volumes/D2-combinatorics.md), [D11](../volumes/D11-olympiad-combinatorics.md). Cited works: 2.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Combinatorics/Enumerative` (`Catalan`, `Partition`, `Pentagonal`, `InclusionExclusion`, `IncidenceAlgebra.lean`, `Stirling.lean`, `Bell.lean`), `Mathlib/RingTheory/PowerSeries`, `Mathlib/GroupTheory/GroupAction` for Burnside's lemma.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
