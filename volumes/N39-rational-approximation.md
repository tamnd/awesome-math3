# N39 Rational Approximation

This page in Vietnamese: [Tiếng Việt](../vi/volumes/N39-rational-approximation.md).

[Awesome Math 3.0](../README.md) / [Analysis](../shelves/N-analysis.md) / N39

Research. Status: planned. Size: 350 pages.

## Before and after

Read first: [N23 Special Functions, Asymptotics and Approximation](../volumes/N23-special-functions-asymptotics-approximation.md), [N29 Geometric Function Theory](../volumes/N29-geometric-function-theory.md).

## Why read it

Polynomials approximate |x| slowly, but rational functions approximate it with an error that falls like e^{-c√n}. This gap, found by Newman in 1964, is the reason rational functions now drive fast algorithms for PDE, model reduction and matrix functions. The theory behind it is potential theory in the complex plane.

**Milestone.** Newman's theorem that rational functions of degree n approximate |x| on [−1, 1] with error e^{-c√n}, with Stahl's sharp asymptotic 8 e^{-π√n} for the best error.

## Start here

The books that most chapters of this volume cite.

- [Logarithmic Potentials with External Fields](https://doi.org/10.1007/978-3-662-03329-6) - Edward B. Saff and Vilmos Totik, 1997, book, Springer. The weighted potential theory behind rational and polynomial approximation, with equilibrium measures in an external field, weighted polynomials and orthogonal polynomials.
- [Padé Approximants](https://doi.org/10.1017/CBO9780511530074) - George A. Baker and Peter Graves-Morris, 1996, book, Cambridge University Press. A book on Padé approximants, with the Padé table, continued fractions, convergence theorems and applications in physics.
- [Rational Approximation of Real Functions](https://doi.org/10.1017/cbo9781107340756) - P. P. Petrushev and Vasil Atanasov Popov, 1988, book, Cambridge University Press. The rates of best rational approximation of real functions, with the Newman theorem for the absolute value, direct and inverse theorems and the relation to spline approximation.

## Chapters in the plan

1 Best rational approximation and Chebyshev's alternation theorem; 2 Newman's theorem on |x|; 3 Zolotarev's problems; 4 Padé approximants and continued fractions; 5 Logarithmic potentials with external fields; 6 Convergence of Padé approximants: Stahl's theory; 7 The Gonchar-Rakhmanov theorem and the 1/9 problem; 8 The theorems of Runge and Mergelyan; 9 Hankel operators and the Adamyan-Arov-Krein theory; 10 Rational interpolation and the AAA algorithm; 11 Lightning solvers for Laplace's equation; 12 Rational functions in numerical linear algebra.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Rational Approximation of Real Functions](https://doi.org/10.1017/cbo9781107340756) - P. P. Petrushev and Vasil Atanasov Popov, 1988, book, Cambridge University Press. The rates of best rational approximation of real functions, with the Newman theorem for the absolute value, direct and inverse theorems and the relation to spline approximation.
- [Padé Approximants](https://doi.org/10.1017/CBO9780511530074) - George A. Baker and Peter Graves-Morris, 1996, book, Cambridge University Press. A book on Padé approximants, with the Padé table, continued fractions, convergence theorems and applications in physics.
- [Logarithmic Potentials with External Fields](https://doi.org/10.1007/978-3-662-03329-6) - Edward B. Saff and Vilmos Totik, 1997, book, Springer. The weighted potential theory behind rational and polynomial approximation, with equilibrium measures in an external field, weighted polynomials and orthogonal polynomials.
- [The AAA Algorithm for Rational Approximation](https://arxiv.org/abs/1612.00337) - Yuji Nakatsukasa, Olivier Sète and others, 2018, article (free), SIAM Journal on Scientific Computing. [doi](https://doi.org/10.1137/16m1106122). The AAA algorithm, which finds a rational approximation in barycentric form from sample data by greedy choice of support points and a least squares step.
- [Best uniform rational approximation of x^α on \[0, 1\]](https://doi.org/10.1007/bf02392691) - Herbert R. Stahl, 2003, article, Acta Mathematica. The exact strong asymptotics of the error of best uniform rational approximation of x^α on [0, 1], which includes the case of the absolute value on [-1, 1].

## Sources in the plan

Saff and Totik, *Logarithmic Potentials with External Fields* (1997); Trefethen, *Approximation Theory and Approximation Practice* (2nd edition, 2019); Baker and Graves-Morris, *Padé Approximants* (2nd edition, 1996); Petrushev and Popov, *Rational Approximation of Real Functions* (1987).

### Recent research in the plan

Stahl (Acta Mathematica, 2003): the sharp asymptotic of best rational approximation of x^α on [0, 1]. Nakatsukasa and Freund (2016): Zolotarev functions for the polar decomposition and the symmetric eigenvalue problem. Nakatsukasa, Sète and Trefethen (2018): the AAA algorithm. Gopal and Trefethen (2019): lightning solvers for Laplace's equation with root-exponential convergence. Nakatsukasa and Trefethen: an algorithm for real and complex minimax rational approximation. Trefethen, Nakatsukasa and Weideman: exponential clustering of poles near singularities in rational approximation and quadrature.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/RingTheory/Polynomial/Chebyshev.lean`, `Mathlib/Analysis/SpecialFunctions/Bernstein.lean`; little support for rational approximation and potential theory.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
