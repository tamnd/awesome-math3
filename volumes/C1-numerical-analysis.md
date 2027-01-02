# C1 Numerical Analysis

This page in Vietnamese: [Tiếng Việt](../vi/volumes/C1-numerical-analysis.md).

[Awesome Math 3.0](../README.md) / [Computation and applications](../shelves/C-computation-and-applications.md) / C1

Undergraduate, year 2. Status: released. Size: 400 pages.

## Read it

- [Read online](https://math3.tamnd.com/read/c1/) - The handbook volume on the website, chapter by chapter.
- [PDF](https://github.com/tamnd/math3-handbook/releases/latest/download/C1-numerical-analysis.pdf) - The handbook volume as one PDF, from the latest release.
- [EPUB](https://github.com/tamnd/math3-handbook/releases/latest/download/C1-numerical-analysis.epub) - The handbook volume as an e-book, from the latest release.
- [PDF in Vietnamese](https://github.com/tamnd/math3-handbook/releases/latest/download/C1-numerical-analysis-vi.pdf) - The Vietnamese edition as one PDF.
- [EPUB in Vietnamese](https://github.com/tamnd/math3-handbook/releases/latest/download/C1-numerical-analysis-vi.epub) - The Vietnamese edition as an e-book.

## Before and after

Read first: [N2 Multivariable Calculus](../volumes/N2-multivariable-calculus.md), [A2 Advanced Linear Algebra](../volumes/A2-advanced-linear-algebra.md).

Read next: [C3 Numerical Linear Algebra](../volumes/C3-numerical-linear-algebra.md), [C13 Monte Carlo Methods](../volumes/C13-monte-carlo-methods.md).

## Why read it

Most equations of science have no formula for their solution, so we compute an approximation and must know how good it is. This volume teaches the classical methods for equations, interpolation, integrals, linear systems and ODEs, and for each one it proves how fast the error goes to zero and when the method fails.

**Milestone.** Dahlquist's two theorems: a linear multistep method converges if and only if it is consistent and zero-stable, and an A-stable linear multistep method has order at most 2.

## Start here

The books that most chapters of this volume cite.

- [An Introduction to Numerical Analysis](https://doi.org/10.1017/CBO9780511801181) - Endre Süli and David F. Mayers, 2003, book, Cambridge University Press. A first course in numerical analysis with full proofs.
- [Approximation Theory and Approximation Practice](https://doi.org/10.1137/1.9781611975949) - Lloyd N. Trefethen, 2019, book, SIAM. Polynomial approximation and fast quadrature rules.
- [Accuracy and Stability of Numerical Algorithms](https://doi.org/10.1137/1.9780898718027) - Nicholas J. Higham, 2002, book, SIAM. Chapter 9 analyses Gaussian elimination with partial pivoting; Chapter 28 collects test matrices, the Hilbert matrix among them.
- [Numerical Linear Algebra](https://doi.org/10.1137/1.9780898719574) - Lloyd N. Trefethen and David Bau III, 1997, book, SIAM. Lecture 20 counts the operations of Gaussian elimination; Lectures 21 and 22 treat pivoting and its stability.
- [Rounding Errors in Algebraic Processes](https://doi.org/10.1137/1.9781611977523) - J. H. Wilkinson, 2023, book, SIAM. The first book on backward error analysis, first published by Prentice-Hall in 1963 and reprinted by SIAM.

## Chapters

### 1. Floating point arithmetic and rounding error

[Read the chapter online](https://math3.tamnd.com/read/c1/floating-point/).

Key ideas: double precision, unit in the last place, subnormal number, unit roundoff, standard model of floating point arithmetic, compensated summation, catastrophic cancellation, relative condition number and 3 more.

- **The Art of Computer Programming, Volume 2: Seminumerical Algorithms** - Donald E. Knuth, 1997, book, Addison-Wesley. Section 4.3.2 treats modular arithmetic, the Chinese remainder theorem with its history from Sunzi and Qin Jiushao, and Garner's conversion from residues to mixed-radix digits. Section 4.5.2 treats Euclid's algorithm and its history, and Section 4.5.3 analyses the number of steps, with Lamé's theorem and the average count. Section 4.6.2 factors polynomials over finite fields, with Berlekamp's method, and over the integers, with factors modulo a prime and a bound on the coefficients of a factor.
- [Numerical Linear Algebra](https://doi.org/10.1137/1.9780898719574) - Lloyd N. Trefethen and David Bau III, 1997, book, SIAM. Lecture 20 counts the operations of Gaussian elimination; Lectures 21 and 22 treat pivoting and its stability.
- [Numerical Computing with IEEE Floating Point Arithmetic](https://doi.org/10.1137/1.9780898718072) - Michael L. Overton, 2001, book, SIAM. A short introduction to the IEEE formats, rounding, exceptions and the condition of a problem.
- [Accuracy and Stability of Numerical Algorithms](https://doi.org/10.1137/1.9780898718027) - Nicholas J. Higham, 2002, book, SIAM. Chapter 9 analyses Gaussian elimination with partial pivoting; Chapter 28 collects test matrices, the Hilbert matrix among them.
- [Handbook of Floating-Point Arithmetic](https://doi.org/10.1007/978-3-319-76526-6) - Jean-Michel Muller, Nicolas Brunie and others, 2018, book, Birkhäuser. The reference on floating point formats and on error-free transformations such as the exact sum of two numbers.
- [IEEE Standard for Floating-Point Arithmetic (IEEE Std 754-2019)](https://doi.org/10.1109/IEEESTD.2019.8766229) - IEEE Computer Society, 2019, book, IEEE. The standard that fixes the formats binary32 and binary64, rounding to nearest with ties to even, and the correctly rounded operations.
- [Rounding Errors in Algebraic Processes](https://doi.org/10.1137/1.9781611977523) - J. H. Wilkinson, 2023, book, SIAM. The first book on backward error analysis, first published by Prentice-Hall in 1963 and reprinted by SIAM.
- [The evaluation of the zeros of ill-conditioned polynomials. Part I](https://doi.org/10.1007/BF01386381) - James H. Wilkinson, 1959, article, Numerische Mathematik. The polynomial with the zeros 1, ..., 20 and the large move of its zeros under a small change of one coefficient.
- [Pracniques: further remarks on reducing truncation errors](https://doi.org/10.1145/363707.363723) - William Kahan, 1965, article, Communications of the ACM. The one-page note that gives compensated summation.
- [What every computer scientist should know about floating-point arithmetic](https://doi.org/10.1145/103162.103163) - David Goldberg, 1991, article, ACM Computing Surveys. Floating point arithmetic, the IEEE 754 standard and rounding errors.

### 2. Solving one equation: bisection, Newton's method and fixed points

[Read the chapter online](https://math3.tamnd.com/read/c1/nonlinear-equations/).

Key ideas: regula falsi, superlinear convergence, asymptotic error constant, Aitken's Δ² process, Steffensen's method, secant method, inverse quadratic interpolation, Brent's method and 1 more.

- **Algorithms for Minimization without Derivatives** - Richard P. Brent, 1973, book, Prentice-Hall. Chapter 4 gives the zero finder that mixes bisection, the secant method and inverse quadratic interpolation, and proves that it never needs more than about the square of the number of bisection steps. Dover reprinted the book in 2002; the ISBN is of the reprint.
- [Iterative Solution of Nonlinear Equations in Several Variables](https://doi.org/10.1137/1.9780898719468) - J. M. Ortega and W. C. Rheinboldt, 2000, book, SIAM. Newton's method in several variables, with the Kantorovich theorem.
- [Solving Nonlinear Equations with Newton's Method](https://doi.org/10.1137/1.9780898718898) - C. T. Kelley, 2003, book, SIAM. A short practical book on Newton's method for systems, with the chord method, finite-difference Jacobians, Broyden's method and line searches.
- [An Introduction to Numerical Analysis](https://doi.org/10.1017/CBO9780511801181) - Endre Süli and David F. Mayers, 2003, book, Cambridge University Press. A first course in numerical analysis with full proofs.
- [Rounding Errors in Algebraic Processes](https://doi.org/10.1137/1.9781611977523) - J. H. Wilkinson, 2023, book, SIAM. The first book on backward error analysis, first published by Prentice-Hall in 1963 and reprinted by SIAM.
- [Functional analysis and applied mathematics](https://www.mathnet.ru/eng/rm8775) - Leonid V. Kantorovich, 1948, article (free), Uspekhi Matematicheskikh Nauk. In Russian. A long survey of numerical methods in the language of functional analysis. It contains the theorem on Newton's method that now bears Kantorovich's name; Ortega and Rheinboldt give it in English.
- [A class of methods for solving nonlinear simultaneous equations](https://doi.org/10.1090/S0025-5718-1965-0198670-6) - C. G. Broyden, 1965, article (free), Mathematics of Computation. Replaces the Jacobian in Newton's method by a matrix changed by a rank-one update at each step, the start of the quasi-Newton methods.
- [On Bernoulli's numerical solution of algebraic equations](https://doi.org/10.1017/S0370164600022070) - A. C. Aitken, 1927, article, Proceedings of the Royal Society of Edinburgh. Introduces the delta-squared process to speed up the linearly convergent quotients of Bernoulli's method for the largest root of a polynomial. The paper was read in 1926.
- [Remarks on iteration](https://doi.org/10.1080/03461238.1933.10419209) - J. F. Steffensen, 1933, article, Skandinavisk Aktuarietidskrift. Applies the delta-squared idea inside a fixed-point iteration, which gives a method of order two that uses no derivative.
- [An algorithm with guaranteed convergence for finding a zero of a function](https://doi.org/10.1093/comjnl/14.4.422) - R. P. Brent, 1971, article, The Computer Journal. The journal version of the zero finder of Chapter 4 of Brent's book, with the ALGOL 60 procedure zero.
- [A modified regula falsi method for computing the root of an equation](https://doi.org/10.1007/BF01934364) - M. Dowell and P. Jarratt, 1971, article, BIT. Analyses the Illinois change to regula falsi, which halves the function value kept at an end that stays fixed, and shows that its order is the cube root of 3, about 1.442.
- [Practical problems arising in the solution of polynomial equations](https://doi.org/10.1093/imamat/8.1.16) - G. Peters and J. H. Wilkinson, 1971, article, IMA Journal of Applied Mathematics. Shows that deflation is stable when the roots are removed in increasing order of size with forward deflation, or in decreasing order with backward deflation.
- [Historical development of the Newton-Raphson method](https://doi.org/10.1137/1037125) - Tjalling J. Ypma, 1995, article, SIAM Review. The history of the method from Newton through Raphson to Simpson.

### 3. Polynomial interpolation and the Runge phenomenon

[Read the chapter online](https://math3.tamnd.com/read/c1/interpolation/).

Key ideas: Vandermonde matrix, node polynomial, barycentric formula, divided difference, Newton form, Lebesgue constant, Runge phenomenon, Chebyshev points and 3 more.

- **A Practical Guide to Splines** - Carl de Boor, 2001, book, Springer. The standard book on splines in computation, with the error bounds of cubic spline interpolation.
- [An Introduction to Numerical Analysis](https://doi.org/10.1017/CBO9780511801181) - Endre Süli and David F. Mayers, 2003, book, Cambridge University Press. A first course in numerical analysis with full proofs.
- [Approximation Theory and Approximation Practice](https://doi.org/10.1137/1.9781611975949) - Lloyd N. Trefethen, 2019, book, SIAM. Polynomial approximation and fast quadrature rules.
- [Problems concerning interpolations](https://doi.org/10.1098/rstl.1779.0008) - Edward Waring, 1779, article (free), Philosophical Transactions of the Royal Society of London. Gives the polynomial through given points as a sum of products of the form (x - a)(x - b) ... over their values at the nodes, the formula later named after Lagrange.
- **Über empirische Funktionen und die Interpolation zwischen äquidistanten Ordinaten** - Carl Runge, 1901, article, Zeitschrift für Mathematik und Physik. In German. Shows that the polynomials through equally spaced values of 1/(1 + x^2) on [-5, 5] diverge near the ends. No DOI; checked in zbMATH (JFM 32.0272.02) and in the references of the Wikipedia article on the Runge phenomenon.
- [Contributions to the problem of approximation of equidistant data by analytic functions](https://doi.org/10.1090/qam/15914) - Isaac J. Schoenberg, 1946, article, Quarterly of Applied Mathematics. Part A of the paper that named the spline functions and began their theory.
- [A smoothest curve approximation](https://doi.org/10.2307/2001941) - John C. Holladay, 1957, article, Mathematical Tables and Other Aids to Computation. Proves that the natural cubic spline has the least integral of the squared second derivative among the smooth interpolants.
- [Barycentric Lagrange interpolation](https://doi.org/10.1137/S0036144502417715) - Jean-Paul Berrut and Lloyd N. Trefethen, 2004, article, SIAM Review. The survey that made the barycentric formula the standard way to evaluate an interpolating polynomial, with the weights for Chebyshev points.
- [The numerical stability of barycentric Lagrange interpolation](https://doi.org/10.1093/imanum/24.4.547) - Nicholas J. Higham, 2004, article, IMA Journal of Numerical Analysis. Proves that the first barycentric form is backward stable and the second form forward stable for points with a small Lebesgue constant.

### 4. Best approximation and Chebyshev polynomials

[Read the chapter online](https://math3.tamnd.com/read/c1/best-approximation/).

Key ideas: best approximation from a subspace, Hilbert matrix, orthogonal polynomials, three-term recurrence, Legendre polynomials, minimax approximation, equioscillation theorem, Remez algorithm and 2 more.

- [An Introduction to Numerical Analysis](https://doi.org/10.1017/CBO9780511801181) - Endre Süli and David F. Mayers, 2003, book, Cambridge University Press. A first course in numerical analysis with full proofs.
- [Approximation Theory and Approximation Practice](https://doi.org/10.1137/1.9781611975949) - Lloyd N. Trefethen, 2019, book, SIAM. Polynomial approximation and fast quadrature rules.
- **Théorie des mécanismes connus sous le nom de parallélogrammes** - Pafnuty Chebyshev, 1854, article (free), Mémoires présentés à l'Académie impériale des sciences de St.-Pétersbourg par divers savants. In French. Starts from the design of linkages for steam engines, asks for the polynomial of given degree that deviates least from zero, and finds the polynomials now named after Chebyshev.
- **Die Minkowskische Geometrie und die Annäherung an stetige Funktionen** - Alfred Haar, 1918, article (free), Mathematische Annalen. In German. The condition on a subspace of continuous functions under which every continuous function has exactly one best uniform approximation from it.
- **Sur le calcul effectif des polynomes d'approximation de Tchebichef** - Eugène Remes, 1934, article (free), Comptes rendus hebdomadaires des séances de l'Académie des sciences. In French. The exchange algorithm that computes the polynomial of best uniform approximation by solving for a levelled error on n + 2 points and moving the points to the extremes of the error.
- **A note on the summation of Chebyshev series** - C. W. Clenshaw, 1955, article (free), Mathematical Tables and Other Aids to Computation. The backward recurrence that evaluates a finite Chebyshev series in about 2n operations without forming the powers of x.
- [Ein Beitrag zur Theorie des Legendre'schen Polynoms](https://doi.org/10.1007/BF02418278) - David Hilbert, 1894, article, Acta Mathematica.

### 5. Trigonometric interpolation and the fast Fourier transform

[Read the chapter online](https://math3.tamnd.com/read/c1/trigonometric-fft/).

Key ideas: trigonometric interpolant, aliasing, butterfly, bit-reversal permutation, circular convolution, convolution theorem, zero padding, spectral differentiation and 1 more.

- [Accuracy and Stability of Numerical Algorithms](https://doi.org/10.1137/1.9780898718027) - Nicholas J. Higham, 2002, book, SIAM. Chapter 9 analyses Gaussian elimination with partial pivoting; Chapter 28 collects test matrices, the Hilbert matrix among them.
- [Approximation Theory and Approximation Practice](https://doi.org/10.1137/1.9781611975949) - Lloyd N. Trefethen, 2019, book, SIAM. Polynomial approximation and fast quadrature rules.
- [An algorithm for the machine calculation of complex Fourier series](https://doi.org/10.1090/S0025-5718-1965-0178586-1) - James W. Cooley and John W. Tukey, 1965, article (free), Mathematics of Computation. The fast Fourier transform, in five pages. Free from the AMS site.
- [Schnelle Multiplikation großer Zahlen](https://doi.org/10.1007/BF02242355) - Arnold Schönhage and Volker Strassen, 1971, article, Computing. In German. Multiplies two numbers of n bits in O(n log n log log n) bit operations, with the fast Fourier transform modulo numbers of the form 2^m + 1.
- [Gauss and the history of the fast Fourier transform](https://doi.org/10.1109/MASSP.1984.1162257) - Michael T. Heideman, Don H. Johnson and others, 1984, article, IEEE ASSP Magazine. Finds the fast transform in an unpublished note of Gauss from about 1805, and follows it through the next 160 years.
- [The exponentially convergent trapezoidal rule](https://doi.org/10.1137/130932132) - Lloyd N. Trefethen and J. A. C. Weideman, 2014, article, SIAM Review. The fast convergence of the trapezoidal rule for smooth periodic functions.
- [Integer multiplication in time O(n log n)](https://doi.org/10.4007/annals.2021.193.2.4) - David Harvey and Joris van der Hoeven, 2021, article, Annals of Mathematics. Multiplies two numbers of n bits in O(n log n) bit operations, with transforms in many dimensions. The introduction surveys the history of fast multiplication since Karatsuba.

### 6. Numerical differentiation and quadrature

[Read the chapter online](https://math3.tamnd.com/read/c1/quadrature/).

Key ideas: finite difference, complex step derivative, degree of exactness, Newton-Cotes formula, Peano kernel, Bernoulli numbers, Euler-Maclaurin formula, Gaussian quadrature and 2 more.

- [QUADPACK: A subroutine package for automatic integration](https://doi.org/10.1007/978-3-642-61786-7) - Robert Piessens, Elise de Doncker-Kapenga and others, 1983, book, Springer. The QUADPACK library and its description, with the Gauss-Kronrod pairs, the adaptive strategy and the extrapolation for singular integrands.
- **Methods of Numerical Integration** - Philip J. Davis and Philip Rabinowitz, 1984, book, Academic Press. The standard reference on quadrature, with Newton-Cotes, Gauss and adaptive rules, error theory and many tables. Reprinted by Dover in 2007.
- [Accuracy and Stability of Numerical Algorithms](https://doi.org/10.1137/1.9780898718027) - Nicholas J. Higham, 2002, book, SIAM. Chapter 9 analyses Gaussian elimination with partial pivoting; Chapter 28 collects test matrices, the Hilbert matrix among them.
- [An Introduction to Numerical Analysis](https://doi.org/10.1017/CBO9780511801181) - Endre Süli and David F. Mayers, 2003, book, Cambridge University Press. A first course in numerical analysis with full proofs.
- [Approximation Theory and Approximation Practice](https://doi.org/10.1137/1.9781611975949) - Lloyd N. Trefethen, 2019, book, SIAM. Polynomial approximation and fast quadrature rules.
- [Calculation of Gauss quadrature rules](https://doi.org/10.1090/S0025-5718-69-99647-1) - Gene H. Golub and John H. Welsch, 1969, article (free), Mathematics of Computation. Computes the nodes of a Gauss rule as the eigenvalues of the symmetric tridiagonal Jacobi matrix and the weights from the first components of its eigenvectors.
- [A method for numerical integration on an automatic computer](https://doi.org/10.1007/BF01386223) - C. W. Clenshaw and A. R. Curtis, 1960, article, Numerische Mathematik. Integrates the Chebyshev expansion of the integrand term by term, the rule now called Clenshaw-Curtis quadrature.
- [Numerical differentiation of analytic functions](https://doi.org/10.1137/0704019) - J. N. Lyness and C. B. Moler, 1967, article, SIAM Journal on Numerical Analysis. Derivatives of an analytic function from its values on a circle by the trapezoid rule, with the error analysis and the choice of the radius.
- [Using complex variables to estimate derivatives of real functions](https://doi.org/10.1137/S003614459631241X) - William Squire and George Trapp, 1998, article, SIAM Review. The complex step derivative Im f(x + ih)/h, which has no subtractive cancellation, with examples.
- [Adaptive quadrature, revisited](https://doi.org/10.1023/A:1022318402393) - Walter Gander and Walter Gautschi, 2000, article, BIT Numerical Mathematics. Shows how simple adaptive Simpson and Lobatto codes fail, and gives robust versions with a global stopping test.
- [Is Gauss quadrature better than Clenshaw-Curtis?](https://doi.org/10.1137/060659831) - Lloyd N. Trefethen, 2008, article, SIAM Review. Compares Gauss and Clenshaw-Curtis quadrature and shows that for most functions they converge at about the same rate, with the reason in terms of rational approximation.

### 7. Direct methods for linear systems

[Read the chapter online](https://math3.tamnd.com/read/c1/direct-methods/).

Key ideas: forward substitution, complete pivoting, pivot growth factor, iterative refinement, band matrix, tridiagonal matrix, Thomas algorithm, strictly diagonally dominant and 2 more.

- [Numerical Methods for Least Squares Problems](https://doi.org/10.1137/1.9781611971484) - Åke Björck, 1996, book, SIAM. The standard reference on the computation of least squares solutions; Chapter 1 gives the sensitivity of the problem and Chapter 2 compares the normal equations with QR.
- [Numerical Linear Algebra](https://doi.org/10.1137/1.9780898719574) - Lloyd N. Trefethen and David Bau III, 1997, book, SIAM. Lecture 20 counts the operations of Gaussian elimination; Lectures 21 and 22 treat pivoting and its stability.
- [Accuracy and Stability of Numerical Algorithms](https://doi.org/10.1137/1.9780898718027) - Nicholas J. Higham, 2002, book, SIAM. Chapter 9 analyses Gaussian elimination with partial pivoting; Chapter 28 collects test matrices, the Hilbert matrix among them.
- **Matrix Computations** - Gene H. Golub and Charles F. Van Loan, 2013, book, Johns Hopkins University Press. Section 1.3 treats block matrices and Section 1.5 locality of memory; Chapter 3 treats LU factorization, and Section 4.3 banded systems.
- [Rounding Errors in Algebraic Processes](https://doi.org/10.1137/1.9781611977523) - J. H. Wilkinson, 2023, book, SIAM. The first book on backward error analysis, first published by Prentice-Hall in 1963 and reprinted by SIAM.
- [Numerical inverting of matrices of high order](https://doi.org/10.1090/S0002-9904-1947-08909-6) - John von Neumann and H. H. Goldstine, 1947, article (free), Bulletin of the American Mathematical Society. The first long error analysis of elimination in fixed point arithmetic, for symmetric positive definite matrices; it introduces the condition number in its modern sense.
- [Rounding-off errors in matrix processes](https://doi.org/10.1093/qjmam/1.1.287) - Alan M. Turing, 1948, article, The Quarterly Journal of Mechanics and Applied Mathematics. Studies the errors of elimination on a computer, and writes elimination as the factorization of a matrix into a lower and an upper triangular matrix.
- [The elimination form of the inverse and its application to linear programming](https://doi.org/10.1287/mnsc.3.3.255) - Harry M. Markowitz, 1957, article, Management Science. Chooses the pivots of sparse elimination to keep the product of the row and column counts small, the first ordering rule against fill-in.
- [Jordan-Elimination und Ausgleichung nach kleinsten Quadraten](https://doi.org/10.1007/BF01386022) - Peter Läuchli, 1961, article, Numerische Mathematik. Gives the example of a least squares problem whose normal equations are singular in floating point although the matrix has full rank.
- [The use of linear graphs in Gauss elimination](https://doi.org/10.1137/1003021) - Seymour Parter, 1961, article, SIAM Review. Describes elimination on a symmetric matrix as the removal of vertices from its graph, with the neighbours of each removed vertex joined to each other.
- [Error analysis of direct methods of matrix inversion](https://doi.org/10.1145/321075.321076) - J. H. Wilkinson, 1961, article, Journal of the ACM. The backward error analysis of Gaussian elimination, with the growth factor and the bound 2^(n-1) for partial pivoting.
- [Numerical methods for solving linear least squares problems](https://doi.org/10.1007/BF01436075) - G. Golub, 1965, article, Numerische Mathematik. Solves the linear least squares problem with an orthogonal triangularization of the matrix by Householder transformations, without the matrix of the normal equations.
- [Iterative refinement in floating point](https://doi.org/10.1145/321386.321394) - Cleve B. Moler, 1967, article, Journal of the ACM. Proves that iterative refinement with residuals in double precision converges to the solution rounded to working precision when the matrix is not too ill conditioned.
- [Direct solutions of sparse network equations by optimally ordered triangular factorization](https://doi.org/10.1109/PROC.1967.6011) - W. F. Tinney and J. W. Walker, 1967, article, Proceedings of the IEEE. Orders the equations of power networks for sparse elimination; its second scheme is the minimum degree order.

### 8. Iterative methods for linear systems

[Read the chapter online](https://math3.tamnd.com/read/c1/iterative-methods/).

Key ideas: discrete Laplacian, splitting, Jacobi iteration, Gauss-Seidel iteration, successive over-relaxation, preconditioner, GMRES.

- [Iterative Methods for Solving Linear Systems](https://doi.org/10.1137/1.9781611970937) - Anne Greenbaum, 1997, book, SIAM. A short book on Krylov methods, with the convergence theory of CG and GMRES and the behaviour of CG in finite precision.
- [Numerical Linear Algebra](https://doi.org/10.1137/1.9780898719574) - Lloyd N. Trefethen and David Bau III, 1997, book, SIAM. Lecture 20 counts the operations of Gaussian elimination; Lectures 21 and 22 treat pivoting and its stability.
- [Matrix Iterative Analysis](https://doi.org/10.1007/978-3-642-05156-2) - Richard S. Varga, 2000, book, Springer. The classical theory of splittings, of Jacobi, Gauss-Seidel and SOR, and of nonnegative matrices. The first edition appeared in 1962.
- [Iterative Methods for Sparse Linear Systems](https://doi.org/10.1137/1.9780898718003) - Yousef Saad, 2003, book, SIAM. Splittings, Krylov methods (CG, GMRES and their relatives) and preconditioners, with incomplete factorizations, written for practice.
- **Matrix Computations** - Gene H. Golub and Charles F. Van Loan, 2013, book, Johns Hopkins University Press. Section 1.3 treats block matrices and Section 1.5 locality of memory; Chapter 3 treats LU factorization, and Section 4.3 banded systems.
- [The approximate arithmetical solution by finite differences of physical problems involving differential equations, with an application to the stresses in a masonry dam](https://doi.org/10.1098/rsta.1911.0009) - Lewis Fry Richardson, 1911, article (free), Philosophical Transactions of the Royal Society of London. Series A. The first use of Richardson extrapolation.
- [Functional analysis and applied mathematics](https://www.mathnet.ru/eng/rm8775) - Leonid V. Kantorovich, 1948, article (free), Uspekhi Matematicheskikh Nauk. In Russian. A long survey of numerical methods in the language of functional analysis. It contains the theorem on Newton's method that now bears Kantorovich's name; Ortega and Rheinboldt give it in English.
- [On the convergence of the classical iterative method of solving linear simultaneous equations](https://doi.org/10.1214/aoms/1177729998) - Edgar Reich, 1949, article (free), The Annals of Mathematical Statistics. Proves that the Gauss-Seidel iteration converges for every symmetric matrix with positive diagonal that is positive definite.
- [Methods of conjugate gradients for solving linear systems](https://doi.org/10.6028/jres.049.044) - Magnus R. Hestenes and Eduard Stiefel, 1952, article (free), Journal of Research of the National Bureau of Standards. The method of conjugate gradients for a symmetric positive definite system.
- [Iterative methods for solving partial difference equations of elliptic type](https://doi.org/10.1090/S0002-9947-1954-0059635-7) - David M. Young, 1954, article (free), Transactions of the American Mathematical Society. The paper from Young's 1950 thesis. It defines consistently ordered matrices, proves the relation between the eigenvalues of the Jacobi and the SOR matrices, and finds the optimal relaxation parameter.
- [An iterative solution method for linear systems of which the coefficient matrix is a symmetric M-matrix](https://doi.org/10.1090/S0025-5718-1977-0438681-4) - J. A. Meijerink and H. A. van der Vorst, 1977, article (free), Mathematics of Computation. Incomplete Cholesky factorizations as preconditioners for conjugate gradients, with a proof that they exist for M-matrices.
- [Ueber eine neue Auflösungsart der bei der Methode der kleinsten Quadrate vorkommenden lineären Gleichungen](https://doi.org/10.1002/asna.18450222002) - Carl Gustav Jacob Jacobi, 1845, article, Astronomische Nachrichten. In German. Solves the normal equations of least squares by iteration. A rotation first makes the diagonal large, and then each step solves each equation for its diagonal unknown.
- **Über ein Verfahren, die Gleichungen, auf welche die Methode der kleinsten Quadrate führt, sowie lineäre Gleichungen überhaupt, durch successive Annäherung aufzulösen** - Ludwig Seidel, 1874, article, Abhandlungen der Mathematisch-Physikalischen Classe der Königlich Bayerischen Akademie der Wissenschaften. In German. Solves the normal equations of least squares by updating one unknown at a time with the newest values of the others, the method now called Gauss-Seidel.
- [Convergence rates of iterative treatments of partial differential equations](https://doi.org/10.2307/2002770) - Stanley P. Frankel, 1950, article, Mathematical Tables and Other Aids to Computation. Compares the rates of the Jacobi, the Gauss-Seidel and the extrapolated Liebmann (over-relaxed) methods on the Laplace equation, and finds the optimal parameter for the model problem.
- **On the linear iteration procedures for symmetric matrices** - Alexander M. Ostrowski, 1954, article, Rendiconti di Matematica e delle sue Applicazioni. Extends the theorem of Reich to successive over-relaxation with 0 < omega < 2. Reprinted in Ostrowski's Collected Mathematical Papers, Birkhäuser, 1983 (doi 10.1007/978-3-0348-9355-8_16).
- [GMRES: a generalized minimal residual algorithm for solving nonsymmetric linear systems](https://doi.org/10.1137/0907058) - Youcef Saad and Martin H. Schultz, 1986, article, SIAM Journal on Scientific and Statistical Computing. The GMRES method, which minimizes the residual over a Krylov subspace built by the Arnoldi process.
- [The Lanczos and conjugate gradient algorithms in finite precision arithmetic](https://doi.org/10.1017/S096249290626001X) - Gérard Meurant and Zdeněk Strakoš, 2006, article, Acta Numerica. A survey of what rounding does to the Lanczos and the conjugate gradient methods, the loss of orthogonality and the delay of convergence.
- **Gauss-Seidel methods of solving large systems of linear equations** - William Kahan, 1958, thesis, University of Toronto. PhD thesis. Among other results it shows that the SOR matrix has spectral radius at least the absolute value of omega - 1.

### 9. A first look at eigenvalue computation

[Read the chapter online](https://math3.tamnd.com/read/c1/eigenvalue-computation/).

Key ideas: condition number of an eigenvalue, power method, inverse iteration, Rayleigh quotient iteration, simultaneous iteration, deflation, Wilkinson shift, Sturm sequence and 1 more.

- **The Algebraic Eigenvalue Problem** - J. H. Wilkinson, 1965, book, Clarendon Press. The error analysis of the methods for eigenvalues, with the shift that is now named after Wilkinson.
- [Numerical Linear Algebra](https://doi.org/10.1137/1.9780898719574) - Lloyd N. Trefethen and David Bau III, 1997, book, SIAM. Lecture 20 counts the operations of Gaussian elimination; Lectures 21 and 22 treat pivoting and its stability.
- [The Symmetric Eigenvalue Problem](https://doi.org/10.1137/1.9781611971163) - Beresford N. Parlett, 1998, book, SIAM. A reprint of the book of 1980. The standard account of the methods for symmetric matrices, with the Rayleigh quotient iteration, Sturm bisection, the QL and QR algorithms and the Lanczos method.
- **Matrix Computations** - Gene H. Golub and Charles F. Van Loan, 2013, book, Johns Hopkins University Press. Section 1.3 treats block matrices and Section 1.5 locality of memory; Chapter 3 treats LU factorization, and Section 4.3 banded systems.
- [Über ein leichtes Verfahren die in der Theorie der Säcularstörungen vorkommenden Gleichungen numerisch aufzulösen](https://doi.org/10.1515/crll.1846.30.51) - Carl Gustav Jacob Jacobi, 1846, article (free), Journal für die reine und angewandte Mathematik. The rotation method for the eigenvalues of a symmetric matrix, applied to the orbits of the planets.
- [Calculation of Gauss quadrature rules](https://doi.org/10.1090/S0025-5718-69-99647-1) - Gene H. Golub and John H. Welsch, 1969, article (free), Mathematics of Computation. Computes the nodes of a Gauss rule as the eigenvalues of the symmetric tridiagonal Jacobi matrix and the weights from the first components of its eigenvectors.
- [Polynomial roots from companion matrix eigenvalues](https://doi.org/10.1090/S0025-5718-1995-1262279-2) - Alan Edelman and H. Murakami, 1995, article (free), Mathematics of Computation. Shows that the roots found by the QR algorithm on the companion matrix are the exact roots of a polynomial with slightly changed coefficients.
- [Praktische Verfahren der Gleichungsauflösung](https://doi.org/10.1002/zamm.19290090105) - Richard von Mises and Hilda Pollaczek-Geiringer, 1929, article, Zeitschrift für Angewandte Mathematik und Mechanik. Practical methods to solve equations, among them the iteration of a matrix on a vector that finds the eigenvalue of largest size, the power method of Section 8.8.
- [On the convergence of the Rayleigh quotient iteration for the computation of the characteristic roots and vectors. I](https://doi.org/10.1007/BF00298007) - Alexander M. Ostrowski, 1957, article, Archive for Rational Mechanics and Analysis. The first paper of a series of six; it proves that the Rayleigh quotient iteration converges cubically for a symmetric matrix.
- [Unitary triangularization of a nonsymmetric matrix](https://doi.org/10.1145/320941.320947) - Alston S. Householder, 1958, article, Journal of the ACM. Triangularizes a matrix by reflections, with at most 2(N - 1) square roots for a matrix of order N; the QR factorization of Section 10.7.
- [Norms and exclusion theorems](https://doi.org/10.1007/BF01386217) - Friedrich L. Bauer and C. T. Fike, 1960, article, Numerische Mathematik. The bound kappa(V) times the norm of E for the eigenvalues of a perturbed diagonalizable matrix.
- [The QR transformation: a unitary analogue to the LR transformation, Part 1](https://doi.org/10.1093/comjnl/4.3.265) - J. G. F. Francis, 1961, article, The Computer Journal. The QR algorithm with shifts, run on a Hessenberg matrix.
- [The colleague matrix, a Chebyshev analogue of the companion matrix](https://doi.org/10.1093/qmath/12.1.61) - I. J. Good, 1961, article, The Quarterly Journal of Mathematics. A matrix whose eigenvalues are the roots of a polynomial written in the Chebyshev basis.
- [The QR transformation, Part 2](https://doi.org/10.1093/comjnl/4.4.332) - J. G. F. Francis, 1962, article, The Computer Journal. The implicit double shift, which finds pairs of complex eigenvalues of a real matrix in real arithmetic.
- [On some algorithms for the solution of the complete eigenvalue problem](https://doi.org/10.1016/0041-5553(63)90168-X) - Vera N. Kublanovskaya, 1962, article, USSR Computational Mathematics and Mathematical Physics. The QR algorithm, found independently of Francis; the Russian original appeared in 1961.
- [Global convergence of tridiagonal QR algorithm with origin shifts](https://doi.org/10.1016/0024-3795(68)90017-7) - J. H. Wilkinson, 1968, article, Linear Algebra and its Applications. Proves that the QR algorithm with the Wilkinson shift converges for every symmetric tridiagonal matrix.

### 10. One-step methods for ODEs: Euler and Runge-Kutta

[Read the chapter online](https://math3.tamnd.com/read/c1/one-step-methods/).

Key ideas: one-step method, local truncation error, global error, consistent method, order of a method, convergent method, discrete Gronwall lemma, Taylor method and 7 more.

- [Institutionum calculi integralis volumen primum](https://scholarlycommons.pacific.edu/euler-works/342/) - Leonhard Euler, 1768, book (free), Academia Imperialis Scientiarum. In Latin. Eneström number E342. The second section treats differential equations of first order, with a chapter on their integration by multipliers, the integrating factors.
- [Solving Ordinary Differential Equations I: Nonstiff Problems](https://doi.org/10.1007/978-3-540-78862-1) - Ernst Hairer, Syvert P. Nørsett and others, 1993, book, Springer. Chapter I gives the classical theory of differential equations with much of its history, including the Euler polygons and the existence theorems. Chapter II treats the methods of Runge and Kutta and their errors.
- [An Introduction to Numerical Analysis](https://doi.org/10.1017/CBO9780511801181) - Endre Süli and David F. Mayers, 2003, book, Cambridge University Press. A first course in numerical analysis with full proofs.
- [Geometric Numerical Integration: Structure-Preserving Algorithms for Ordinary Differential Equations](https://doi.org/10.1007/3-540-30666-8) - Ernst Hairer, Christian Lubich and others, 2006, book, Springer. Methods that keep a structure of the equation, such as symplectic methods for Hamiltonian systems, and their long-time behaviour by backward error analysis.
- [Evaluating Derivatives: Principles and Techniques of Algorithmic Differentiation](https://doi.org/10.1137/1.9780898717761) - Andreas Griewank and Andrea Walther, 2008, book, Society for Industrial and Applied Mathematics. Automatic differentiation in the forward and the reverse mode; Chapter 13 computes Taylor coefficients of the solution of a differential equation.
- [A First Course in the Numerical Analysis of Differential Equations](https://doi.org/10.1017/CBO9780511995569) - Arieh Iserles, 2009, book, Cambridge University Press. A short course on methods for ordinary and partial differential equations; Chapters 1 to 4 treat Euler, multistep and Runge-Kutta methods and stiffness.
- [Numerical Methods for Ordinary Differential Equations](https://doi.org/10.1002/9781119121534) - John C. Butcher, 2016, book, Wiley. Chapter 3 treats Runge-Kutta methods, with the order conditions from rooted trees and the barriers on the order of explicit methods.
- [Mémoire sur la théorie des équations aux dérivées partielles et la méthode des approximations successives](http://www.numdam.org/item/JMPA_1890_4_6__145_0/) - Émile Picard, 1890, article (free), Journal de Mathématiques Pures et Appliquées. In French. Volume 6 of the fourth series. Introduces the method of successive approximations, in which each approximation is the integral of the right side along the one before, and uses it to prove that solutions exist.
- [Sur l'application de la méthode des approximations successives aux équations différentielles ordinaires du premier ordre](https://archive.org/details/comptes-rendus-hebdomadaires-academie-des-sciences_1894-02-26_118_9) - Ernst Lindelöf, 1894, article (free), Comptes rendus hebdomadaires des séances de l'Académie des sciences. In French. A short note that applies the successive approximations of Picard to an equation of first order. Picard proved convergence for |x| less than the least of a, b/M and 1/k, with k the Lipschitz constant; Lindelöf shows that the bound 1/k can be dropped, so that the iterates converge on a larger interval. A footnote adds that Ivar Bendixson had found the same result in 1893.
- **Beitrag zur näherungsweisen Integration totaler Differentialgleichungen** - Wilhelm Kutta, 1901, article (free), Zeitschrift für Mathematik und Physik. In German. Derives the conditions for the methods with several slopes in a step up to order 4, and gives the classical method of order 4.
- [De explicatione per series trigonometricas instituenda functionum unius variabilis arbitrariarum, et praecipue earum, quae per variabilis spatium finitum valorum maximorum et minimorum numerum habent infinitum, disquisitio](https://doi.org/10.1515/crll.1864.63.296) - Rudolf Lipschitz, 1864, article, Journal für die reine und angewandte Mathematik. In Latin. A study of the convergence of Fourier series. It proves convergence for functions with a bound of the form |f(x + h) - f(x)| ≤ B h^α, which is the condition now named after Lipschitz when α = 1 and after Hölder for other α.
- [Ueber die numerische Auflösung von Differentialgleichungen](https://doi.org/10.1007/BF01446807) - Carl Runge, 1895, article, Mathematische Annalen. In German. Extends the midpoint and trapezoidal rules of quadrature to differential equations, with slopes taken at points inside the step.
- [Note on the derivatives with respect to a parameter of the solutions of a system of differential equations](https://doi.org/10.2307/1967124) - Thomas Hakon Grönwall, 1919, article, Annals of Mathematics. Proves the inequality that now carries the name of Grönwall, and uses it to show that the solutions of a system depend smoothly on a parameter.
- [Coefficients for the study of Runge-Kutta integration processes](https://doi.org/10.1017/S1446788700027932) - John C. Butcher, 1963, article, Journal of the Australian Mathematical Society. Writes the order conditions of Runge-Kutta methods with rooted trees, one condition for each tree.
- [On Runge-Kutta processes of high order](https://doi.org/10.1017/S1446788700023387) - John C. Butcher, 1964, article, Journal of the Australian Mathematical Society. Proves that an explicit Runge-Kutta method of order 5 needs at least 6 stages.
- [A family of embedded Runge-Kutta formulae](https://doi.org/10.1016/0771-050X(80)90013-3) - John R. Dormand and Peter J. Prince, 1980, article, Journal of Computational and Applied Mathematics. Gives embedded pairs of Runge-Kutta methods, with a method of order 5 for the step and one of order 4 for the estimate of the error.

### 11. Linear multistep methods and Dahlquist's equivalence theorem

[Read the chapter online](https://math3.tamnd.com/read/c1/multistep-methods/).

Key ideas: Adams-Bashforth method, Adams-Moulton method, predictor-corrector method, linear multistep method, characteristic polynomials of a multistep method, error constant, backward differentiation formula, linear difference equation and 4 more.

- **An Attempt to Test the Theories of Capillary Action by Comparing the Theoretical and Measured Forms of Drops of Fluid** - Francis Bashforth and John Couch Adams, 1883, book (free), Cambridge University Press. A study of the shape of drops. In it Adams explains the explicit multistep formulas, now called the Adams-Bashforth methods, which he used to integrate the equation of the drop profile.
- **New Methods in Exterior Ballistics** - Forest Ray Moulton, 1926, book, University of Chicago Press. Computes the paths of shells with the implicit Adams formulas, used as correctors after a step of the explicit formulas, the start of predictor-corrector methods.
- **Discrete Variable Methods in Ordinary Differential Equations** - Peter Henrici, 1962, book, Wiley. The first book to give the theory of Dahlquist in full, with the error analysis of multistep methods, the root condition and the propagation of rounding errors.
- **Numerical Initial Value Problems in Ordinary Differential Equations** - C. William Gear, 1971, book, Prentice-Hall. Describes multistep codes that change both the step and the order, among them the program DIFSUB with the Adams methods for nonstiff and the backward differentiation formulas for stiff problems.
- [Solving Ordinary Differential Equations I: Nonstiff Problems](https://doi.org/10.1007/978-3-540-78862-1) - Ernst Hairer, Syvert P. Nørsett and others, 1993, book, Springer. Chapter I gives the classical theory of differential equations with much of its history, including the Euler polygons and the existence theorems. Chapter II treats the methods of Runge and Kutta and their errors.
- [An Introduction to Numerical Analysis](https://doi.org/10.1017/CBO9780511801181) - Endre Süli and David F. Mayers, 2003, book, Cambridge University Press. A first course in numerical analysis with full proofs.
- [A First Course in the Numerical Analysis of Differential Equations](https://doi.org/10.1017/CBO9780511995569) - Arieh Iserles, 2009, book, Cambridge University Press. A short course on methods for ordinary and partial differential equations; Chapters 1 to 4 treat Euler, multistep and Runge-Kutta methods and stiffness.
- [Numerical Methods for Ordinary Differential Equations](https://doi.org/10.1002/9781119121534) - John C. Butcher, 2016, book, Wiley. Chapter 3 treats Runge-Kutta methods, with the order conditions from rooted trees and the barriers on the order of explicit methods.
- [Integration of stiff equations](https://doi.org/10.1073/pnas.38.3.235) - C. F. Curtiss and J. O. Hirschfelder, 1952, article (free), Proceedings of the National Academy of Sciences. Names stiff equations, from problems of chemical kinetics, and proposes the backward differentiation formulas for them.
- [Convergence and stability in the numerical integration of ordinary differential equations](https://doi.org/10.7146/math.scand.a-10454) - Germund Dahlquist, 1956, article (free), Mathematica Scandinavica. Defines the stability of a linear multistep method by the roots of its first characteristic polynomial, proves that consistency and stability together are equivalent to convergence, and proves that a stable k-step method has order at most k + 2.
- [On the instability of high order backward-difference multistep methods](https://doi.org/10.1007/BF01932670) - Colin W. Cryer, 1972, article, BIT Numerical Mathematics. Proves that the backward differentiation formulas with k steps are not zero-stable for k at least 7.

### 12. Stiffness, stability regions and the second Dahlquist barrier

[Read the chapter online](https://math3.tamnd.com/read/c1/stiffness/).

Key ideas: stiff, test equation, stability function, region of absolute stability, boundary locus, A-stable, L-stable, A(α)-stable and 5 more.

- **Numerical Initial Value Problems in Ordinary Differential Equations** - C. William Gear, 1971, book, Prentice-Hall. Describes multistep codes that change both the step and the order, among them the program DIFSUB with the Adams methods for nonstiff and the backward differentiation formulas for stiff problems.
- [Solving Ordinary Differential Equations I: Nonstiff Problems](https://doi.org/10.1007/978-3-540-78862-1) - Ernst Hairer, Syvert P. Nørsett and others, 1993, book, Springer. Chapter I gives the classical theory of differential equations with much of its history, including the Euler polygons and the existence theorems. Chapter II treats the methods of Runge and Kutta and their errors.
- [Solving Ordinary Differential Equations II: Stiff and Differential-Algebraic Problems](https://doi.org/10.1007/978-3-642-05221-7) - Ernst Hairer and Gerhard Wanner, 1996, book, Springer. The standard reference on stiff problems. Chapter IV treats stability functions, A-stability and implicit Runge-Kutta methods, among them the Radau IIA methods and the code Radau5. Chapter V treats multistep methods for stiff problems, with the second Dahlquist barrier and the BDF codes.
- [An Introduction to Numerical Analysis](https://doi.org/10.1017/CBO9780511801181) - Endre Süli and David F. Mayers, 2003, book, Cambridge University Press. A first course in numerical analysis with full proofs.
- [A First Course in the Numerical Analysis of Differential Equations](https://doi.org/10.1017/CBO9780511995569) - Arieh Iserles, 2009, book, Cambridge University Press. A short course on methods for ordinary and partial differential equations; Chapters 1 to 4 treat Euler, multistep and Runge-Kutta methods and stiffness.
- [Numerical Methods for Ordinary Differential Equations](https://doi.org/10.1002/9781119121534) - John C. Butcher, 2016, book, Wiley. Chapter 3 treats Runge-Kutta methods, with the order conditions from rooted trees and the barriers on the order of explicit methods.
- [Integration of stiff equations](https://doi.org/10.1073/pnas.38.3.235) - C. F. Curtiss and J. O. Hirschfelder, 1952, article (free), Proceedings of the National Academy of Sciences. Names stiff equations, from problems of chemical kinetics, and proposes the backward differentiation formulas for them.
- [Implicit Runge-Kutta processes](https://doi.org/10.1090/S0025-5718-1964-0159424-9) - John C. Butcher, 1964, article (free), Mathematics of Computation. Introduces implicit Runge-Kutta methods, among them the methods with the Gauss points as nodes, which have the order 2s with s stages.
- [A special stability problem for linear multistep methods](https://doi.org/10.1007/BF01963532) - Germund Dahlquist, 1963, article, BIT Numerical Mathematics. Defines A-stability and proves that an A-stable linear multistep method has order at most 2, and that the trapezoidal rule has the smallest error constant among the A-stable methods of order 2.
- **The solution of a set of reaction rate equations** - H. H. Robertson, 1966, chapter, Numerical Analysis: An Introduction. Gives the system of three reaction rate equations with the rate constants 0.04, 10^4 and 3 · 10^7 that became a standard test problem for stiff solvers.
- [A note on unconditionally stable linear multistep methods](https://doi.org/10.1007/BF01934126) - Olof B. Widlund, 1967, article, BIT Numerical Mathematics. Introduces A(α)-stability, a weaker form of A-stability that allows multistep methods of higher order.
- [Order stars and stability theorems](https://doi.org/10.1007/BF01932026) - Gerhard Wanner, Ernst Hairer and others, 1978, article, BIT Numerical Mathematics. Introduces order stars, the sets where a stability function is larger or smaller in size than the exponential, and uses them to prove stability barriers, among them a new proof of the second Dahlquist barrier.

## Courses

- [18.330 Introduction to Numerical Analysis](https://ocw.mit.edu/courses/18-330-introduction-to-numerical-analysis-spring-2012/) - MIT OpenCourseWare, Laurent Demanet, Spring 2012, notes, problems (free). Lecture notes and problem sets on nonlinear equations, interpolation, quadrature, methods for ordinary differential equations, Fourier analysis and spectral methods.
- [18.330 Introduction to Numerical Analysis](https://ocw.mit.edu/courses/18-330-introduction-to-numerical-analysis-spring-2004/) - MIT OpenCourseWare, Alar Toomre, Spring 2004, notes, problems (free). Lecture notes and problem sets in five units on root finding, quadrature, initial value problems, direct methods for linear systems, and iterative methods and eigenvalues.

## People

The people whose works this volume cites most, and the people chosen for it.

- [Alexander M. Ostrowski](https://mathshistory.st-andrews.ac.uk/Biographies/Ostrowski/) - 1893 to 1986, Valuation theory and numerical analysis. Proved that each absolute value on the rationals is trivial, real or p-adic, built the general theory of valuations, and studied iterative methods for matrices. Volumes: [A17](../volumes/A17-matrix-analysis.md), [N2](../volumes/N2-multivariable-calculus.md), [N3](../volumes/N3-real-analysis.md), [T2](../volumes/T2-algebraic-number-theory.md), [T5](../volumes/T5-local-fields.md), [C1](../volumes/C1-numerical-analysis.md), [C3](../volumes/C3-numerical-linear-algebra.md). Cited works: 8.
- [Alan M. Turing](https://mathshistory.st-andrews.ac.uk/Biographies/Turing/) - 1912 to 1954, Computability and computer science. Defined the Turing machine and the computable numbers in his 1936 paper on the Entscheidungsproblem, the model of computation that the computability and algorithm volumes start from. Volumes: [F2](../volumes/F2-logic.md), [F5](../volumes/F5-computability.md), [F7](../volumes/F7-type-theory.md), [D12](../volumes/D12-algorithms.md), [C1](../volumes/C1-numerical-analysis.md), [C3](../volumes/C3-numerical-linear-algebra.md). Cited works: 4.
- [Pafnuty Chebyshev](https://mathshistory.st-andrews.ac.uk/Biographies/Chebyshev/) - 1821 to 1894, Number theory, probability and approximation. Bounded the number of primes up to x between two multiples of x over log x, proved Bertrand's postulate, and found the polynomials of least deviation that carry his name. Volumes: [S22](../volumes/S22-statistics.md), [N3](../volumes/N3-real-analysis.md), [N23](../volumes/N23-special-functions-asymptotics-approximation.md), [G3](../volumes/G3-curves-and-surfaces.md), [T1](../volumes/T1-elementary-number-theory.md), [T8](../volumes/T8-diophantine-approximation.md), [D1](../volumes/D1-discrete-mathematics.md), [P1](../volumes/P1-probability.md) and 2 more. Cited works: 4.
- [James H. Wilkinson](https://mathshistory.st-andrews.ac.uk/Biographies/Wilkinson/) - 1919 to 1986, Numerical linear algebra and rounding error analysis. Developed backward error analysis in Rounding Errors in Algebraic Processes and The Algebraic Eigenvalue Problem, and showed how ill-conditioned the zeros of polynomials can be. Volumes: [A2](../volumes/A2-advanced-linear-algebra.md), [C1](../volumes/C1-numerical-analysis.md), [C3](../volumes/C3-numerical-linear-algebra.md). Cited works: 8.
- [Lloyd N. Trefethen](https://people.maths.ox.ac.uk/trefethen/) - Numerical analysis and approximation theory. Wrote Numerical Linear Algebra with Bau and Approximation Theory and Approximation Practice, and studied pseudospectra, barycentric interpolation and the trapezoidal rule that the C1 and C3 volumes use. Volumes: [A1](../volumes/A1-linear-algebra.md), [A2](../volumes/A2-advanced-linear-algebra.md), [N1](../volumes/N1-calculus.md), [N3](../volumes/N3-real-analysis.md), [N5](../volumes/N5-complex-analysis.md), [N8](../volumes/N8-fourier-analysis.md), [N23](../volumes/N23-special-functions-asymptotics-approximation.md), [N24](../volumes/N24-integral-equations.md) and 4 more. Cited works: 15.
- [Ernst Hairer](https://www.unige.ch/~hairer/) - Numerical solution of differential equations. Wrote Solving Ordinary Differential Equations I with Nørsett and Wanner, volume II on stiff problems with Wanner, and Geometric Numerical Integration with Lubich and Wanner, sources for the C1 volume. Volumes: [S24](../volumes/S24-precalculus.md), [N1](../volumes/N1-calculus.md), [N4](../volumes/N4-ordinary-differential-equations.md), [C1](../volumes/C1-numerical-analysis.md), [C8](../volumes/C8-classical-mechanics.md). Cited works: 5.
- [Gerhard Wanner](https://www.unige.ch/~wanner/) - Born 1942, Numerical solution of differential equations. Wrote Solving Ordinary Differential Equations I and II and Geometric Numerical Integration with Hairer, introduced order stars to prove stability theorems, and wrote Analysis by Its History. Volumes: [S24](../volumes/S24-precalculus.md), [N1](../volumes/N1-calculus.md), [N4](../volumes/N4-ordinary-differential-equations.md), [C1](../volumes/C1-numerical-analysis.md), [C8](../volumes/C8-classical-mechanics.md). Cited works: 5.
- **John C. Butcher** - Volumes: [C1](../volumes/C1-numerical-analysis.md). Cited works: 4.
- [Gene H. Golub](https://mathshistory.st-andrews.ac.uk/Biographies/Golub/) - 1932 to 2007, Numerical linear algebra. Gave with Kahan the bidiagonalization method that computes the singular value decomposition, and wrote Matrix Computations with Van Loan, a source of the C3 volume. Volumes: [A1](../volumes/A1-linear-algebra.md), [A2](../volumes/A2-advanced-linear-algebra.md), [N12](../volumes/N12-spectral-theory.md), [N23](../volumes/N23-special-functions-asymptotics-approximation.md), [P2](../volumes/P2-statistics.md), [C1](../volumes/C1-numerical-analysis.md), [C3](../volumes/C3-numerical-linear-algebra.md), [C4](../volumes/C4-optimization.md) and 2 more. Cited works: 16.
- **C. W. Clenshaw** - Volumes: [C1](../volumes/C1-numerical-analysis.md). Cited works: 2.
- [Carl Gustav Jacob Jacobi](https://mathshistory.st-andrews.ac.uk/Biographies/Jacobi/) - 1804 to 1851, Elliptic functions, determinants and mechanics. Built the theory of elliptic functions and theta functions, and studied the functional determinant that carries his name in the change of variables formula. Volumes: [A1](../volumes/A1-linear-algebra.md), [N2](../volumes/N2-multivariable-calculus.md), [N3](../volumes/N3-real-analysis.md), [N5](../volumes/N5-complex-analysis.md), [N6](../volumes/N6-measure.md), [N8](../volumes/N8-fourier-analysis.md), [G4](../volumes/G4-manifolds.md), [G6](../volumes/G6-riemann-surfaces.md) and 9 more. Cited works: 12.
- **Carl Runge** - Volumes: [N4](../volumes/N4-ordinary-differential-equations.md), [N24](../volumes/N24-integral-equations.md), [C1](../volumes/C1-numerical-analysis.md). Cited works: 2.

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [Integer multiplication in time O(n log n)](https://doi.org/10.4007/annals.2021.193.2.4) - David Harvey and Joris van der Hoeven, 2021, article, Annals of Mathematics. Multiplies two numbers of n bits in O(n log n) bit operations, with transforms in many dimensions. The introduction surveys the history of fast multiplication since Karatsuba.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/ODE` (Gronwall, discrete Gronwall, Picard-Lindelöf), `Mathlib/Analysis/Calculus/Taylor.lean`, `Mathlib/LinearAlgebra/Lagrange.lean`, `Mathlib/MeasureTheory/Integral/IntervalIntegral/TrapezoidalRule.lean`, `Mathlib/Dynamics/Newton.lean`, `Mathlib/Analysis/SpecialFunctions/Trigonometric/Chebyshev`; no Runge-Kutta or multistep methods.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `90b7cc1`, 1 January 2027, release v0.1.98. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
