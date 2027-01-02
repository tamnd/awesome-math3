# A17 Matrix Analysis

This page in Vietnamese: [Tiếng Việt](../vi/volumes/A17-matrix-analysis.md).

[Awesome Math 3.0](../README.md) / [Algebra](../shelves/A-algebra.md) / A17

Graduate. Status: being written. Size: 400 pages. 6 of 13 chapters written.

## Read it

- [Read online](https://math3.tamnd.com/read/a17/) - The handbook volume on the website, chapter by chapter.
- [PDF](https://github.com/tamnd/math3-handbook/releases/latest/download/A17-matrix-analysis.pdf) - The handbook volume as one PDF, from the latest release.
- [EPUB](https://github.com/tamnd/math3-handbook/releases/latest/download/A17-matrix-analysis.epub) - The handbook volume as an e-book, from the latest release.
- [PDF in Vietnamese](https://github.com/tamnd/math3-handbook/releases/latest/download/A17-matrix-analysis-vi.pdf) - The Vietnamese edition as one PDF.
- [EPUB in Vietnamese](https://github.com/tamnd/math3-handbook/releases/latest/download/A17-matrix-analysis-vi.epub) - The Vietnamese edition as an e-book.

## Before and after

Read first: [A2 Advanced Linear Algebra](../volumes/A2-advanced-linear-algebra.md), [N3 Real Analysis](../volumes/N3-real-analysis.md).

## Why read it

If you know the eigenvalues of $A$ and of $B$, what can you say about those of $A + B$? Questions of this kind run through numerical analysis, quantum information, statistics and combinatorics. This volume gives the inequalities, the majorization theory and the interlacing arguments that answer them, up to the solution of Horn's problem and the method behind the Kadison-Singer theorem.

**Milestone.** The solution of Horn's problem: the possible eigenvalues of $A + B$ for Hermitian $A$ and $B$ with given spectra are exactly those that satisfy Horn's inequalities (Klyachko, 1998; Knutson and Tao, 1999).

## Start here

The books that most chapters of this volume cite.

- [Matrix Analysis](https://doi.org/10.1007/978-1-4612-0653-8) - Rajendra Bhatia, 1997, book, Springer. Chapter IV treats symmetric norms, Chapter V operator monotone functions, and Chapter IX a selection of matrix inequalities.
- [Matrix Analysis](https://doi.org/10.1017/CBO9781139020411) - Roger A. Horn and Charles R. Johnson, 2013, book, Cambridge University Press. Section 0.4 collects the facts on rank, among them the inequality of Sylvester for the rank of a product.
- [Inequalities: Theory of Majorization and Its Applications](https://doi.org/10.1007/978-0-387-68276-1) - Albert W. Marshall, Ingram Olkin and others, 2011, book, Springer. The standard reference on majorization. Chapters 1 to 3 treat the order, doubly stochastic matrices, Birkhoff's theorem and Schur-convex functions.
- [Topics in Matrix Analysis](https://doi.org/10.1017/CBO9780511840371) - Roger A. Horn and Charles R. Johnson, 1991, book, Cambridge University Press. Section 6.4 gives the conditions on the Jordan structure under which a singular matrix has a square root.

## Chapters

### 1. Unitary similarity and normal matrices

[Read the chapter online](https://math3.tamnd.com/read/a17/unitary-similarity/).

Key ideas: unitary similarity, Specht's theorem, Toeplitz-Hausdorff theorem, numerical radius, unitary dilation, von Neumann's inequality.

- [Topics in Matrix Analysis](https://doi.org/10.1017/CBO9780511840371) - Roger A. Horn and Charles R. Johnson, 1991, book, Cambridge University Press. Section 6.4 gives the conditions on the Jordan structure under which a singular matrix has a square root.
- [Matrix Analysis](https://doi.org/10.1007/978-1-4612-0653-8) - Rajendra Bhatia, 1997, book, Springer. Chapter IV treats symmetric norms, Chapter V operator monotone functions, and Chapter IX a selection of matrix inequalities.
- [Matrix Analysis](https://doi.org/10.1017/CBO9781139020411) - Roger A. Horn and Charles R. Johnson, 2013, book, Cambridge University Press. Section 0.4 collects the facts on rank, among them the inequality of Sylvester for the rank of a product.
- [On the numerical range of a bounded operator](https://doi.org/10.1307/mmj/1028997958) - William F. Donoghue, 1957, article (free), Michigan Mathematical Journal. Shows that a corner of the boundary of the numerical range is an eigenvalue.
- [A complete set of unitary invariants for operators generating finite W*-algebras of type I](https://doi.org/10.2140/pjm.1962.12.1405) - Carl Pearcy, 1962, article (free), Pacific Journal of Mathematics. Theorem 1 shows that in Specht's theorem the words of length at most 2n^2 are enough for n x n matrices.
- [An elementary proof of the power inequality for the numerical radius](https://doi.org/10.1307/mmj/1031732779) - Carl Pearcy, 1966, article (free), Michigan Mathematical Journal. Proves w(A^k) <= w(A)^k with roots of unity and the resolvent, the method of Section 1.7.
- [Über die charakteristischen Wurzeln einer linearen Substitution mit einer Anwendung auf die Theorie der Integralgleichungen](https://doi.org/10.1007/BF01450045) - Issai Schur, 1909, article, Mathematische Annalen. In German. Proves that every complex square matrix is unitarily similar to a triangular one, and uses it to bound the sum of the squares of the eigenvalues.
- [Das algebraische Analogon zu einem Satze von Fejér](https://doi.org/10.1007/BF01212904) - Otto Toeplitz, 1918, article, Mathematische Zeitschrift. In German. Introduces the numerical range of a matrix and proves that its boundary is convex.
- [Der Wertvorrat einer Bilinearform](https://doi.org/10.1007/BF01292610) - Felix Hausdorff, 1919, article, Mathematische Zeitschrift. In German. It completes the work of Toeplitz and proves that the numerical range is convex.
- [Einige Sätze über Matrizen](https://doi.org/10.4099/jjm1924.13.0_361) - Kenjiro Shoda, 1936, article, Japanese Journal of Mathematics. In German. Proves that over a field of characteristic 0 every matrix of trace 0 is a commutator.
- **Zur Theorie der Matrizen. II** - Wilhelm Specht, 1940, article, Jahresbericht der Deutschen Mathematiker-Vereinigung. In German. Shows that two complex matrices are unitarily similar if and only if the traces of all words in the matrix and its adjoint agree. zbMATH 66.0043.01.
- **Normal dilations and extensions of operators** - Paul R. Halmos, 1950, article, Summa Brasiliensis Mathematicae. Builds the unitary dilation of a contraction in the 2 x 2 block form. zbMATH 0041.23201 gives the title as "Normal dilatations and extensions of operators".
- [Eine Spektraltheorie für allgemeine Operatoren eines unitären Raumes](https://doi.org/10.1002/mana.3210040124) - John von Neumann, 1951, article, Mathematische Nachrichten. In German. Proves that a polynomial in a contraction has norm at most the maximum of the polynomial on the unit disc. The volume carries the year 1950/51; Crossref gives 1950 and zbMATH gives 1951.
- **On the contractive linear transformations of n-dimensional vector space** - Jenő Egerváry, 1954, article, Acta Scientiarum Mathematicarum (Szeged). Builds, for a contraction of size n and a number N, a unitary matrix of size (N+1)n whose first N powers have the contraction powers in a corner. zbMATH 0056.11004.
- **A strange dilation theorem** - Charles A. Berger, 1965, article, Notices of the American Mathematical Society. Abstract 625-152. Announces a dilation theorem for the operators with numerical radius at most 1, which gives the power inequality. Cited from Klaja, Mashreghi and Ransford, arXiv 1510.08132; we did not see the abstract.
- [Numerical range and functional calculus in Hilbert space](https://doi.org/10.1016/j.jfa.2006.10.013) - Michel Crouzeix, 2007, article, Journal of Functional Analysis. Proves that the norm of p(A) is at most 11.08 times the maximum of |p| on the numerical range of A.
- [The numerical range is a (1+√2)-spectral set](https://doi.org/10.1137/17M1116672) - Michel Crouzeix and César Palencia, 2017, article, SIAM Journal on Matrix Analysis and Applications. Proves that the norm of p(A) is at most (1+√2) times the maximum of |p| on the numerical range of A.
- [The Numerical Range Is a 2-Spectral Set](https://www.preprints.org/manuscript/202607.1919) - Shanmu Jin, 2026, report (free), Preprints.org. [doi](https://doi.org/10.20944/preprints202607.1919.v1). Preprint of July 27, 2026, with a version 4 of August 7, 2026. Claims the constant 2 in Crouzeix's inequality for every matrix and every polynomial. Not refereed. We read only the abstract.
- [A solution to Crouzeix's conjecture](https://arxiv.org/abs/2608.03841) - Emiel Lorist and Felix Schwenninger, 2026, report (free), arXiv. [doi](https://doi.org/10.48550/arXiv.2608.03841). Preprint of August 4, 2026, revised August 17, 2026. Claims that the numerical range is a 2-spectral set. Not refereed. We read only the abstract.
- [The Sharp Numerical-Range Spectral-Set Inequality](https://www.preprints.org/manuscript/202608.1661) - Qinyu Luo, 2026, report (free), Preprints.org. [doi](https://doi.org/10.20944/preprints202608.1661.v1). Preprint of August 25, 2026. Claims the constant 2 in Crouzeix's inequality for every matrix and every rational function with poles off the numerical range. Not refereed. We read only the abstract.
- [The complete Crouzeix theorem: optimal similarity and a common positive boundary representation](https://github.com/openai/math/blob/main/preprints/The-complete-Crouzeix-theorem-September-23-2026/paper.pdf) - OpenAI, 2026, report (free), OpenAI. Claims the constant 2 in Crouzeix's inequality for every bounded operator on a complex Hilbert space and every polynomial with matrix coefficients. Not refereed.

### 2. Variational principles and Weyl's inequalities

[Read the chapter online](https://math3.tamnd.com/read/a17/weyl-inequalities/).

Key ideas: Ky Fan's maximum principle, matrix compression, inverse interlacing, Wielandt's minimax principle.

- [Matrix Analysis](https://doi.org/10.1007/978-1-4612-0653-8) - Rajendra Bhatia, 1997, book, Springer. Chapter IV treats symmetric norms, Chapter V operator monotone functions, and Chapter IX a selection of matrix inequalities.
- [Matrix Analysis](https://doi.org/10.1017/CBO9781139020411) - Roger A. Horn and Charles R. Johnson, 2013, book, Cambridge University Press. Section 0.4 collects the facts on rank, among them the inequality of Sylvester for the rank of a product.
- [Über quadratische Formen mit reellen Koeffizienten](https://doi.org/10.1007/BF01693781) - Ernst Fischer, 1905, article, Monatshefte für Mathematik und Physik. In German. The first statement of the min-max formula for the eigenvalues of a real quadratic form.
- [Das asymptotische Verteilungsgesetz der Eigenwerte linearer partieller Differentialgleichungen (mit einer Anwendung auf die Theorie der Hohlraumstrahlung)](https://doi.org/10.1007/BF01456804) - Hermann Weyl, 1912, article, Mathematische Annalen. In German. The law for the number of eigenvalues of the Laplacian below a bound, proved with the inequalities for the eigenvalues of a sum that now carry Weyl's name.
- [Über die Eigenwerte bei den Differentialgleichungen der mathematischen Physik](https://doi.org/10.1007/BF01199396) - Richard Courant, 1920, article, Mathematische Zeitschrift. In German. The min-max principle for the eigenvalues of differential operators, used to compare the eigenvalues of different regions.
- [On a theorem of Weyl concerning eigenvalues of linear transformations I](https://doi.org/10.1073/pnas.35.11.652) - Ky Fan, 1949, article, Proceedings of the National Academy of Sciences. Proves that the sum of the k largest eigenvalues of a Hermitian matrix is a maximum over orthonormal lists of k vectors, and gets inequalities for the sums of the eigenvalues of A + B.
- [An extremum property of sums of eigenvalues](https://doi.org/10.1090/S0002-9939-1955-0067842-9) - Helmut Wielandt, 1955, article, Proceedings of the American Mathematical Society. Writes the sum of the eigenvalues with any given indices as a maximum over chains of subspaces of a minimum over orthonormal lists, and gets Lidskii's inequalities from it.
- [Imbedding conditions for Hermitian and normal matrices](https://doi.org/10.4153/CJM-1957-036-1) - Ky Fan and Gordon Pall, 1957, article, Canadian Journal of Mathematics. Shows that interlacing is the exact condition for a Hermitian matrix with given eigenvalues to be a principal submatrix of one with other given eigenvalues, and treats normal matrices too.
- [A quantitative formulation of Sylvester's law of inertia](https://doi.org/10.1073/pnas.45.5.740) - Alexander M. Ostrowski, 1959, article, Proceedings of the National Academy of Sciences. Shows that each eigenvalue of S^*AS is the eigenvalue of A with the same index times a factor between the smallest and the largest eigenvalue of S^*S.
- [On induced subgraphs of the cube](https://doi.org/10.1016/0097-3165(88)90034-9) - F. R. K. Chung, Zoltán Füredi and others, 1988, article, Journal of Combinatorial Theory, Series A. Asks for the least largest degree of an induced subgraph of the cube on more than half of the vertices, and bounds it from below by a multiple of log n and from above by the ceiling of the square root of n.
- [On the degree of Boolean functions as real polynomials](https://doi.org/10.1007/bf01263419) - Noam Nisan and Mario Szegedy, 1994, article, Computational Complexity. Proves that the block sensitivity is at most twice the square of the degree and bounds the number of relevant variables of a function of degree d, and asks if the block sensitivity is at most a polynomial in the sensitivity.
- [Induced subgraphs of hypercubes and a proof of the Sensitivity Conjecture](https://doi.org/10.4007/annals.2019.190.3.6) - Hao Huang, 2019, article, Annals of Mathematics. A proof in six pages, by Cauchy interlacing for a signed adjacency matrix of the cube, of a conjecture that had been open for thirty years.

### 3. Majorization and doubly stochastic matrices

[Read the chapter online](https://math3.tamnd.com/read/a17/majorization/).

Key ideas: majorization, T-transform, Schur-convex function, weak majorization, doubly substochastic matrix, log majorization.

- [Matrix Analysis](https://doi.org/10.1007/978-1-4612-0653-8) - Rajendra Bhatia, 1997, book, Springer. Chapter IV treats symmetric norms, Chapter V operator monotone functions, and Chapter IX a selection of matrix inequalities.
- [Inequalities: Theory of Majorization and Its Applications](https://doi.org/10.1007/978-0-387-68276-1) - Albert W. Marshall, Ingram Olkin and others, 2011, book, Springer. The standard reference on majorization. Chapters 1 to 3 treat the order, doubly stochastic matrices, Birkhoff's theorem and Schur-convex functions.
- [Matrix Analysis](https://doi.org/10.1017/CBO9781139020411) - Roger A. Horn and Charles R. Johnson, 2013, book, Cambridge University Press. Section 0.4 collects the facts on rank, among them the inequality of Sylvester for the rank of a product.
- [Some Methods applicable to Identities and Inequalities of Symmetric Algebraic Functions of n Letters](https://doi.org/10.1017/S001309150003460X) - R. F. Muirhead, 1902, article, Proceedings of the Edinburgh Mathematical Society. Compares symmetric sums of monomials, with the condition on the exponents that is now called majorization.
- [Über Graphen und ihre Anwendung auf Determinantentheorie und Mengenlehre](https://doi.org/10.1007/BF01456961) - Dénes Kőnig, 1916, article, Mathematische Annalen. Proves that a regular bipartite graph has a perfect matching and that its edges split into perfect matchings, with uses for determinants and for infinite sets.
- **Über eine Klasse von Mittelbildungen mit Anwendungen auf die Determinantentheorie** - Issai Schur, 1923, article, Sitzungsberichte der Berliner Mathematischen Gesellschaft. Averages with doubly stochastic weights, applied to the diagonal and the eigenvalues of a Hermitian form. Record zbMATH 49.0054.01.
- [Some simple inequalities satisfied by convex functions](https://zbmath.org/?q=an:55.0740.04) - G. H. Hardy, J. E. Littlewood and others, 1929, article, Messenger of Mathematics. Proves that the partial sums, the doubly stochastic matrices and the sums of convex functions give the same order on lists. Record JFM 55.0740.04.
- [On representatives of subsets](https://doi.org/10.1112/jlms/s1-10.37.26) - Philip Hall, 1935, article, Journal of the London Mathematical Society. Proves that a family of finite sets has distinct representatives exactly when each k of the sets have at least k elements together, Hall's theorem of Chapter 12.
- **Tres observaciones sobre el álgebra lineal** - Garrett Birkhoff, 1946, article, Universidad Nacional de Tucumán, Revista, Serie A. In Spanish. Proves that each doubly stochastic matrix is a convex combination of permutation matrices, with Hall's theorem as the step.
- [The marriage problem](https://doi.org/10.2307/2372148) - Paul R. Halmos and Herbert E. Vaughan, 1950, article, American Journal of Mathematics. A two-page proof of Hall's theorem by induction, with one case for a set of k vertices that has exactly k neighbours. Tells the theorem as a problem of marriages.

### 4. The Schur-Horn theorem and Lidskii's theorem

[Read the chapter online](https://math3.tamnd.com/read/a17/schur-horn/).

Key ideas: unistochastic matrix, pinching, Lidskii's theorem.

- [Matrix Analysis](https://doi.org/10.1007/978-1-4612-0653-8) - Rajendra Bhatia, 1997, book, Springer. Chapter IV treats symmetric norms, Chapter V operator monotone functions, and Chapter IX a selection of matrix inequalities.
- [Inequalities: Theory of Majorization and Its Applications](https://doi.org/10.1007/978-0-387-68276-1) - Albert W. Marshall, Ingram Olkin and others, 2011, book, Springer. The standard reference on majorization. Chapters 1 to 3 treat the order, doubly stochastic matrices, Birkhoff's theorem and Schur-convex functions.
- [Matrix Analysis](https://doi.org/10.1017/CBO9781139020411) - Roger A. Horn and Charles R. Johnson, 2013, book, Cambridge University Press. Section 0.4 collects the facts on rank, among them the inequality of Sylvester for the rank of a product.
- **Über eine Klasse von Mittelbildungen mit Anwendungen auf die Determinantentheorie** - Issai Schur, 1923, article, Sitzungsberichte der Berliner Mathematischen Gesellschaft. Averages with doubly stochastic weights, applied to the diagonal and the eigenvalues of a Hermitian form. Record zbMATH 49.0054.01.
- [Doubly stochastic matrices and the diagonal of a rotation matrix](https://doi.org/10.2307/2372705) - Alfred Horn, 1954, article, American Journal of Mathematics. Which vectors are the diagonals of matrices with given eigenvalues.
- [An extremum property of sums of eigenvalues](https://doi.org/10.1090/S0002-9939-1955-0067842-9) - Helmut Wielandt, 1955, article, Proceedings of the American Mathematical Society. Writes the sum of the eigenvalues with any given indices as a maximum over chains of subspaces of a minimum over orthonormal lists, and gets Lidskii's inequalities from it.
- [The Lidskii-Mirsky-Wielandt theorem, additive and multiplicative versions](https://doi.org/10.1007/s002110050397) - Chi-Kwong Li and Roy Mathias, 1999, article, Numerische Mathematik. Treats the theorem of Lidskii, Mirsky and Wielandt in additive and multiplicative forms. Its short proof of Lidskii's theorem by a shift and the positive part is the first proof in Section 4.6 of A17.
- [The proper values of the sum and product of symmetric matrices](https://doi.org/10.6028/nbs.rpt.2248) - V. B. Lidskii, 1953, report (free), National Bureau of Standards. An English translation, by Curtis D. Benster and edited by Wallace Givens and George E. Forsythe, of the note of Lidskii in Doklady Akademii Nauk SSSR of 1950. It states the inequalities between the eigenvalues of A, B and A + B that are now called Lidskii's theorem. Crossref spells the name of the author as Likskii.

### 5. Unitarily invariant norms

[Read the chapter online](https://math3.tamnd.com/read/a17/invariant-norms/).

Key ideas: Fan's dominance theorem, von Neumann's trace inequality, Mirsky's theorem on singular values, compound matrix, Weyl's majorant theorem, dual gauge function.

- [Topics in Matrix Analysis](https://doi.org/10.1017/CBO9780511840371) - Roger A. Horn and Charles R. Johnson, 1991, book, Cambridge University Press. Section 6.4 gives the conditions on the Jordan structure under which a singular matrix has a square root.
- [Matrix Analysis](https://doi.org/10.1007/978-1-4612-0653-8) - Rajendra Bhatia, 1997, book, Springer. Chapter IV treats symmetric norms, Chapter V operator monotone functions, and Chapter IX a selection of matrix inequalities.
- [Inequalities between the two kinds of eigenvalues of a linear transformation](https://doi.org/10.1073/pnas.35.7.408) - Hermann Weyl, 1949, article (free), Proceedings of the National Academy of Sciences of the United States of America. Compares the products and the sums of the eigenvalues with those of the singular values.
- [On the Singular Values of a Product of Completely Continuous Operators](https://doi.org/10.1073/pnas.36.7.374) - Alfred Horn, 1950, article (free), Proceedings of the National Academy of Sciences of the United States of America. Proves the inequalities between the products of the k largest singular values of a product of two compact operators and those of the factors.
- [Maximum properties and inequalities for the eigenvalues of completely continuous operators](https://doi.org/10.1073/pnas.37.11.760) - Ky Fan, 1951, article (free), Proceedings of the National Academy of Sciences. Theorem 1 gives the sum of the k largest singular values as a maximum over pairs of orthonormal lists. Theorem 4 is the dominance theorem for symmetric gauge functions, and Theorem 5 the triangle inequality.
- [On the eigenvalues of a matrix with prescribed singular values](https://doi.org/10.1090/s0002-9939-1954-0061573-6) - Alfred Horn, 1954, article (free), Proceedings of the American Mathematical Society. Proves that the conditions of Weyl on the products are the only ones for the eigenvalues of a matrix with given singular values.
- [Some metric inequalities in the space of matrices](https://doi.org/10.1090/s0002-9939-1955-0067841-7) - Ky Fan and A. J. Hoffman, 1955, article (free), Proceedings of the American Mathematical Society. Theorem 1 finds a nearest and a farthest unitary matrix in each unitarily invariant norm, and Theorem 2 a nearest Hermitian matrix.
- **Some matrix-inequalities and metrization of matric-space** - John von Neumann, 1937, article, Tomsk University Review. Proves the trace inequality for singular values and shows that the unitarily invariant norms are the symmetric gauge functions of the singular values. Reprinted in his Collected Works, volume 4, Pergamon, 1962.
- [Symmetric gauge functions and unitarily invariant norms](https://doi.org/10.1093/qmath/11.1.50) - L. Mirsky, 1960, article, The Quarterly Journal of Mathematics. Describes the unitarily invariant norms by symmetric gauge functions of the singular values, and bounds the change of all the singular values together in any such norm.
- [On the Singular Values of a Product of Operators](https://doi.org/10.1137/0611018) - Rajendra Bhatia and Fuad Kittaneh, 1990, article, SIAM Journal on Matrix Analysis and Applications. Proves the arithmetic-geometric mean inequality for the singular values of a product of two compact operators. The abstract was read, not the paper.

### 6. Perturbation of eigenvalues and eigenvectors

[Read the chapter online](https://math3.tamnd.com/read/a17/spectral-perturbation/).

Key ideas: matching distance, Hoffman-Wielandt theorem, Sylvester equation, separation of two spectra.

- [Matrix Analysis](https://doi.org/10.1007/978-1-4612-0653-8) - Rajendra Bhatia, 1997, book, Springer. Chapter IV treats symmetric norms, Chapter V operator monotone functions, and Chapter IX a selection of matrix inequalities.
- [Sharpening the norm bound in the subspace perturbation theory](https://doi.org/10.1007/s11785-012-0245-7) - Sergio Albeverio and Alexander K. Motovilov, 2013, article (free), Complex Analysis and Operator Theory. Opened as arXiv version 3 of 5 September 2012; journal data from the Crossref record (online 2012, issue 2013). Theorem 3.2 and Remark 3.3 treat the Sylvester equation for self-adjoint operators with separated spectra; Remark 3.3 credits the constant pi/2 to Sz.-Nagy and Strausz and its sharpness to McEachin.
- [Spectral variation bounds in hyperbolic geometry](https://doi.org/10.1016/j.laa.2015.05.020) - Alexander Müller-Hermes and Oleg Szehr, 2015, article (free), Linear Algebra and its Applications. Opened as arXiv version 2 of 20 December 2015; journal data from the Crossref record. Section 2.1 recalls the Bauer-Fike bound in resolvent form, Elsner's inequality for det(zI - X), and the argument of Bhatia, Elsner, Krause and Phillips along the segment from A to B with the factor 2^(2-1/n).
- [A useful variant of the Davis-Kahan theorem for statisticians](https://doi.org/10.1093/biomet/asv008) - Yi Yu, Tengyao Wang and others, 2015, article (free), Biometrika. Opened as arXiv version 1; journal data from the Crossref record. Theorem 1 states the Davis-Kahan sin theta theorem for real symmetric matrices; Theorem 2 in Section 2 is a variant whose gap condition involves only the eigenvalues of the first matrix.
- [Perturbation theory of polynomials and linear operators](https://doi.org/10.1007/978-3-031-68711-2_3) - Adam Parusiński and Armin Rainer, 2025, chapter (free), Handbook of Geometry and Topology of Singularities VII. Survey, first posted on arXiv in 2023. Opened as arXiv version 3 of 22 October 2024; book data from the Crossref record. Section 1 gives the history from Rellich (1937); Theorem 2.1 is Rellich's theorem on analytic curves of Hermitian matrices, Example 2.7 a smooth curve of symmetric matrices whose unit eigenvectors cannot be chosen continuously, and Section 2.3 (Example 2.8) Rellich's example with two parameters.
- [Störungstheorie der Spektralzerlegung. I. Mitteilung: Analytische Störung der isolierten Punkteigenwerte eines beschränkten Operators](https://doi.org/10.1007/BF01571652) - Franz Rellich, 1937, article, Mathematische Annalen. In German. The first part of the series, which proves that an isolated eigenvalue of an analytic family of self-adjoint operators and its eigenvectors depend analytically on the parameter. The second part, on continuity of the spectral family, follows on pages 677-685 of the same volume.
- [The variation of the spectrum of a normal matrix](https://doi.org/10.1215/S0012-7094-53-02004-3) - Alan J. Hoffman and Helmut W. Wielandt, 1953, article, Duke Mathematical Journal. The inequality that the eigenvalues of two normal matrices can be paired so that the sum of the squared distances is at most the squared Frobenius norm of the difference.
- [Norms and exclusion theorems](https://doi.org/10.1007/BF01386217) - Friedrich L. Bauer and C. T. Fike, 1960, article, Numerische Mathematik. The bound kappa(V) times the norm of E for the eigenvalues of a perturbed diagonalizable matrix.
- [The rotation of eigenvectors by a perturbation. III](https://doi.org/10.1137/0707001) - Chandler Davis and W. M. Kahan, 1970, article, SIAM Journal on Numerical Analysis. Bounds for the angles between the invariant subspaces of a symmetric operator before and after a perturbation.
- [Perturbation of spectral subspaces and solution of linear operator equations](https://doi.org/10.1016/0024-3795(83)80007-x) - Rajendra Bhatia, Chandler Davis and others, 1983, article, Linear Algebra and its Applications. Not opened; the data come from the Crossref record. Proves that a constant that does not depend on the size bounds the matching distance of normal matrices by the operator norm of their difference, and treats the Sylvester equation AX - XB = Y.
- [An optimal bound for the spectral variation of two matrices](https://doi.org/10.1016/0024-3795(85)90236-8) - L. Elsner, 1985, article, Linear Algebra and its Applications. Not opened; the data come from the Crossref record and agree with reference 7 of Müller-Hermes and Szehr. Source of the inequality |det(zI - X)| <= ||X - Y|| (||X|| + ||Y||)^(n-1) and of the bound with exponent 1/n for the spectral variation.
- [Spectral variation of normal matrices](https://doi.org/10.1016/0024-3795(92)90047-e) - John A. Holbrook, 1992, article, Linear Algebra and its Applications. Not opened; the data come from the Crossref record and agree with reference 10 of Tang (2026). Gives a 3 x 3 example, found with a computer, of normal matrices whose matching distance is larger than the operator norm of their difference.
- [A truncated singular-value bound for spectral variation of normal matrices](https://arxiv.org/abs/2609.09177) - Qiyue Tang, 2026, preprint (free). Preprint, version 2 of 2 October 2026 (math.RA), opened on arXiv. Section 1 gives the history of the matching distance for normal matrices (Hoffman-Wielandt, Mirsky, Holbrook, Krause, Bhatia-Davis-McIntosh, the constant below 2.9038872828). Theorem 1.1 bounds the squared matching distance by the sum of the first floor((n+1)/2) squared singular values of A - B, so the constant is at most sqrt(2) for n = 3. Not refereed when this chapter was written.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Positive Definite Matrices](https://doi.org/10.1515/9781400827787) - Rajendra Bhatia, 2009, book, Princeton University Press. Treats positive maps, matrix means and the Riemannian geometry of the cone of positive definite matrices, the sequel to the author's Matrix Analysis.
- [Interlacing families I: Bipartite Ramanujan graphs of all degrees](https://doi.org/10.4007/annals.2015.182.1.7) - Adam W. Marcus, Daniel A. Spielman and others, 2015, article (free), Annals of Mathematics. Introduces the method of interlacing families of real-rooted polynomials and uses it to show that bipartite Ramanujan graphs of every degree exist.
- [Interlacing families II: Mixed characteristic polynomials and the Kadison-Singer problem](https://doi.org/10.4007/annals.2015.182.1.8) - Adam W. Marcus, Daniel A. Spielman and others, 2015, article (free), Annals of Mathematics. Solves the Kadison-Singer problem with bounds on the roots of mixed characteristic polynomials, an argument that uses only linear algebra and real-rooted polynomials.

## People

The people whose works this volume cites most, and the people chosen for it.

- **Ky Fan** - Volumes: [A17](../volumes/A17-matrix-analysis.md), [N12](../volumes/N12-spectral-theory.md), [C3](../volumes/C3-numerical-linear-algebra.md), [C5](../volumes/C5-data-analysis.md), [C17](../volumes/C17-convex-analysis.md), [C21](../volumes/C21-game-theory.md). Cited works: 6.
- **Rajendra Bhatia** - Volumes: [A17](../volumes/A17-matrix-analysis.md), [P8](../volumes/P8-high-dimensional-probability.md). Cited works: 4.
- **Alfred Horn** - Volumes: [A17](../volumes/A17-matrix-analysis.md), [G16](../volumes/G16-symplectic-geometry.md). Cited works: 3.
- **Adam W. Marcus** - Volumes: [A17](../volumes/A17-matrix-analysis.md), [D22](../volumes/D22-spectral-graph-theory.md). Cited works: 2.
- [Alan J. Hoffman](https://www.nasonline.org/directory-entry/alan-j-hoffman-bndohe/) - 1924 to 2021, Linear algebra, graph theory and optimization. Proved the Hoffman-Wielandt theorem on the spectra of normal matrices, gave eigenvalue bounds for graph colorings and partitions, and generalized the max-flow min-cut theorem. Volumes: [A2](../volumes/A2-advanced-linear-algebra.md), [A17](../volumes/A17-matrix-analysis.md), [D3](../volumes/D3-graph-theory.md), [C3](../volumes/C3-numerical-linear-algebra.md), [C5](../volumes/C5-data-analysis.md), [C7](../volumes/C7-combinatorial-optimization.md), [C17](../volumes/C17-convex-analysis.md). Cited works: 9.
- **Carl Pearcy** - Volumes: [A17](../volumes/A17-matrix-analysis.md). Cited works: 2.
- **Chandler Davis** - Volumes: [A17](../volumes/A17-matrix-analysis.md), [P8](../volumes/P8-high-dimensional-probability.md), [C3](../volumes/C3-numerical-linear-algebra.md), [C5](../volumes/C5-data-analysis.md). Cited works: 3.
- **Charles R. Johnson** - Volumes: [A1](../volumes/A1-linear-algebra.md), [A2](../volumes/A2-advanced-linear-algebra.md), [A17](../volumes/A17-matrix-analysis.md), [C3](../volumes/C3-numerical-linear-algebra.md), [C5](../volumes/C5-data-analysis.md), [C17](../volumes/C17-convex-analysis.md). Cited works: 3.
- **Daniel A. Spielman** - Volumes: [A17](../volumes/A17-matrix-analysis.md), [D5](../volumes/D5-coding-theory.md), [D22](../volumes/D22-spectral-graph-theory.md), [P8](../volumes/P8-high-dimensional-probability.md), [C4](../volumes/C4-optimization.md), [C17](../volumes/C17-convex-analysis.md). Cited works: 8.
- [Helmut Wielandt](https://mathshistory.st-andrews.ac.uk/Biographies/Wielandt/) - 1910 to 2001, Group theory and matrix theory. Proved the Sylow theorems by a group action, gave a new proof of the Perron-Frobenius theorem for irreducible matrices, and bounded with Hoffman the change of the spectrum of a normal matrix. Volumes: [A2](../volumes/A2-advanced-linear-algebra.md), [A3](../volumes/A3-groups.md), [A15](../volumes/A15-finite-group-theory.md), [A17](../volumes/A17-matrix-analysis.md), [N12](../volumes/N12-spectral-theory.md), [C3](../volumes/C3-numerical-linear-algebra.md). Cited works: 9.
- [Hermann Weyl](https://mathshistory.st-andrews.ac.uk/Biographies/Weyl/) - 1885 to 1955, Analysis, Lie groups and mathematical physics. Proved the law of the asymptotic distribution of eigenvalues, the equidistribution theorem and Weyl's lemma on harmonic functions, which the spectral, ergodic and elliptic volumes use. Volumes: [A2](../volumes/A2-advanced-linear-algebra.md), [A8](../volumes/A8-representations-of-finite-groups.md), [A9](../volumes/A9-lie-algebras.md), [A17](../volumes/A17-matrix-analysis.md), [A20](../volumes/A20-kac-moody-algebras.md), [N7](../volumes/N7-functional-analysis.md), [N8](../volumes/N8-fourier-analysis.md), [N9](../volumes/N9-partial-differential-equations.md) and 18 more. Cited works: 18.
- [Issai Schur](https://mathshistory.st-andrews.ac.uk/Biographies/Schur/) - 1875 to 1941, Group representations and matrix theory. Founded the theory of projective representations, gave character theory a new base with Schur's lemma, and proved that a unitary change of basis makes a matrix triangular. Volumes: [A2](../volumes/A2-advanced-linear-algebra.md), [A3](../volumes/A3-groups.md), [A6](../volumes/A6-modules.md), [A8](../volumes/A8-representations-of-finite-groups.md), [A10](../volumes/A10-homological-algebra.md), [A15](../volumes/A15-finite-group-theory.md), [A17](../volumes/A17-matrix-analysis.md), [N7](../volumes/N7-functional-analysis.md) and 11 more. Cited works: 14.

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [The Numerical Range Is a 2-Spectral Set](https://www.preprints.org/manuscript/202607.1919) - Shanmu Jin, 2026, report (free), Preprints.org. [doi](https://doi.org/10.20944/preprints202607.1919.v1). Preprint of July 27, 2026, with a version 4 of August 7, 2026. Claims the constant 2 in Crouzeix's inequality for every matrix and every polynomial. Not refereed. We read only the abstract.
- [A solution to Crouzeix's conjecture](https://arxiv.org/abs/2608.03841) - Emiel Lorist and Felix Schwenninger, 2026, report (free), arXiv. [doi](https://doi.org/10.48550/arXiv.2608.03841). Preprint of August 4, 2026, revised August 17, 2026. Claims that the numerical range is a 2-spectral set. Not refereed. We read only the abstract.
- [The Sharp Numerical-Range Spectral-Set Inequality](https://www.preprints.org/manuscript/202608.1661) - Qinyu Luo, 2026, report (free), Preprints.org. [doi](https://doi.org/10.20944/preprints202608.1661.v1). Preprint of August 25, 2026. Claims the constant 2 in Crouzeix's inequality for every matrix and every rational function with poles off the numerical range. Not refereed. We read only the abstract.
- [The complete Crouzeix theorem: optimal similarity and a common positive boundary representation](https://github.com/openai/math/blob/main/preprints/The-complete-Crouzeix-theorem-September-23-2026/paper.pdf) - OpenAI, 2026, report (free), OpenAI. Claims the constant 2 in Crouzeix's inequality for every bounded operator on a complex Hilbert space and every polynomial with matrix coefficients. Not refereed.
- [A truncated singular-value bound for spectral variation of normal matrices](https://arxiv.org/abs/2609.09177) - Qiyue Tang, 2026, preprint (free). Preprint, version 2 of 2 October 2026 (math.RA), opened on arXiv. Section 1 gives the history of the matching distance for normal matrices (Hoffman-Wielandt, Mirsky, Holbrook, Krause, Bhatia-Davis-McIntosh, the constant below 2.9038872828). Theorem 1.1 bounds the squared matching distance by the sum of the first floor((n+1)/2) squared singular values of A - B, so the constant is at most sqrt(2) for n = 3. Not refereed when this chapter was written.
- [Perturbation theory of polynomials and linear operators](https://doi.org/10.1007/978-3-031-68711-2_3) - Adam Parusiński and Armin Rainer, 2025, chapter (free), Handbook of Geometry and Topology of Singularities VII. Survey, first posted on arXiv in 2023. Opened as arXiv version 3 of 22 October 2024; book data from the Crossref record. Section 1 gives the history from Rellich (1937); Theorem 2.1 is Rellich's theorem on analytic curves of Hermitian matrices, Example 2.7 a smooth curve of symmetric matrices whose unit eigenvectors cannot be chosen continuously, and Section 2.3 (Example 2.8) Rellich's example with two parameters.

## Recent research in the plan

Interlacing families and the existence of bipartite Ramanujan graphs of every degree, and the proof of the Kadison-Singer conjecture (Marcus, Spielman and Srivastava, 2015); Huang's proof of the sensitivity conjecture (2019) by Cauchy interlacing; matrix concentration inequalities (Tropp, 2012) and their sharp forms by free probability (Bandeira, Boedihardjo and van Handel, 2023); multivariate trace inequalities for quantum information.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/LinearAlgebra/Matrix` (`PosDef.lean`, `Hermitian.lean`), `Mathlib/Analysis/Matrix` (`Spectrum.lean`, `PosDef.lean`, `Order.lean`, `Normed.lean`, `HermitianFunctionalCalculus.lean`), `Mathlib/Analysis/CStarAlgebra`.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `90b7cc1`, 1 January 2027, release v0.1.98. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
