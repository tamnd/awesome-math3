# N23 Special Functions, Asymptotics and Approximation

This page in Vietnamese: [Tiếng Việt](../vi/volumes/N23-special-functions-asymptotics-approximation.md).

[Awesome Math 3.0](../README.md) / [Analysis](../shelves/N-analysis.md) / N23

Graduate. Status: being written. Size: 595 pages. 3 of 13 chapters written.

## Read it

- [Read online](https://math3.tamnd.com/read/n23/) - The handbook volume on the website, chapter by chapter.
- [PDF](https://github.com/tamnd/math3-handbook/releases/latest/download/N23-special-functions-asymptotics-approximation.pdf) - The handbook volume as one PDF, from the latest release.
- [EPUB](https://github.com/tamnd/math3-handbook/releases/latest/download/N23-special-functions-asymptotics-approximation.epub) - The handbook volume as an e-book, from the latest release.
- [PDF in Vietnamese](https://github.com/tamnd/math3-handbook/releases/latest/download/N23-special-functions-asymptotics-approximation-vi.pdf) - The Vietnamese edition as one PDF.
- [EPUB in Vietnamese](https://github.com/tamnd/math3-handbook/releases/latest/download/N23-special-functions-asymptotics-approximation-vi.epub) - The Vietnamese edition as an e-book.

## Before and after

Read first: [N4 Ordinary Differential Equations](../volumes/N4-ordinary-differential-equations.md), [N8 Fourier Analysis](../volumes/N8-fourier-analysis.md).

Read next: [N25 Differential and Difference Equations in the Complex Domain](../volumes/N25-differential-difference-equations-complex-domain.md), [N39 Rational Approximation](../volumes/N39-rational-approximation.md).

## Why read it

Physics and number theory need concrete functions and concrete numbers: the gamma function, Bessel functions, orthogonal polynomials, the size of a sum or an integral as a parameter grows. This volume gives the classical methods that compute them: summation and Tauberian theorems, asymptotic expansions, integral transforms and best approximation by polynomials.

**Milestone.** Wiener's Tauberian theorem, with the prime number theorem as a consequence through the Wiener-Ikehara theorem.

## Start here

The books that most chapters of this volume cite.

- [Special Functions](https://doi.org/10.1017/CBO9781107325937) - George E. Andrews, Richard Askey and others, 1999, book, Cambridge University Press. Encyclopedia of Mathematics and Its Applications 71. Chapter 1 is on the gamma and beta functions.
- [On the Definition of the Sum of a Divergent Series](https://catalog.hathitrust.org/Record/001683825) - Louis Lazarus Silverman, 1913, book (free), University of Missouri. An early book on summability methods, volume 1, number 1 of the mathematics series of the University of Missouri Studies. The theorem on regular matrices has the names of Silverman and Toeplitz.
- **Methodus Differentialis: sive Tractatus de Summatione et Interpolatione Serierum Infinitarum** - James Stirling, 1730, book (free), London. In Latin. Example 2 of Proposition 28 computes the logarithm of a factorial with a series and finds the constant as the square root of twice pi, which completes the formula that de Moivre found with an unknown constant. An annotated English translation by Ian Tweddle, James Stirling's Methodus Differentialis, appeared with Springer in 2003.
- [Tauberian Theory: A Century of Developments](https://doi.org/10.1007/978-3-662-10225-1) - Jacob Korevaar, 2004, book, Springer. Grundlehren der mathematischen Wissenschaften 329. Chapter 1 introduces the summability methods of Cesàro, Abel and Lambert together with the theorems of Hardy and Littlewood.
- **Theory and Application of Infinite Series** - Konrad Knopp, 1990, book, Dover. A reprint of the classical treatise on series, first published in German in 1922, with many tests, examples and historical remarks.

## Chapters

### 1. The gamma and beta functions

[Read the chapter online](https://math3.tamnd.com/read/n23/gamma-and-beta/).

Key ideas: log-convex function, Bohr-Mollerup theorem, digamma function, polygamma function, Gauss multiplication formula, Gauss's digamma theorem, Dirichlet's simplex integral, Hankel contour and 3 more.

- **Einführung in die Theorie der Gammafunktion** - Emil Artin, 1931, book, B. G. Teubner. In German. Hamburger mathematische Einzelschriften 11. Builds the gamma function from the theorem of Bohr and Mollerup. English translation, The Gamma Function, 1964.
- [Special Functions](https://doi.org/10.1017/CBO9781107325937) - George E. Andrews, Richard Askey and others, 1999, book, Cambridge University Press. Encyclopedia of Mathematics and Its Applications 71. Chapter 1 is on the gamma and beta functions.
- **Disquisitiones generales circa seriem infinitam, pars prior** - Carl Friedrich Gauss, 1813, article (free), Commentationes Societatis Regiae Scientiarum Gottingensis Recentiores. In Latin. The memoir on the hypergeometric series, with the limit formula for the gamma function. Reprinted in Gauss's Werke, volume 3, 123-162.
- [Angenäherte Bestimmung der Factorenfolge 1.2.3.4.5....n, wenn n eine sehr grosse Zahl ist](https://doi.org/10.1515/crll.1843.25.146) - Joseph Ludwig Raabe, 1843, article, Journal für die reine und angewandte Mathematik. In German. On the size of the factorial of a large number. The title is shortened, since it contains the integral of Euler as a formula.
- [Beitrag zur Theorie der Function Γ(x)](https://doi.org/10.1515/crll.1847.35.1) - Ernst Eduard Kummer, 1847, article, Journal für die reine und angewandte Mathematik. In German. The Fourier series of the logarithm of the gamma function.
- [Ueber die Eigenschaft der Gammafunction keiner algebraischen Differentialgleichung zu genügen](https://doi.org/10.1007/BF02430507) - Otto Hölder, 1886, article, Mathematische Annalen. In German. Proves that the gamma function satisfies no algebraic differential equation with rational coefficients.
- [Leonhard Euler's Integral: A Historical Profile of the Gamma Function](https://doi.org/10.2307/2309786) - Philip J. Davis, 1959, article, The American Mathematical Monthly. Tells how Euler found the gamma function in letters to Christian Goldbach of 1729 and 1730, and how the function grew into a part of analysis. The article won the Chauvenet Prize of 1963.
- [Wielandt's Theorem About the Γ-Function](https://doi.org/10.1080/00029890.1996.12004726) - Reinhold Remmert, 1996, article, The American Mathematical Monthly. Proves the theorem that Helmut Wielandt found in 1939, and derives the main formulas for the gamma function from it.
- [Computing the Gamma Function Using Contour Integrals and Rational Approximations](https://doi.org/10.1137/050646342) - Thomas Schmelzer and Lloyd N. Trefethen, 2007, article, SIAM Journal on Numerical Analysis. Compares contours for the integral of Hankel with the trapezoidal rule, and best rational approximations of the exponential function.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).
- [NIST Digital Library of Mathematical Functions](https://dlmf.nist.gov) - F. W. J. Olver, A. B. Olde Daalhuis and others, 2026, web page (free), National Institute of Standards and Technology. Chapter 8 gives the incomplete gamma functions, with the continued fraction of 8.9, and the incomplete beta function, with the continued fraction of 8.17(v). Chapter 9 gives the Airy functions, with the asymptotic forms of 9.7. Chapter 10 gives the Bessel functions, with the series for Y_0 in 10.8, the generating function in 10.12, the asymptotic forms in 10.17 and the zeros in 10.21. Section 18.5 gives the Rodrigues formulas of the classical orthogonal polynomials. Chapter 19 gives the elliptic integrals and Chapter 20 the theta functions. The year is the year of access.

### 2. Euler-Maclaurin summation and Stirling's formula

[Read the chapter online](https://math3.tamnd.com/read/n23/euler-maclaurin/).

Key ideas: Bernoulli polynomial, Euler-Maclaurin summation, Stirling series, Binet's function, Abel-Plana formula.

- **Methodus Differentialis: sive Tractatus de Summatione et Interpolatione Serierum Infinitarum** - James Stirling, 1730, book (free), London. In Latin. Example 2 of Proposition 28 computes the logarithm of a factorial with a series and finds the constant as the square root of twice pi, which completes the formula that de Moivre found with an unknown constant. An annotated English translation by Ian Tweddle, James Stirling's Methodus Differentialis, appeared with Springer in 2003.
- **Riemann's Zeta Function** - Harold M. Edwards, 1974, book, Academic Press. A reading of Riemann's memoir line by line, with both proofs of the functional equation and the computation of zeros.
- [Asymptotics and Special Functions](https://doi.org/10.1016/c2013-0-11254-8) - Frank W. J. Olver, 1974, book, Academic Press. Reprinted by A K Peters in 1997. Chapter 8 is on sums and sequences, with the Euler-Maclaurin formula and a contour integral for its remainder.
- [Ramanujan's Notebooks, Part II](https://doi.org/10.1007/978-1-4612-4530-8) - Bruce C. Berndt, 1989, book, Springer. Chapter 14 is on infinite series and has sums with hyperbolic functions and exponential functions.
- [Special Functions](https://doi.org/10.1017/CBO9781107325937) - George E. Andrews, Richard Askey and others, 1999, book, Cambridge University Press. Encyclopedia of Mathematics and Its Applications 71. Chapter 1 is on the gamma and beta functions.
- [Methodus generalis summandi progressiones](https://scholarlycommons.pacific.edu/euler-works/25/) - Leonhard Euler, 1738, article (free), Commentarii academiae scientiarum Petropolitanae. Enestroem number E25, in Latin, written in 1732. Euler states the summation formula with the first corrections.
- [Inventio summae cuiusque seriei ex dato termino generali](https://scholarlycommons.pacific.edu/euler-works/47/) - Leonhard Euler, 1741, article (free), Commentarii academiae scientiarum Petropolitanae. Enestroem number E47, in Latin, written in 1735. Euler uses his summation formula for the harmonic series with the constant gamma and for the sum of the reciprocal squares. The record of the Euler Archive and an English translation (arXiv 0806.4096) were read.
- [Sur le développement de log Γ(a)](https://www.numdam.org/item/JMPA_1889_4_5__425_0/) - Thomas Joannes Stieltjes, 1889, article (free), Journal de Mathématiques Pures et Appliquées. In French, fourth series of the journal. Stieltjes derives Stirling's series for complex a, also with negative real part, and bounds the remainder with the cosine of half of the argument of a.
- [Summation Formulas of Euler-Maclaurin and Abel-Plana: Old and New Results and Applications](https://www.mi.sanu.ac.rs/~gvm/radovi/GVMilovanovicManuscript.pdf) - Gradimir V. Milovanović, 2017, chapter (free), Progress in Approximation Theory and Applicable Complex Analysis. [doi](https://doi.org/10.1007/978-3-319-49242-1_20). A survey with the history of both formulas. It dates the formula of Plana to 1820 and the proof of Abel to 1823. The address is the author's manuscript.
- [The Exponentially Convergent Trapezoidal Rule](https://doi.org/10.1137/130932132) - Lloyd N. Trefethen and J. A. C. Weideman, 2014, article, SIAM Review. The theory of the trapezoidal rule for periodic functions and for integrals over the real line, with its history and many uses.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).
- [NIST Digital Library of Mathematical Functions](https://dlmf.nist.gov) - F. W. J. Olver, A. B. Olde Daalhuis and others, 2026, web page (free), National Institute of Standards and Technology. Chapter 8 gives the incomplete gamma functions, with the continued fraction of 8.9, and the incomplete beta function, with the continued fraction of 8.17(v). Chapter 9 gives the Airy functions, with the asymptotic forms of 9.7. Chapter 10 gives the Bessel functions, with the series for Y_0 in 10.8, the generating function in 10.12, the asymptotic forms in 10.17 and the zeros in 10.21. Section 18.5 gives the Rodrigues formulas of the classical orthogonal polynomials. Chapter 19 gives the elliptic integrals and Chapter 20 the theta functions. The year is the year of access.

### 3. Summability methods

[Read the chapter online](https://math3.tamnd.com/read/n23/summability/).

Key ideas: summability method, regular summability method, Silverman-Toeplitz theorem, Cesàro mean of order k, Borel sum, Euler sum, Lambert summability, Nörlund mean and 1 more.

- [On the Definition of the Sum of a Divergent Series](https://catalog.hathitrust.org/Record/001683825) - Louis Lazarus Silverman, 1913, book (free), University of Missouri. An early book on summability methods, volume 1, number 1 of the mathematics series of the University of Missouri Studies. The theorem on regular matrices has the names of Silverman and Toeplitz.
- **Divergent Series** - G. H. Hardy, 1949, book, Clarendon Press. The classical book on summability methods, published after Hardy's death. It treats the methods of Cesàro, Abel, Euler, Borel and Nörlund, their inclusions, Tauberian theorems and the history of the subject.
- **Theory and Application of Infinite Series** - Konrad Knopp, 1990, book, Dover. A reprint of the classical treatise on series, first published in German in 1922, with many tests, examples and historical remarks.
- [Tauberian Theory: A Century of Developments](https://doi.org/10.1007/978-3-662-10225-1) - Jacob Korevaar, 2004, book, Springer. Grundlehren der mathematischen Wissenschaften 329. Chapter 1 introduces the summability methods of Cesàro, Abel and Lambert together with the theorems of Hardy and Littlewood.
- [Mémoire sur les séries divergentes](https://doi.org/10.24033/asens.463) - Émile Borel, 1899, article (free), Annales scientifiques de l'École normale supérieure. In French, third series of the journal. Borel's long memoir on methods that give a sum to a divergent series, with the methods that are now named after him.
- [Kilka słów o uogólnieniu pojęcia granicy](https://pldml.icm.edu.pl/pldml/element/bwmeta1.element.bwnjournal-article-pmfv22i1p10bwm) - Hugo Steinhaus, 1911, article (free), Prace Matematyczno-Fizyczne. In Polish, "Some remarks on the generalization of limit". Steinhaus shows that no regular matrix sums all sequences of zeros and ones.
- [On linear methods of summability](https://doi.org/10.4064/sm-14-2-129-160) - Stanisław Mazur and Władysław Orlicz, 1954, article (free), Studia Mathematica. The full account of the theory that the authors announced in 1933. It has the theorem that a regular matrix that sums a bounded divergent sequence also sums an unbounded one.
- [Grenzwerthe von Reihen an der Convergenzgrenze](https://doi.org/10.1007/BF01540142) - Otto Hölder, 1882, article, Mathematische Annalen. In German. Hölder repeats the formation of means of the partial sums, and relates the limit of the means to the limit of the power series at the border of its disc of convergence.
- **Sur la multiplication des séries** - Ernesto Cesàro, 1890, article, Bulletin des sciences mathématiques. In French, second series of the journal. Cesàro defines means of higher orders and uses them for the product of two series.
- **Über allgemeine lineare Mittelbildungen** - Otto Toeplitz, 1911, article, Prace Matematyczno-Fizyczne. In German. Toeplitz proves which infinite triangular matrices keep the limit of each convergent sequence.
- [Extension of the Notion of the Limit of the Sum of Terms of an Infinite Series](https://doi.org/10.2307/1968525) - G. F. Woronoi, 1932, article, Annals of Mathematics. English translation, with notes by J. D. Tamarkin, of a paper by Georgy Voronoi from the beginning of the century. It has the means that Nörlund found again later.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

## Courses

- [18.305 Advanced Analytic Methods in Science and Engineering](https://ocw.mit.edu/courses/18-305-advanced-analytic-methods-in-science-and-engineering-fall-2004/) - MIT OpenCourseWare, Hung Cheng, Fall 2004, exams, notes, problems, solutions (free). Lecture notes, problem sets with solutions and exams cover asymptotic expansions of integrals, Laplace and saddle point methods, stationary phase, WKB and turning points.
- [Approximation Theory and Approximation Practice](https://people.maths.ox.ac.uk/trefethen/atapvideos.html) - New York University, Nick Trefethen, Fall 2015, video (free). Twelve recorded lectures follow the book chapter by chapter, from Chebyshev interpolation to best and rational approximation, with Chebfun demonstrations.

## People

The people whose works this volume cites most, and the people chosen for it.

- [Emil Artin](https://mathshistory.st-andrews.ac.uk/Biographies/Artin/) - 1898 to 1962, Algebra and algebraic number theory. Gave Galois theory its form through linear algebra in his 1944 notes, built the theory of braids, and defined the L-series with group characters that the number theory volumes use. Volumes: [F14](../volumes/F14-monoidal-categories.md), [A3](../volumes/A3-groups.md), [A5](../volumes/A5-galois-theory.md), [A6](../volumes/A6-modules.md), [A8](../volumes/A8-representations-of-finite-groups.md), [N5](../volumes/N5-complex-analysis.md), [N16](../volumes/N16-ergodic-theory.md), [N23](../volumes/N23-special-functions-asymptotics-approximation.md) and 6 more. Cited works: 12.
- [Ernst Eduard Kummer](https://mathshistory.st-andrews.ac.uk/Biographies/Kummer/) - 1810 to 1893, Algebraic number theory. Introduced ideal numbers to restore unique factorization in cyclotomic integers, and proved Fermat's last theorem for the regular primes. Volumes: [A4](../volumes/A4-rings.md), [A5](../volumes/A5-galois-theory.md), [A7](../volumes/A7-commutative-algebra.md), [N23](../volumes/N23-special-functions-asymptotics-approximation.md), [T1](../volumes/T1-elementary-number-theory.md), [T2](../volumes/T2-algebraic-number-theory.md). Cited works: 4.
- [Leonhard Euler](https://mathshistory.st-andrews.ac.uk/Biographies/Euler/) - 1707 to 1783, Analysis, number theory and mechanics. Wrote the first textbooks of analysis built on functions, and found the series, the exponential and the special functions that the calculus and complex analysis volumes use. Volumes: [S10](../volumes/S10-integers-and-rational-numbers.md), [S11](../volumes/S11-expressions-and-equations.md), [S16](../volumes/S16-euclidean-geometry.md), [S17](../volumes/S17-functions-and-graphs.md), [S18](../volumes/S18-exponentials-and-logarithms.md), [S20](../volumes/S20-sequences-and-series.md), [S23](../volumes/S23-vectors-and-complex-numbers.md), [S24](../volumes/S24-precalculus.md) and 23 more. Cited works: 29.
- [Lloyd N. Trefethen](https://people.maths.ox.ac.uk/trefethen/) - Numerical analysis and approximation theory. Wrote Numerical Linear Algebra with Bau and Approximation Theory and Approximation Practice, and studied pseudospectra, barycentric interpolation and the trapezoidal rule that the C1 and C3 volumes use. Volumes: [A1](../volumes/A1-linear-algebra.md), [A2](../volumes/A2-advanced-linear-algebra.md), [N1](../volumes/N1-calculus.md), [N3](../volumes/N3-real-analysis.md), [N5](../volumes/N5-complex-analysis.md), [N8](../volumes/N8-fourier-analysis.md), [N23](../volumes/N23-special-functions-asymptotics-approximation.md), [N39](../volumes/N39-rational-approximation.md) and 3 more. Cited works: 13.
- **Otto Hölder** - Volumes: [A3](../volumes/A3-groups.md), [N3](../volumes/N3-real-analysis.md), [N6](../volumes/N6-measure.md), [N11](../volumes/N11-elliptic-equations.md), [N23](../volumes/N23-special-functions-asymptotics-approximation.md). Cited works: 6.

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).
- [NIST Digital Library of Mathematical Functions](https://dlmf.nist.gov) - F. W. J. Olver, A. B. Olde Daalhuis and others, 2026, web page (free), National Institute of Standards and Technology. Chapter 8 gives the incomplete gamma functions, with the continued fraction of 8.9, and the incomplete beta function, with the continued fraction of 8.17(v). Chapter 9 gives the Airy functions, with the asymptotic forms of 9.7. Chapter 10 gives the Bessel functions, with the series for Y_0 in 10.8, the generating function in 10.12, the asymptotic forms in 10.17 and the zeros in 10.21. Section 18.5 gives the Rodrigues formulas of the classical orthogonal polynomials. Chapter 19 gives the elliptic integrals and Chapter 20 the theta functions. The year is the year of access.

### Recent research in the plan

The NIST Digital Library of Mathematical Functions (2010) replaced Abramowitz and Stegun as the standard reference. Deift, Its and Krasovsky (Annals of Mathematics, 2011) proved the Fisher-Hartwig asymptotics of Toeplitz determinants. Nakatsukasa, Sète and Trefethen (2018) gave the AAA algorithm for rational approximation.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/SpecialFunctions/Gamma` (`BohrMollerup.lean`, `Beta.lean`, `Digamma.lean`), `Mathlib/Analysis/SpecialFunctions/Stirling.lean`, `Mathlib/Analysis/SpecialFunctions/OrdinaryHypergeometric.lean`, `Mathlib/Analysis/MellinTransform.lean`, `Mathlib/Analysis/MellinInversion.lean`, `Mathlib/Analysis/Asymptotics`, `Mathlib/RingTheory/Polynomial/Chebyshev.lean`, `Mathlib/RingTheory/Polynomial/Hermite`, `Mathlib/NumberTheory/LSeries/WienerIkehara.lean`; little support for the Laplace transform.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
