# N5 Complex Analysis

This page in Vietnamese: [Tiếng Việt](../vi/volumes/N5-complex-analysis.md).

[Awesome Math 3.0](../README.md) / [Analysis](../shelves/N-analysis.md) / N5

Undergraduate, year 2. Status: released. Size: 450 pages.

## Read it

- [Read online](https://math3.tamnd.com/read/n5/) - The handbook volume on the website, chapter by chapter.
- [PDF](https://github.com/tamnd/math3-handbook/releases/latest/download/N5-complex-analysis.pdf) - The handbook volume as one PDF, from the latest release.
- [EPUB](https://github.com/tamnd/math3-handbook/releases/latest/download/N5-complex-analysis.epub) - The handbook volume as an e-book, from the latest release.
- [PDF in Vietnamese](https://github.com/tamnd/math3-handbook/releases/latest/download/N5-complex-analysis-vi.pdf) - The Vietnamese edition as one PDF.
- [EPUB in Vietnamese](https://github.com/tamnd/math3-handbook/releases/latest/download/N5-complex-analysis-vi.epub) - The Vietnamese edition as an e-book.

## Before and after

Read first: [N2 Multivariable Calculus](../volumes/N2-multivariable-calculus.md), [N3 Real Analysis](../volumes/N3-real-analysis.md).

Read next: [F12 History of Mathematics](../volumes/F12-history-of-mathematics.md), [N8 Fourier Analysis](../volumes/N8-fourier-analysis.md), [N15 Several Complex Variables](../volumes/N15-several-complex-variables.md), [G6 Riemann Surfaces](../volumes/G6-riemann-surfaces.md), [T2 Algebraic Number Theory](../volumes/T2-algebraic-number-theory.md), [T3 Analytic Number Theory](../volumes/T3-analytic-number-theory.md), [T4 Elliptic Curves](../volumes/T4-elliptic-curves.md), [P9 Random Matrices](../volumes/P9-random-matrices.md), [P10 Percolation and Lattice Models](../volumes/P10-percolation-and-lattice-models.md).

## Why read it

A function with one complex derivative has all of them, and its values on a circle fix its values inside. From this rigidity come the residue method that computes real integrals that resist every trick of N1, the conformal maps of physics and engineering, and the tools of analytic number theory.

**Milestone.** The Riemann mapping theorem: each simply connected open subset of the plane other than the plane itself is conformally equivalent to the unit disc.

## Start here

The books that most chapters of this volume cite.

- **Complex Analysis: An Introduction to the Theory of Analytic Functions of One Complex Variable** - Lars V. Ahlfors, 1979, book, McGraw-Hill.
- **Complex Analysis** - Elias M. Stein and Rami Shakarchi, 2003, book, Princeton University Press.
- **Visual Complex Analysis** - Tristan Needham, 2023, book, Oxford University Press.
- [Introductio in analysin infinitorum, tomus primus](https://scholarlycommons.pacific.edu/euler-works/101/) - Leonhard Euler, 1748, book (free), Marcum-Michaelem Bousquet. In Latin. Enestroem number E101. Chapter 16, De partitione numerorum, counts the partitions of a number with infinite products and proves that the partitions into odd parts and into distinct parts are equal in number. An English translation by John Blanton is Introduction to Analysis of the Infinite (Springer, 1988).

## Chapters

### 1. Complex numbers and holomorphic functions

[Read the chapter online](https://math3.tamnd.com/read/n5/holomorphic/).

Key ideas: field of complex numbers, complex conjugation, modulus of a complex number, argument of a complex number, principal argument, region, extended complex plane, Riemann sphere and 8 more.

- **Essai sur une manière de représenter les quantités imaginaires dans les constructions géométriques** - Jean-Robert Argand, 1806, book (free), Paris. In French. Published without the name of the author. Represents imaginary quantities by directed segments of the plane, with addition of segments and multiplication by adding angles and multiplying lengths.
- **Complex Analysis: An Introduction to the Theory of Analytic Functions of One Complex Variable** - Lars V. Ahlfors, 1979, book, McGraw-Hill.
- **Complex Analysis** - Elias M. Stein and Rami Shakarchi, 2003, book, Princeton University Press.
- **Visual Complex Analysis** - Tristan Needham, 2023, book, Oxford University Press.
- **Om Directionens analytiske Betegning, et Forsøg anvendt fornemmelig til plane og sphæriske Polygoners Opløsning** - Caspar Wessel, 1799, article (free), Nye Samling af det Kongelige Danske Videnskabernes Selskabs Skrifter. In Danish. Read to the Royal Danish Academy in 1797. The first geometric description of the complex numbers, as directed segments that are multiplied by multiplying lengths and adding angles. It stayed unknown outside Denmark until a French translation of 1897.
- **Anzeige: Theoria residuorum biquadraticorum, commentatio secunda** - Carl Friedrich Gauss, 1831, article (free), Göttingische gelehrte Anzeigen. In German. Gauss's own announcement of his second memoir on biquadratic residues, dated 23 April 1831. It explains the numbers a + bi as points of the plane and gives them the name complex numbers. Reprinted in his Werke, volume 2, pages 169 to 178.
- **Über die Composition der quadratischen Formen von beliebig vielen Variabeln** - Adolf Hurwitz, 1898, article (free), Nachrichten von der Gesellschaft der Wissenschaften zu Göttingen, Mathematisch-Physikalische Klasse. In German. Proves that a product of two sums of n squares is a sum of n squares by a bilinear formula only for n = 1, 2, 4 and 8.
- **Über die Cauchy-Riemannschen Differentialgleichungen** - Herman Looman, 1923, article (free), Nachrichten von der Gesellschaft der Wissenschaften zu Göttingen, Mathematisch-Physikalische Klasse. In German. States that a continuous function whose partial derivatives exist everywhere and satisfy the Cauchy-Riemann equations is holomorphic, and gives the function exp(-z^-4) to show that continuity is needed.
- [Grundlagen für eine allgemeine Theorie der Functionen einer veränderlichen complexen Grösse](https://www.emis.de/classics/Riemann/) - Bernhard Riemann, 1851, thesis (free), University of Göttingen. In German. Riemann's doctoral dissertation on functions of a complex variable. It proves Green's theorem in the plane, by integration along lines parallel to an axis, and uses it for functions of a complex variable. Reprinted in his Gesammelte mathematische Werke, pages 3 to 48.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 2. Power series and the complex exponential

[Read the chapter online](https://math3.tamnd.com/read/n5/complex-power-series/).

Key ideas: disc of convergence, complex exponential function, complex sine and cosine, branch of the logarithm, principal logarithm, complex power, principal square root, analytic function of a complex variable.

- [Introductio in analysin infinitorum, tomus primus](https://scholarlycommons.pacific.edu/euler-works/101/) - Leonhard Euler, 1748, book (free), Marcum-Michaelem Bousquet. In Latin. Enestroem number E101. Chapter 16, De partitione numerorum, counts the partitions of a number with infinite products and proves that the partitions into odd parts and into distinct parts are equal in number. An English translation by John Blanton is Introduction to Analysis of the Infinite (Springer, 1988).
- **Cours d'analyse de l'École royale polytechnique. Première partie: Analyse algébrique** - Augustin-Louis Cauchy, 1821, book (free), Debure. In French. Defines a limit in words, as a value that the successive values of a variable approach as close as one wants, and uses inequalities in its proofs. An English translation by Robert E. Bradley and C. Edward Sandifer appeared with Springer in 2009.
- [Darstellung und Begründung einiger neuerer Ergebnisse der Funktionentheorie](https://doi.org/10.1007/978-3-642-71438-2) - Edmund Landau, 1929, book, Julius Springer, Berlin. In German. Chapter 4 treats power series on the circle of convergence. The link is the reprint of 1986.
- **Complex Analysis: An Introduction to the Theory of Analytic Functions of One Complex Variable** - Lars V. Ahlfors, 1979, book, McGraw-Hill.
- **Complex Analysis** - Elias M. Stein and Rami Shakarchi, 2003, book, Princeton University Press.
- [Essai sur l'étude des fonctions données par leur développement de Taylor](http://www.numdam.org/item/JMPA_1892_4_8__101_0/) - Jacques Hadamard, 1892, article (free), Journal de Mathématiques Pures et Appliquées (4e série). In French. Hadamard's thesis, with the formula for the radius of convergence.
- [Untersuchungen über die Reihe: 1 + (m/1)x + (m(m-1)/(1.2))x^2 + (m(m-1)(m-2)/(1.2.3))x^3 + u.s.w.](https://doi.org/10.1515/crll.1826.1.311) - Niels Henrik Abel, 1826, article, Journal für die reine und angewandte Mathematik. In German. Proves the binomial series with full care for convergence, and Abel's theorem.

### 3. Integrals along curves and Cauchy's theorem

[Read the chapter online](https://math3.tamnd.com/read/n5/cauchy-theorem/).

Key ideas: contour integral, length estimate, primitive of a complex function, Goursat's theorem, Cauchy's theorem, index of a closed curve, homotopy of closed curves, simply connected region.

- [Mémoire sur les intégrales définies, prises entre des limites imaginaires](https://archive.org/details/mmoiresurlesin00cauc) - Augustin-Louis Cauchy, 1825, book (free), De Bure frères. In French. Defines the integral between two complex limits and shows that it does not depend on the path.
- **Complex Analysis: An Introduction to the Theory of Analytic Functions of One Complex Variable** - Lars V. Ahlfors, 1979, book, McGraw-Hill.
- **Complex Analysis** - Elias M. Stein and Rami Shakarchi, 2003, book, Princeton University Press.
- **Visual Complex Analysis** - Tristan Needham, 2023, book, Oxford University Press.
- [Sur les intégrales qui s'étendent à tous les points d'une courbe fermée](https://fr.wikisource.org/wiki/Comptes_rendus_de_l%E2%80%99Acad%C3%A9mie_des_sciences/Tome_23,_1846/Table_des_mati%C3%A8res) - Augustin-Louis Cauchy, 1846, article (free), Comptes Rendus Hebdomadaires des Séances de l'Académie des Sciences. In French. States Green's theorem in the plane without proof and uses it to prove Cauchy's theorem on the integral of a complex function around a closed curve. Reprinted in the Oeuvres, first series, volume 10, pages 70 to 74.
- [Sur la définition générale des fonctions analytiques, d'après Cauchy](https://doi.org/10.1090/S0002-9947-1900-1500519-7) - Édouard Goursat, 1900, article (free), Transactions of the American Mathematical Society. In French. Proves Cauchy's theorem with no condition on the derivative.
- [Ueber den Goursat'schen Beweis des Cauchy'schen Integralsatzes](https://doi.org/10.1090/S0002-9947-1901-1500576-9) - Alfred Pringsheim, 1901, article (free), Transactions of the American Mathematical Society. In German. Gives Goursat's proof with triangles.
- [A brief proof of Cauchy's integral theorem](https://doi.org/10.2307/2038614) - John D. Dixon, 1971, article, Proceedings of the American Mathematical Society. A proof of the general Cauchy theorem from the formula for discs and Liouville's theorem.
- [The exponentially convergent trapezoidal rule](https://doi.org/10.1137/130932132) - Lloyd N. Trefethen and J. A. C. Weideman, 2014, article, SIAM Review. The fast convergence of the trapezoidal rule for smooth periodic functions.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 4. Cauchy's integral formula and its consequences

[Read the chapter online](https://math3.tamnd.com/read/n5/integral-formula/).

Key ideas: Cauchy's integral formula, Cauchy's estimates, Liouville's theorem, Liouville's proof of the fundamental theorem, Morera's theorem, locally uniform convergence, order of a zero, identity theorem and 1 more.

- **Complex Analysis: An Introduction to the Theory of Analytic Functions of One Complex Variable** - Lars V. Ahlfors, 1979, book, McGraw-Hill.
- **Complex Analysis** - Elias M. Stein and Rami Shakarchi, 2003, book, Princeton University Press.
- [Leçons sur les fonctions doublement périodiques faites en 1847 par M. J. Liouville](https://doi.org/10.1515/crll.1880.88.277) - Carl Wilhelm Borchardt, 1880, article (free), Journal für die reine und angewandte Mathematik. In French. Borchardt's notes of the private lessons that Liouville gave him and Joachimsthal in Paris in 1847. Liouville proves there that a doubly periodic function without poles is constant, the source of the name of Liouville's theorem.
- **Zur Functionenlehre** - Karl Weierstrass, 1880, article (free), Monatsberichte der Königlich Preussischen Akademie der Wissenschaften zu Berlin. In German. Uniform convergence of series of analytic functions, with the theorem that a uniformly convergent series of analytic functions is analytic and can be differentiated term by term. Reprinted in his Mathematische Werke, volume 2.
- **Un teorema fondamentale nella teorica delle funzioni di una variabile complessa** - Giacinto Morera, 1886, article (free), Rendiconti del Reale Istituto Lombardo di Scienze e Lettere, serie 2. In Italian. The converse of Cauchy's theorem. A continuous function whose integrals along closed curves vanish is holomorphic.
- [Numerical differentiation of analytic functions](https://doi.org/10.1137/0704019) - J. N. Lyness and C. B. Moler, 1967, article, SIAM Journal on Numerical Analysis. Derivatives of an analytic function from its values on a circle by the trapezoid rule, with the error analysis and the choice of the radius.
- [A brief proof of Cauchy's integral theorem](https://doi.org/10.2307/2038614) - John D. Dixon, 1971, article, Proceedings of the American Mathematical Society. A proof of the general Cauchy theorem from the formula for discs and Liouville's theorem.
- [The exponentially convergent trapezoidal rule](https://doi.org/10.1137/130932132) - Lloyd N. Trefethen and J. A. C. Weideman, 2014, article, SIAM Review. The fast convergence of the trapezoidal rule for smooth periodic functions.
- **Sur la mécanique céleste et sur un nouveau calcul appelé calcul des limites** - Augustin-Louis Cauchy, 1831, report (free), Académie des sciences de Turin. In French. The memoir that Cauchy presented to the Academy of Turin on 11 October 1831; an extract was printed in Turin the same year. It gives the integral formula and the expansion of a function in a power series from it.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 5. Laurent series and isolated singularities

[Read the chapter online](https://math3.tamnd.com/read/n5/laurent/).

Key ideas: Laurent series, annulus, isolated singularity, removable singularity, pole, essential singularity, principal part, order of a pole and 2 more.

- **Teorica delle funzioni di variabili complesse, Volume I** - Felice Casorati, 1868, book, Tipografia dei fratelli Fusi, Pavia. In Italian. It contains the theorem of Casorati and Weierstrass on the values near an essential singularity.
- **Complex Analysis: An Introduction to the Theory of Analytic Functions of One Complex Variable** - Lars V. Ahlfors, 1979, book, McGraw-Hill.
- **Complex Analysis** - Elias M. Stein and Rami Shakarchi, 2003, book, Princeton University Press.
- **Extension du théorème de M. Cauchy relatif à la convergence du développement d'une fonction suivant les puissances ascendantes de la variable** - Pierre Alphonse Laurent, 1843, article, Comptes rendus hebdomadaires des séances de l'Académie des sciences. In French. The note that announces Laurent's theorem. Cauchy's report on it is in the same volume.
- **Sur une propriété des fonctions entières** - Émile Picard, 1879, article, Comptes rendus hebdomadaires des séances de l'Académie des sciences. In French. The little theorem on the values omitted by an entire function. The great theorem followed in volume 89, pages 745 to 747.
- [Darstellung einer analytischen Function einer complexen Veränderlichen, deren absoluter Betrag zwischen zwei gegebenen Grenzen liegt](https://doi.org/10.1017/CBO9781139567787.003) - Karl Weierstrass, 1894, chapter, Mathematische Werke, Band 1. In German. Written in Münster in 1841 and printed in 1894. It proves the expansion in an annulus before Laurent. The DOI is the Cambridge reprint of 2013.
- [Grundlagen für eine allgemeine Theorie der Functionen einer veränderlichen complexen Grösse](https://www.emis.de/classics/Riemann/) - Bernhard Riemann, 1851, thesis (free), University of Göttingen. In German. Riemann's doctoral dissertation on functions of a complex variable. It proves Green's theorem in the plane, by integration along lines parallel to an axis, and uses it for functions of a complex variable. Reprinted in his Gesammelte mathematische Werke, pages 3 to 48.

### 6. The residue theorem and real integrals

[Read the chapter online](https://math3.tamnd.com/read/n5/residues/).

Key ideas: residue, residue theorem, Cauchy principal value, Jordan's lemma, indented contour, keyhole contour.

- [Exercices de mathématiques, Volume 1](https://books.google.com/books?id=HBMOAAAAQAAJ) - Augustin-Louis Cauchy, 1826, book (free), De Bure frères. In French. The memoir "Sur un nouveau genre de calcul analogue au calcul infinitésimal" introduces residues, and the next one uses them to sum series.
- [Cours d'analyse de l'École polytechnique, Tome II: Calcul intégral](https://books.google.com/books?id=G2ZKAAAAMAAJ) - Camille Jordan, 1894, book (free), Gauthier-Villars et fils. In French. The part on complex integrals bounds the integral over a large half circle, the bound now named Jordan's lemma.
- **Complex Analysis: An Introduction to the Theory of Analytic Functions of One Complex Variable** - Lars V. Ahlfors, 1979, book, McGraw-Hill.
- **The Cauchy Method of Residues: Theory and Applications** - Dragoslav S. Mitrinović and Jovan D. Kečkić, 1984, book, D. Reidel. Collects the uses of residues for real integrals, sums of series and special functions, published from 1814 to 1982.
- **Complex Analysis** - Elias M. Stein and Rami Shakarchi, 2003, book, Princeton University Press.
- **Visual Complex Analysis** - Tristan Needham, 2023, book, Oxford University Press.
- [De summis serierum reciprocarum](https://scholarlycommons.pacific.edu/euler-works/41/) - Leonhard Euler, 1740, article (free), Commentarii academiae scientiarum Petropolitanae. Enestroem number E41, presented in 1735. Euler finds the sum of the reciprocal squares, pi squared over 6, and the sums of the other even powers.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 7. The argument principle and Rouché's theorem

[Read the chapter online](https://math3.tamnd.com/read/n5/argument-principle/).

Key ideas: logarithmic derivative, argument principle, Rouché's theorem, open mapping theorem for holomorphic functions, univalent function, Hurwitz's theorem on zeros.

- **Complex Analysis: An Introduction to the Theory of Analytic Functions of One Complex Variable** - Lars V. Ahlfors, 1979, book, McGraw-Hill.
- **Complex Analysis** - Elias M. Stein and Rami Shakarchi, 2003, book, Princeton University Press.
- **Mémoire sur la série de Lagrange** - Eugène Rouché, 1862, article (free), Journal de l'École Impériale Polytechnique. In French. A memoir on the series of Lagrange for the root of an equation. On page 217 it proves that two functions with |g| < |f| on a closed curve have the same number of zeros inside, the result now called the theorem of Rouché.
- [Ueber die Nullstellen der Bessel'schen Function](https://doi.org/10.1007/BF01443855) - Adolf Hurwitz, 1889, article (free), Mathematische Annalen. In German. Studies the real and complex zeros of the Bessel functions. On the way it proves that the zeros of a uniform limit of holomorphic functions are the limits of the zeros of the functions, the theorem now named after Hurwitz.
- [Ueber die Bedingungen, unter welchen eine Gleichung nur Wurzeln mit negativen reellen Theilen besitzt](https://doi.org/10.1007/BF01446812) - Adolf Hurwitz, 1895, article (free), Mathematische Annalen. In German. Gives the conditions on the coefficients of a real polynomial under which all its roots have negative real parts, by the signs of a sequence of determinants. The question came from the engineer Aurel Stodola and the regulation of turbines.
- [A numerical method for locating the zeros of an analytic function](https://doi.org/10.1090/S0025-5718-1967-0228165-4) - L. M. Delves and J. N. Lyness, 1967, article (free), Mathematics of Computation. Computes the number of zeros of an analytic function in a disc and their power sums by numerical integration of z^p f'(z)/f(z) along the circle, and then the zeros as the roots of a polynomial. Large discs are cut into smaller ones until each holds few zeros.
- **Über eine Eigenschaft der Exponentialreihe** - Gábor Szegő, 1924, article, Sitzungsberichte der Berliner Mathematischen Gesellschaft. In German. Proves that the zeros of the partial sums of the exponential series, divided by the degree n, tend to the curve |z exp(1 - z)| = 1 with |z| at most 1, and that each point of that curve is such a limit.
- [Regeneration theory](https://doi.org/10.1002/j.1538-7305.1932.tb02344.x) - Harry Nyquist, 1932, article, Bell System Technical Journal. The stability criterion for amplifiers with feedback. The closed loop is stable when the image of the imaginary axis under the open-loop gain does not wind around the point 1, a use of the argument principle.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 8. Harmonic functions and the Dirichlet problem in the disc

[Read the chapter online](https://math3.tamnd.com/read/n5/harmonic/).

Key ideas: harmonic conjugate, mean value property, Dirichlet problem, Poisson kernel, Poisson integral, Harnack's inequality, Schwarz reflection principle, complex potential.

- [Die Grundlagen der Theorie des logarithmischen Potentiales und der eindeutigen Potentialfunktion in der Ebene](https://archive.org/details/grundlagentheo00harnrich) - Axel Harnack, 1887, book (free), B. G. Teubner, Leipzig. In German. The inequality and the principle for positive harmonic functions.
- [Harmonic Function Theory](https://www.axler.net/HFT.pdf) - Sheldon Axler, Paul Bourdon and others, 2001, book (free), Springer. [doi](https://doi.org/10.1007/978-1-4757-8137-3). A readable book on harmonic functions in R^n. Chapter 1 proves the mean value property and the maximum principle.
- **Complex Analysis: An Introduction to the Theory of Analytic Functions of One Complex Variable** - Lars V. Ahlfors, 1979, book, McGraw-Hill.
- [Über das Dirichlet'sche Princip](https://eudml.org/doc/144660) - David Hilbert, 1900, article (free), Jahresbericht der Deutschen Mathematiker-Vereinigung. In German. A first proof that the minimum in Dirichlet's principle exists.
- [Eine neue Behandlung der ersten Randwertaufgabe für Δu = 0](https://eudml.org/doc/167745) - Oskar Perron, 1923, article (free), Mathematische Zeitschrift. [doi](https://doi.org/10.1007/BF01192395). In German. The method of subharmonic functions for the Dirichlet problem.
- **Über die Integration der partiellen Differentialgleichung ∂²u/∂x² + ∂²u/∂y² = 0 unter vorgeschriebenen Grenz- und Unstetigkeitsbedingungen** - Hermann Amandus Schwarz, 1870, article, Monatsberichte der Königlichen Preußischen Akademie der Wissenschaften zu Berlin. In German. The alternating method for the Dirichlet problem on unions of regions. Reprinted in the Gesammelte mathematische Abhandlungen, volume 2.
- [Grundlagen für eine allgemeine Theorie der Functionen einer veränderlichen complexen Grösse](https://www.emis.de/classics/Riemann/) - Bernhard Riemann, 1851, thesis (free), University of Göttingen. In German. Riemann's doctoral dissertation on functions of a complex variable. It proves Green's theorem in the plane, by integration along lines parallel to an axis, and uses it for functions of a complex variable. Reprinted in his Gesammelte mathematische Werke, pages 3 to 48.

### 9. Conformal maps and Möbius transformations

[Read the chapter online](https://math3.tamnd.com/read/n5/conformal/).

Key ideas: conformal map, conformally equivalent, Möbius transformation, cross-ratio, symmetric points with respect to a circle, Cayley transform, automorphism of the disc, Schwarz lemma and 4 more.

- **Complex Analysis: An Introduction to the Theory of Analytic Functions of One Complex Variable** - Lars V. Ahlfors, 1979, book, McGraw-Hill.
- **Schwarz-Christoffel Mapping** - Tobin A. Driscoll and Lloyd N. Trefethen, 2002, book, Cambridge University Press. The theory, the numerical methods and the applications of the Schwarz-Christoffel formula.
- **Complex Analysis** - Elias M. Stein and Rami Shakarchi, 2003, book, Princeton University Press.
- **Visual Complex Analysis** - Tristan Needham, 2023, book, Oxford University Press.
- [Die Theorie der Kreisverwandtschaft in rein geometrischer Darstellung](https://digital.slub-dresden.de/en/workview/dlf/15875/1) - August Ferdinand Möbius, 1855, article (free), Abhandlungen der mathematisch-physischen Classe der Königlich Sächsischen Gesellschaft der Wissenschaften zu Leipzig. In German. The theory of the circle relation in purely geometric form. It studies the maps that send circles to circles and the invariance of the cross-ratio.
- [Sul problema delle temperature stazionarie e la rappresentazione di una data superficie](https://doi.org/10.1007/BF02419161) - Elwin Bruno Christoffel, 1867, article, Annali di Matematica Pura ed Applicata, Serie II. In Italian. It gives the integral that maps a half plane onto the inside of a polygon.
- [Ueber einige Abbildungsaufgaben](https://doi.org/10.1515/crll.1869.70.105) - Hermann Amandus Schwarz, 1869, article, Journal für die reine und angewandte Mathematik. In German. On some problems of conformal mapping. It finds the maps of a half plane onto polygons, independently of Christoffel.
- [Untersuchungen über die konformen Abbildungen von festen und veränderlichen Gebieten](https://doi.org/10.1007/BF01456892) - Constantin Carathéodory, 1912, article, Mathematische Annalen. In German. Studies on the conformal maps of fixed and variable regions. It states the lemma of Schwarz in its general form.
- [Über die Beschränkungen analytischer Funktionen, welche durch vorgegebene Funktionswerte bewirkt werden](https://doi.org/10.1007/BF01456817) - Georg Pick, 1916, article, Mathematische Annalen. In German. It states the invariant form of Schwarz's lemma, now the Schwarz-Pick lemma.
- [Grundlagen für eine allgemeine Theorie der Functionen einer veränderlichen complexen Grösse](https://www.emis.de/classics/Riemann/) - Bernhard Riemann, 1851, thesis (free), University of Göttingen. In German. Riemann's doctoral dissertation on functions of a complex variable. It proves Green's theorem in the plane, by integration along lines parallel to an axis, and uses it for functions of a complex variable. Reprinted in his Gesammelte mathematische Werke, pages 3 to 48.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 10. Normal families and the Riemann mapping theorem

[Read the chapter online](https://math3.tamnd.com/read/n5/riemann-mapping/).

Key ideas: locally bounded family, normal family, Montel's theorem, Riemann mapping theorem, Koebe function, Koebe quarter theorem.

- **Complex Analysis: An Introduction to the Theory of Analytic Functions of One Complex Variable** - Lars V. Ahlfors, 1979, book, McGraw-Hill.
- **Complex Analysis** - Elias M. Stein and Rami Shakarchi, 2003, book, Princeton University Press.
- [On the existence of the Green's function for the most general simply connected plane region](https://doi.org/10.1090/S0002-9947-1900-1500539-2) - William Fogg Osgood, 1900, article (free), Transactions of the American Mathematical Society. Osgood proves, with methods of Poincaré, that every simply connected plane region with at least two boundary points has a Green's function. From this he gets the first complete proof of the Riemann mapping theorem. A correction followed in volume 2 (1901), pages 484 to 485.
- [Über die Uniformisierung beliebiger analytischer Kurven](http://resolver.sub.uni-goettingen.de/purl?GDZPPN002501198) - Paul Koebe, 1907, article (free), Nachrichten von der Gesellschaft der Wissenschaften zu Göttingen, Mathematisch-Physikalische Klasse. In German. The first of the notes of Koebe on uniformization. Koebe and Poincaré gave the first proofs of the uniformization theorem in 1907.
- [Sur les suites infinies de fonctions](https://doi.org/10.24033/asens.580) - Paul Montel, 1907, article (free), Annales scientifiques de l'École Normale Supérieure. In French. The doctoral thesis of Montel. It proves that a sequence of holomorphic functions bounded on compact sets has a subsequence that converges uniformly on compact sets. The name normal family came later, in a note of Montel from 1911.
- **Über die Koeffizienten derjenigen Potenzreihen, welche eine schlichte Abbildung des Einheitskreises vermitteln** - Ludwig Bieberbach, 1916, article (free), Sitzungsberichte der Königlich Preußischen Akademie der Wissenschaften zu Berlin. In German. Proves that the second coefficient of a normalized univalent map of the disc has modulus at most 2, deduces the constant 1/4 in the covering theorem of Koebe, and asks whether the n-th coefficient has modulus at most n.
- **Über eine neue Methode der konformen Abbildung und Uniformisierung** - Paul Koebe, 1912, article, Nachrichten von der Gesellschaft der Wissenschaften zu Göttingen, Mathematisch-Physikalische Klasse. In German. A short note in which Koebe describes an iterative method of conformal mapping, a chain of explicit maps whose limit is the wanted map. He works it out in full in his long paper in Acta Mathematica 40 (1916).
- [Über die gegenseitige Beziehung der Ränder bei der konformen Abbildung des Inneren einer Jordanschen Kurve auf einen Kreis](https://doi.org/10.1007/BF01456720) - Constantin Carathéodory, 1913, article, Mathematische Annalen. In German. Carathéodory proves that the Riemann map of the inside of a Jordan curve onto the disc extends to a homeomorphism of the closures.
- [Über die Fundamentalabbildung schlichter Gebiete](https://acta.bolyai.hu/) - Tibor Radó, 1923, article, Acta Scientiarum Mathematicarum (Szeged). In German. Radó publishes, with their permission, the proof of the Riemann mapping theorem by Fejér and Riesz. The proof takes the map with the largest derivative at a point among injective maps into the disc.
- [A proof of the Bieberbach conjecture](https://doi.org/10.1007/BF02392821) - Louis de Branges, 1985, article, Acta Mathematica. Proves that the n-th coefficient of a normalized univalent map of the disc has modulus at most n.
- [The convergence of circle packings to the Riemann mapping](https://doi.org/10.4310/jdg/1214441375) - Burt Rodin and Dennis Sullivan, 1987, article, Journal of Differential Geometry. Rodin and Sullivan prove a conjecture of Thurston. Maps between hexagonal circle packings of a region and of the disc converge to the Riemann map as the circles get smaller.
- [On the history of the Riemann mapping theorem](https://circolomatematico.unipa.it/) - Jeremy Gray, 1994, article, Rendiconti del Circolo Matematico di Palermo, Serie II, Supplemento. A history of the Riemann mapping theorem from the dissertation of Riemann to the proofs of Osgood, Koebe, Carathéodory, Fejér and Riesz.
- [Grundlagen für eine allgemeine Theorie der Functionen einer veränderlichen complexen Grösse](https://www.emis.de/classics/Riemann/) - Bernhard Riemann, 1851, thesis (free), University of Göttingen. In German. Riemann's doctoral dissertation on functions of a complex variable. It proves Green's theorem in the plane, by integration along lines parallel to an axis, and uses it for functions of a complex variable. Reprinted in his Gesammelte mathematische Werke, pages 3 to 48.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 11. Entire functions and Weierstrass products

[Read the chapter online](https://math3.tamnd.com/read/n5/entire/).

Key ideas: infinite product, elementary factor, Weierstrass factorization theorem, Mittag-Leffler theorem, Jensen's formula, order of an entire function, exponent of convergence, Hadamard factorization theorem and 1 more.

- [Introductio in analysin infinitorum, tomus primus](https://scholarlycommons.pacific.edu/euler-works/101/) - Leonhard Euler, 1748, book (free), Marcum-Michaelem Bousquet. In Latin. Enestroem number E101. Chapter 16, De partitione numerorum, counts the partitions of a number with infinite products and proves that the partitions into odd parts and into distinct parts are equal in number. An English translation by John Blanton is Introduction to Analysis of the Infinite (Springer, 1988).
- **The Theory of Functions** - Edward Charles Titchmarsh, 1939, book, Oxford University Press. The Borel-Carathéodory theorem and the theory of entire functions of finite order, with Hadamard's theorem.
- **Complex Analysis: An Introduction to the Theory of Analytic Functions of One Complex Variable** - Lars V. Ahlfors, 1979, book, McGraw-Hill.
- **Complex Analysis** - Elias M. Stein and Rami Shakarchi, 2003, book, Princeton University Press.
- [Étude sur les propriétés des fonctions entières et en particulier d'une fonction considérée par Riemann](https://www.numdam.org/item/JMPA_1893_4_9__171_0/) - Jacques Hadamard, 1893, article (free), Journal de Mathématiques Pures et Appliquées (4e série). In French. The factorization of entire functions of finite order, applied to the zeta function.
- **Zur Theorie der eindeutigen analytischen Functionen** - Karl Weierstrass, 1876, article, Mathematische Abhandlungen der Königlichen Akademie der Wissenschaften zu Berlin. In German. Printed in 1877; reprinted in the Mathematische Werke, volume 2, pages 77-124. The product theorem for entire functions with given zeros.
- [Sur la représentation analytique des fonctions monogènes uniformes d'une variable indépendante](https://doi.org/10.1007/BF02418410) - Gösta Mittag-Leffler, 1884, article, Acta Mathematica. In French. The general form of the theorem on functions with given poles and principal parts.
- [Sur un nouvel et important théorème de la théorie des fonctions](https://doi.org/10.1007/BF02417878) - Johan Ludwig William Valdemar Jensen, 1899, article, Acta Mathematica. In French. The formula that links the mean of log |f| on a circle with the zeros inside.
- **Eine Erweiterung des Satzes von Vitali über Folgen analytischer Funktionen** - Wilhelm Blaschke, 1915, article, Berichte über die Verhandlungen der Königlich Sächsischen Gesellschaft der Wissenschaften zu Leipzig, Mathematisch-Physische Klasse. In German. The infinite products with given zeros in the disc and the condition on the sum of 1 - |a_n|.

### 12. Analytic continuation, the gamma function and the zeta function

[Read the chapter online](https://math3.tamnd.com/read/n5/gamma-zeta/).

Key ideas: function element, analytic continuation, analytic continuation along a path, monodromy theorem, natural boundary, beta function, Riemann zeta function, Euler product and 2 more.

- [Introductio in analysin infinitorum, tomus primus](https://scholarlycommons.pacific.edu/euler-works/101/) - Leonhard Euler, 1748, book (free), Marcum-Michaelem Bousquet. In Latin. Enestroem number E101. Chapter 16, De partitione numerorum, counts the partitions of a number with infinite products and proves that the partitions into odd parts and into distinct parts are equal in number. An English translation by John Blanton is Introduction to Analysis of the Infinite (Springer, 1988).
- **Einführung in die Theorie der Gammafunktion** - Emil Artin, 1931, book, B. G. Teubner. In German. Hamburger mathematische Einzelschriften 11. Builds the gamma function from the theorem of Bohr and Mollerup. English translation, The Gamma Function, 1964.
- **Riemann's Zeta Function** - Harold M. Edwards, 1974, book, Academic Press. A reading of Riemann's memoir line by line, with both proofs of the functional equation and the computation of zeros.
- **Complex Analysis: An Introduction to the Theory of Analytic Functions of One Complex Variable** - Lars V. Ahlfors, 1979, book, McGraw-Hill.
- **Complex Analysis** - Elias M. Stein and Rami Shakarchi, 2003, book, Princeton University Press.
- **Visual Complex Analysis** - Tristan Needham, 2023, book, Oxford University Press.
- **Disquisitiones generales circa seriem infinitam, pars prior** - Carl Friedrich Gauss, 1813, article (free), Commentationes Societatis Regiae Scientiarum Gottingensis Recentiores. In Latin. The memoir on the hypergeometric series, with the limit formula for the gamma function. Reprinted in Gauss's Werke, volume 3, 123-162.
- [Ueber die Anzahl der Primzahlen unter einer gegebenen Grösse](https://www.emis.de/classics/Riemann/) - Bernhard Riemann, 1859, article (free), Monatsberichte der Königlich Preußischen Akademie der Wissenschaften zu Berlin. In German. The continuation and the functional equation of the zeta function, and the hypothesis on its zeros.
- [Essai sur l'étude des fonctions données par leur développement de Taylor](http://www.numdam.org/item/JMPA_1892_4_8__101_0/) - Jacques Hadamard, 1892, article (free), Journal de Mathématiques Pures et Appliquées (4e série). In French. Hadamard's thesis, with the formula for the radius of convergence.
- [Sur la distribution des zéros de la fonction ζ(s) et ses conséquences arithmétiques](https://doi.org/10.24033/bsmf.545) - Jacques Hadamard, 1896, article (free), Bulletin de la Société Mathématique de France. In French. Proves that the zeta function has no zeros on the line Re s = 1, and deduces the prime number theorem.
- **Recherches analytiques sur la théorie des nombres premiers** - Charles-Jean de la Vallée Poussin, 1896, article (free), Annales de la Société Scientifique de Bruxelles. In French, in three parts. Proves the prime number theorem, and its form for the primes in each class modulo n.
- [A precision approximation of the gamma function](https://doi.org/10.1137/0701008) - Cornelius Lanczos, 1964, article, Journal of the Society for Industrial and Applied Mathematics, Series B: Numerical Analysis. A rational series for the gamma function, accurate in the whole right half plane.
- **An efficient algorithm for the Riemann zeta function** - Peter Borwein, 2000, paper, Constructive, Experimental, and Nonlinear Analysis. The accelerated alternating series for the zeta function.
- [The Extended Riemann Hypothesis for Dedekind Zeta Functions](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/paper.pdf) - OpenAI, 2026, report (free), OpenAI. Claims that every zero of the Dedekind zeta function of a number field in the open critical strip has real part 1/2, with the same for Hecke L-functions of finite order and for Artin L-functions. Not refereed.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 13. Elliptic functions

[Read the chapter online](https://math3.tamnd.com/read/n5/elliptic/).

Key ideas: lattice of periods, elliptic function, fundamental parallelogram, complex torus, order of an elliptic function, Weierstrass elliptic function, Eisenstein series, elliptic curve and 4 more.

- [Fundamenta nova theoriae functionum ellipticarum](https://archive.org/details/fundamentanovat00jacogoog) - Carl Gustav Jacob Jacobi, 1829, book (free), Bornträger. [doi](https://doi.org/10.1017/cbo9781139344081). In Latin. Jacobi's book on the inverse functions of the elliptic integrals, their transformations and their expansions in theta series. The DOI is that of the reissue by Cambridge University Press in 2012.
- [Formeln und Lehrsätze zum Gebrauche der elliptischen Functionen](https://doi.org/10.1007/978-3-662-25776-0) - Hermann Amandus Schwarz, 1893, book, Springer. In German. Schwarz collected the formulas of Weierstrass's lectures on elliptic functions, with the function ℘, its differential equation, the invariants g2 and g3 and the addition theorem.
- [A Course in Arithmetic](https://doi.org/10.1007/978-1-4684-9884-4) - Jean-Pierre Serre, 1973, book, Springer. Chapter IV classifies the quadratic forms over the finite fields, the p-adic fields and the rational numbers. Over a finite field of odd order the rank and the discriminant decide the class.
- **Complex Analysis: An Introduction to the Theory of Analytic Functions of One Complex Variable** - Lars V. Ahlfors, 1979, book, McGraw-Hill.
- [Elliptic Curves: Function Theory, Geometry, Arithmetic](https://doi.org/10.1017/cbo9781139174879) - Henry McKean and Victor Moll, 1997, book, Cambridge University Press. A book on elliptic curves from the side of complex analysis. It treats the torus, the function ℘, the addition theorem, the modular group, the arithmetic-geometric mean and the division of the lemniscate.
- **Complex Analysis** - Elias M. Stein and Rami Shakarchi, 2003, book, Princeton University Press.
- [Recherches sur les fonctions elliptiques](https://doi.org/10.1515/crll.1827.2.101) - Niels Henrik Abel, 1827, article (free), Journal für die reine und angewandte Mathematik. In French. Abel turns the elliptic integral around and studies its inverse function, finds that this function has two independent periods, and divides the lemniscate into equal arcs with ruler and compass. The paper continues in volume 3 (1828), pages 160 to 190.
- [Beiträge zur Theorie der elliptischen Functionen](https://doi.org/10.1515/crll.1847.35.137) - Gotthold Eisenstein, 1847, article (free), Journal für die reine und angewandte Mathematik. In German. The long part on infinite double products and double series builds the elliptic functions from sums over a lattice, taken in a fixed order, and compares them with the series of the trigonometric functions. The second half of the paper has the DOI 10.1515/crll.1847.35.185.
- [Leçons sur les fonctions doublement périodiques faites en 1847 par M. J. Liouville](https://doi.org/10.1515/crll.1880.88.277) - Carl Wilhelm Borchardt, 1880, article (free), Journal für die reine und angewandte Mathematik. In French. Borchardt's notes of the private lessons that Liouville gave him and Joachimsthal in Paris in 1847. Liouville proves there that a doubly periodic function without poles is constant, the source of the name of Liouville's theorem.
- [The arithmetic-geometric mean of Gauss](https://doi.org/10.5169/seals-53831) - David A. Cox, 1984, article (free), L'Enseignement Mathématique. Tells how Gauss found in 1799 that the arithmetic-geometric mean of 1 and √2 gives the length of the lemniscate, and follows the mean into the theory of theta functions and modular functions.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

## Courses

- [18.04 Complex Variables with Applications](https://ocw.mit.edu/courses/18-04-complex-variables-with-applications-spring-2018/) - MIT OpenCourseWare, Jeremy Orloff, Spring 2018, exams, notes, problems, solutions (free). Lecture notes by Orloff on analytic functions, the theorem and formula of Cauchy, Laurent series, residues, harmonic functions and conformal maps, with problem sets and exams with solutions.
- [18.112 Functions of a Complex Variable](https://ocw.mit.edu/courses/18-112-functions-of-a-complex-variable-fall-2008/) - MIT OpenCourseWare, Sigurdur Helgason, Fall 2008, exams, notes, problems, solutions (free). A proof-based course by Helgason that follows the book of Ahlfors and ends with a proof of the prime number theorem, with lecture notes, problem sets and exams with solutions.

## People

The people whose works this volume cites most, and the people chosen for it.

- [Charles-Jean de la Vallée Poussin](https://mathshistory.st-andrews.ac.uk/Biographies/Vallee_Poussin/) - 1866 to 1962, Analytic number theory and analysis. Proved the prime number theorem in 1896, also for primes in arithmetic progressions, and gave the first zero free region of the zeta function with an error term. Volumes: [N5](../volumes/N5-complex-analysis.md), [N23](../volumes/N23-special-functions-asymptotics-approximation.md), [T1](../volumes/T1-elementary-number-theory.md), [T2](../volumes/T2-algebraic-number-theory.md), [T3](../volumes/T3-analytic-number-theory.md), [P3](../volumes/P3-probability-theory.md). Cited works: 3.
- [David A. Cox](https://dacox.people.amherst.edu/) - Born 1948, Algebraic geometry, number theory and history of mathematics. Wrote Galois Theory, Primes of the Form x^2 + ny^2, and Ideals, Varieties, and Algorithms with Little and O'Shea, texts that join algebra, number theory and computation. Volumes: [A4](../volumes/A4-rings.md), [A5](../volumes/A5-galois-theory.md), [A7](../volumes/A7-commutative-algebra.md), [N5](../volumes/N5-complex-analysis.md), [N23](../volumes/N23-special-functions-asymptotics-approximation.md), [G6](../volumes/G6-riemann-surfaces.md), [G7](../volumes/G7-algebraic-varieties.md), [T2](../volumes/T2-algebraic-number-theory.md) and 3 more. Cited works: 5.
- [Emil Artin](https://mathshistory.st-andrews.ac.uk/Biographies/Artin/) - 1898 to 1962, Algebra and algebraic number theory. Gave Galois theory its form through linear algebra in his 1944 notes, built the theory of braids, and defined the L-series with group characters that the number theory volumes use. Volumes: [F14](../volumes/F14-monoidal-categories.md), [A3](../volumes/A3-groups.md), [A5](../volumes/A5-galois-theory.md), [A6](../volumes/A6-modules.md), [A8](../volumes/A8-representations-of-finite-groups.md), [N5](../volumes/N5-complex-analysis.md), [N16](../volumes/N16-ergodic-theory.md), [N23](../volumes/N23-special-functions-asymptotics-approximation.md) and 6 more. Cited works: 12.
- [Gotthold Eisenstein](https://mathshistory.st-andrews.ac.uk/Biographies/Eisenstein/) - 1823 to 1852, Number theory and elliptic functions. Gave the irreducibility criterion that carries his name, a proof of quadratic reciprocity by lattice points, and elliptic functions as sums over a lattice. Volumes: [A4](../volumes/A4-rings.md), [N5](../volumes/N5-complex-analysis.md), [T1](../volumes/T1-elementary-number-theory.md), [T4](../volumes/T4-elliptic-curves.md), [T5](../volumes/T5-local-fields.md). Cited works: 3.
- [Jean-Pierre Serre](https://mathshistory.st-andrews.ac.uk/Biographies/Serre/) - Born 1926, Algebraic geometry, number theory and representation theory. Wrote the short texts on linear representations of finite groups, local fields, semisimple Lie algebras and trees that the volumes of shelves A and T cite. Volumes: [F6](../volumes/F6-category-theory.md), [A2](../volumes/A2-advanced-linear-algebra.md), [A5](../volumes/A5-galois-theory.md), [A6](../volumes/A6-modules.md), [A7](../volumes/A7-commutative-algebra.md), [A8](../volumes/A8-representations-of-finite-groups.md), [A9](../volumes/A9-lie-algebras.md), [A10](../volumes/A10-homological-algebra.md) and 11 more. Cited works: 14.
- [Sheldon Axler](https://axler.net/) - Born 1949, Linear algebra and operator theory. Wrote Linear Algebra Done Right, which builds linear algebra on linear maps and puts determinants at the end, and gives the book as a free PDF. Volumes: [S18](../volumes/S18-exponentials-and-logarithms.md), [S19](../volumes/S19-trigonometry.md), [S24](../volumes/S24-precalculus.md), [F4](../volumes/F4-formal-mathematics.md), [A1](../volumes/A1-linear-algebra.md), [A2](../volumes/A2-advanced-linear-algebra.md), [N2](../volumes/N2-multivariable-calculus.md), [N5](../volumes/N5-complex-analysis.md). Cited works: 3.
- [Augustin-Louis Cauchy](https://mathshistory.st-andrews.ac.uk/Biographies/Cauchy/) - 1789 to 1857, Analysis and complex function theory. Wrote the Cours d'analyse with limits and convergence, defined the integral of a continuous function and proved the integral theorem and formula of complex analysis. Volumes: [S24](../volumes/S24-precalculus.md), [F1](../volumes/F1-proofs.md), [N1](../volumes/N1-calculus.md), [N2](../volumes/N2-multivariable-calculus.md), [N3](../volumes/N3-real-analysis.md), [N5](../volumes/N5-complex-analysis.md), [N20](../volumes/N20-geometric-measure-theory.md), [D2](../volumes/D2-combinatorics.md) and 1 more. Cited works: 7.
- [Adolf Hurwitz](https://mathshistory.st-andrews.ac.uk/Biographies/Hurwitz/) - 1859 to 1919, Complex analysis, Riemann surfaces and number theory. Proved Hurwitz's theorem on the zeros of limits of holomorphic functions and gave a proof of the isoperimetric inequality with Fourier series. Volumes: [A8](../volumes/A8-representations-of-finite-groups.md), [N5](../volumes/N5-complex-analysis.md), [N8](../volumes/N8-fourier-analysis.md), [N20](../volumes/N20-geometric-measure-theory.md), [G3](../volumes/G3-curves-and-surfaces.md), [G6](../volumes/G6-riemann-surfaces.md), [G7](../volumes/G7-algebraic-varieties.md), [G12](../volumes/G12-lie-groups.md) and 4 more. Cited works: 11.
- **Hermann Amandus Schwarz** - Volumes: [N2](../volumes/N2-multivariable-calculus.md), [N5](../volumes/N5-complex-analysis.md), [N9](../volumes/N9-partial-differential-equations.md), [N20](../volumes/N20-geometric-measure-theory.md), [G6](../volumes/G6-riemann-surfaces.md). Cited works: 5.
- [Jacques Hadamard](https://mathshistory.st-andrews.ac.uk/Biographies/Hadamard/) - 1865 to 1963, Complex analysis, number theory and partial differential equations. Proved the prime number theorem, gave the factorization of entire functions and the three circles theorem, and defined a well posed problem for a partial differential equation. Volumes: [S16](../volumes/S16-euclidean-geometry.md), [N1](../volumes/N1-calculus.md), [N2](../volumes/N2-multivariable-calculus.md), [N5](../volumes/N5-complex-analysis.md), [N9](../volumes/N9-partial-differential-equations.md), [N10](../volumes/N10-dynamical-systems.md), [N23](../volumes/N23-special-functions-asymptotics-approximation.md), [N24](../volumes/N24-integral-equations.md) and 4 more. Cited works: 11.
- [Karl Weierstrass](https://mathshistory.st-andrews.ac.uk/Biographies/Weierstrass/) - 1815 to 1897, Analysis and complex function theory. Gave the epsilon and delta form of limits, a continuous function with no derivative, the approximation theorem by polynomials and power series as the basis of complex analysis. Volumes: [A2](../volumes/A2-advanced-linear-algebra.md), [A4](../volumes/A4-rings.md), [N1](../volumes/N1-calculus.md), [N3](../volumes/N3-real-analysis.md), [N5](../volumes/N5-complex-analysis.md), [N9](../volumes/N9-partial-differential-equations.md), [G3](../volumes/G3-curves-and-surfaces.md), [G6](../volumes/G6-riemann-surfaces.md) and 1 more. Cited works: 8.
- [Bernhard Riemann](https://mathshistory.st-andrews.ac.uk/Biographies/Riemann/) - 1826 to 1866, Analysis, geometry and number theory. Defined the Riemann integral, made Riemann surfaces and conformal maps central to complex analysis, and studied trigonometric series and the zeta function. Volumes: [S24](../volumes/S24-precalculus.md), [N1](../volumes/N1-calculus.md), [N2](../volumes/N2-multivariable-calculus.md), [N3](../volumes/N3-real-analysis.md), [N5](../volumes/N5-complex-analysis.md), [N6](../volumes/N6-measure.md), [N8](../volumes/N8-fourier-analysis.md), [N9](../volumes/N9-partial-differential-equations.md) and 6 more. Cited works: 6.

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).
- [The Extended Riemann Hypothesis for Dedekind Zeta Functions](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/paper.pdf) - OpenAI, 2026, report (free), OpenAI. Claims that every zero of the Dedekind zeta function of a number field in the open critical strip has real part 1/2, with the same for Hecke L-functions of finite order and for Artin L-functions. Not refereed.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/Complex` (`CauchyIntegral.lean`, `RemovableSingularity.lean`, `OpenMapping.lean`, `Liouville.lean`, `Schwarz.lean`, `RiemannMapping.lean` with partial results only), `Mathlib/Analysis/Meromorphic`, `Mathlib/Analysis/SpecialFunctions/Gamma`; the general residue theorem has little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `185b47e`, 27 December 2026, release v0.1.62. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
