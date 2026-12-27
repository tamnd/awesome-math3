# N24 Integral Equations

This page in Vietnamese: [Tiếng Việt](../vi/volumes/N24-integral-equations.md).

[Awesome Math 3.0](../README.md) / [Analysis](../shelves/N-analysis.md) / N24

Graduate. Status: being written. Size: 400 pages. 1 of 12 chapters written.

## Read it

- [Read online](https://math3.tamnd.com/read/n24/) - The handbook volume on the website, chapter by chapter.

## Before and after

Read first: [N8 Fourier Analysis](../volumes/N8-fourier-analysis.md).

Read next: [N25 Differential and Difference Equations in the Complex Domain](../volumes/N25-differential-difference-equations-complex-domain.md), [N40 Inverse Problems](../volumes/N40-inverse-problems.md).

## Why read it

An integral equation states a problem in the form that a computer can solve well, and boundary value problems become integral equations on the boundary. This volume gives the Fredholm and Volterra theories, the singular integral equations of complex analysis, and the index theory of Toeplitz and Wiener-Hopf operators.

**Milestone.** The Gohberg-Krein index theorem: a Toeplitz operator with continuous symbol that does not vanish on the circle is Fredholm, and its index is minus the winding number of the symbol.

## Start here

The books that most chapters of this volume cite.

- [Mittag-Leffler Functions, Related Topics and Applications](https://doi.org/10.1007/978-3-662-61550-8) - Rudolf Gorenflo, Anatoly A. Kilbas and others, 2020, book, Springer. A book on the function of Mittag-Leffler and its relatives, with a chapter on its history.
- [Volterra Integral Equations: An Introduction to Theory and Applications](https://doi.org/10.1017/9781316162491) - Hermann Brunner, 2017, book, Cambridge University Press. Theory of linear and nonlinear Volterra equations, with weakly singular kernels, functional equations and notes on the history.
- [Linear Integral Equations](https://doi.org/10.1007/978-1-4614-9593-2) - Rainer Kress, 2014, book, Springer. Integral equations with the Riesz theory, potential theory, singular equations, numerical solution and regularization.
- [Volterra Integral and Functional Equations](https://doi.org/10.1017/cbo9780511662805) - Gustaf Gripenberg, Stig-Olof Londen and others, 1990, book, Cambridge University Press. Convolution equations on the half-line with the theorems of Paley and Wiener, general kernels, integrodifferential equations and nonlinear equations.
- [Fourier Transforms in the Complex Domain](https://doi.org/10.1090/coll/019) - Raymond E. A. C. Paley and Norbert Wiener, 1934, book, American Mathematical Society. Characterizes the transforms of square integrable functions that are zero on a half-line or outside a bounded interval, by holomorphic extensions.

## Chapters

### 1. Volterra equations and resolvent kernels

[Read the chapter online](https://math3.tamnd.com/read/n24/volterra-equations/).

Key ideas: resolvent kernel, iterated kernel, Volterra kernel with a weak singularity, Mittag-Leffler function, comparison principle for Volterra equations, Volterra equation of the first kind, Paley-Wiener theorem for Volterra equations, renewal density.

- [Fourier Transforms in the Complex Domain](https://doi.org/10.1090/coll/019) - Raymond E. A. C. Paley and Norbert Wiener, 1934, book, American Mathematical Society. Characterizes the transforms of square integrable functions that are zero on a half-line or outside a bounded interval, by holomorphic extensions.
- [Volterra Integral and Functional Equations](https://doi.org/10.1017/cbo9780511662805) - Gustaf Gripenberg, Stig-Olof Londen and others, 1990, book, Cambridge University Press. Convolution equations on the half-line with the theorems of Paley and Wiener, general kernels, integrodifferential equations and nonlinear equations.
- [Linear Integral Equations](https://doi.org/10.1007/978-1-4614-9593-2) - Rainer Kress, 2014, book, Springer. Integral equations with the Riesz theory, potential theory, singular equations, numerical solution and regularization.
- [Volterra Integral Equations: An Introduction to Theory and Applications](https://doi.org/10.1017/9781316162491) - Hermann Brunner, 2017, book, Cambridge University Press. Theory of linear and nonlinear Volterra equations, with weakly singular kernels, functional equations and notes on the history.
- [Mittag-Leffler Functions, Related Topics and Applications](https://doi.org/10.1007/978-3-662-61550-8) - Rudolf Gorenflo, Anatoly A. Kilbas and others, 2020, book, Springer. A book on the function of Mittag-Leffler and its relatives, with a chapter on its history.
- [Fractional Calculus: Integral and Differential Equations of Fractional Order](https://doi.org/10.1007/978-3-7091-2664-6_5) - Rudolf Gorenflo and Francesco Mainardi, 1997, chapter (free), Fractals and Fractional Calculus in Continuum Mechanics. Lecture notes on integrals and derivatives of fractional order, with the function of Mittag-Leffler as the solution of an integral equation of the second kind.
- [Sopra alcune questioni di inversione di integrali definiti](https://doi.org/10.1007/bf02580504) - Vito Volterra, 1897, article, Annali di Matematica Pura ed Applicata. In Italian. Continues four notes of 1896 on the inversion of definite integrals, with integrals whose two limits both depend on the variable.
- [Notes on the theory and application of Fourier transforms. III, IV, V, VI, VII](https://doi.org/10.1090/s0002-9947-1933-1501716-9) - Raymond E. A. C. Paley and Norbert Wiener, 1933, article, Transactions of the American Mathematical Society. Five short notes with uses of the Fourier transform. The last one is about the Volterra equation.
- [On the Integral Equation of Renewal Theory](https://doi.org/10.1214/aoms/1177731708) - Willy Feller, 1941, article, The Annals of Mathematical Statistics. Studies the Volterra equation with a convolution kernel that the rate of replacements in a population satisfies.
- [Normierte Ringe](https://www.mathnet.ru/eng/sm6046) - Israel Gelfand, 1941, article, Recueil Mathématique (Matematicheskii Sbornik), Nouvelle Série. In German. Founds the theory of commutative normed rings, now Banach algebras. Proves that the spectrum of each element is not empty, the formula for the spectral radius as the limit of the n-th roots of the norms of the powers, and the representation of a commutative normed ring by functions on its maximal ideals.
- [A renewal theorem](https://doi.org/10.1215/s0012-7094-48-01517-8) - David Blackwell, 1948, article, Duke Mathematical Journal. The theorem on the mean number of renewals in a window far from the start, for non-arithmetic laws of the gaps.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

## Courses

- [18.307 Integral Equations](https://ocw.mit.edu/courses/18-307-integral-equations-spring-2006/) - MIT OpenCourseWare, Dionisios Margetis, Spring 2006, exams, problems, solutions (free). Problem sets, practice sets and a practice exam, all with solutions, cover Volterra and Fredholm equations, Hilbert-Schmidt kernels, the Wiener-Hopf method and singular integral equations of Cauchy type.

## People

The people whose works this volume cites most, and the people chosen for it.

- **Francesco Mainardi** - Volumes: [N24](../volumes/N24-integral-equations.md). Cited works: 2.
- [Norbert Wiener](https://mathshistory.st-andrews.ac.uk/Biographies/Wiener_Norbert/) - 1894 to 1964, Harmonic analysis, Brownian motion and cybernetics. Built Brownian motion as a measure on paths, proved the Tauberian theorems and the Paley-Wiener theorems, and used Fourier analysis in the theory of signals. Volumes: [N6](../volumes/N6-measure.md), [N7](../volumes/N7-functional-analysis.md), [N8](../volumes/N8-fourier-analysis.md), [N9](../volumes/N9-partial-differential-equations.md), [N12](../volumes/N12-spectral-theory.md), [N13](../volumes/N13-harmonic-analysis.md), [N16](../volumes/N16-ergodic-theory.md), [N24](../volumes/N24-integral-equations.md) and 4 more. Cited works: 12.
- [Raymond E. A. C. Paley](https://mathshistory.st-andrews.ac.uk/Biographies/Paley/) - 1907 to 1933, Fourier series, random series and Walsh functions. Proved the Paley-Wiener theorem on Fourier transforms, worked with Zygmund on random Fourier series and with Littlewood on Littlewood-Paley theory. Volumes: [N8](../volumes/N8-fourier-analysis.md), [N13](../volumes/N13-harmonic-analysis.md), [N24](../volumes/N24-integral-equations.md), [D3](../volumes/D3-graph-theory.md), [D4](../volumes/D4-probabilistic-method.md), [D5](../volumes/D5-coding-theory.md), [P3](../volumes/P3-probability-theory.md), [P4](../volumes/P4-stochastic-processes.md) and 1 more. Cited works: 9.
- **Rudolf Gorenflo** - Volumes: [N24](../volumes/N24-integral-equations.md). Cited works: 2.

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Recent research in the plan

Klöckner, Barnett, Greengard and O'Neil (2013) gave quadrature by expansion (QBX) for singular layer potentials. Deift, Its and Krasovsky (Annals of Mathematics, 2011) proved the Fisher-Hartwig asymptotics of Toeplitz determinants with Riemann-Hilbert methods. Fast multipole methods, first given by Greengard and Rokhlin (1987), now solve boundary integral equations with millions of unknowns.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/Normed/Operator/Compact` (`FredholmAlternative.lean`), `Mathlib/Analysis/Normed/Operator/Fredholm`; little support for Volterra equations and singular integrals.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
