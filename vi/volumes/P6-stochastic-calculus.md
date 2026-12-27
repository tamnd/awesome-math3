# P6 Giải tích ngẫu nhiên

Trang này bằng tiếng Anh: [English](../../volumes/P6-stochastic-calculus.md).

[Awesome Math 3.0](../README.md) / [Xác suất và thống kê](../shelves/P-probability-and-statistics.md) / P6

Sau đại học. Trạng thái: đang viết. Độ dài: 450 trang. Đã viết 5 trong số 12 chương.

## Đọc tập này

- [Đọc trực tuyến](https://math3.tamnd.com/vi/read/p6/) - Tập sách trên trang web, theo từng chương.
- [PDF](https://github.com/tamnd/math3-handbook/releases/latest/download/P6-stochastic-calculus-vi.pdf) - Bản tiếng Việt của tập sách trong một tệp PDF, từ bản phát hành mới nhất.
- [EPUB](https://github.com/tamnd/math3-handbook/releases/latest/download/P6-stochastic-calculus-vi.epub) - Bản tiếng Việt của tập sách dưới dạng sách điện tử, từ bản phát hành mới nhất.
- [PDF tiếng Anh](https://github.com/tamnd/math3-handbook/releases/latest/download/P6-stochastic-calculus.pdf) - Bản tiếng Anh trong một tệp PDF.
- [EPUB tiếng Anh](https://github.com/tamnd/math3-handbook/releases/latest/download/P6-stochastic-calculus.epub) - Bản tiếng Anh dưới dạng sách điện tử.

## Trước và sau

Đọc trước: [P4 Quá trình ngẫu nhiên](../volumes/P4-stochastic-processes.md), [N7 Giải tích hàm](../volumes/N7-functional-analysis.md).

Đọc tiếp: [N35 Mean Field Games](../volumes/N35-mean-field-games.md), [P11 Stochastic PDE](../volumes/P11-stochastic-pde.md), [P12 Schramm-Loewner Evolution and Liouville Quantum Gravity](../volumes/P12-sle-and-lqg.md), [C22 Mathematical Finance](../volumes/C22-mathematical-finance.md), [C36 Mathematics of Evolution](../volumes/C36-mathematics-of-evolution.md).

## Vì sao nên đọc

Brownian paths have no derivative, so ordinary calculus fails on them. Itô's calculus replaces it, and with it you can solve stochastic differential equations, change the probability measure, price an option and write the solution of a parabolic PDE as an expectation.

**Cột mốc.** The Feynman-Kac formula: the solution of a parabolic equation with a potential is an expectation over the paths of the diffusion with the corresponding generator.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Brownian Motion, Martingales, and Stochastic Calculus](https://doi.org/10.1007/978-3-319-31089-3) - Jean-François Le Gall, 2016, sách, Springer. A short graduate text on Brownian motion and stochastic calculus; Chapter 4 treats continuous local martingales, the quadratic variation and continuous semimartingales.
- [Continuous Martingales and Brownian Motion](https://doi.org/10.1007/978-3-662-06400-9) - Daniel Revuz và Marc Yor, 1999, sách, Springer. A graduate treatise on continuous martingales and Brownian motion; Chapter IV builds the bracket of continuous local martingales and the stochastic integral.
- [Brownian Motion and Stochastic Calculus](https://doi.org/10.1007/978-1-4612-0949-2) - Ioannis Karatzas và Steven E. Shreve, 1991, sách, Springer. A graduate text on continuous martingales, the stochastic integral, Brownian motion and stochastic differential equations; Chapter 1 treats the Doob-Meyer decomposition and continuous square-integrable martingales.
- **Stochastic Processes** - Joseph L. Doob, 1953, sách, Wiley. Builds the theory of stochastic processes and martingales on the conditional expectation given a σ-algebra. The ISBN is that of the Wiley Classics reprint of 1990.
- **Processus stochastiques et mouvement brownien** - Paul Lévy, 1948, sách, Gauthier-Villars. In French. Studies Brownian motion through its paths, with the midpoint construction, the law of the maximum, local behaviour and the arcsine laws.

## Các chương

### Chương 1. Biến phân bậc hai và semimartingale liên tục

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/p6/quadratic-variation/).

Khái niệm chính: quá trình có biến phân hữu hạn, quá trình đo được lũy tiến, martingale địa phương, dãy địa phương hóa, martingale địa phương ngặt, quá trình biến phân bậc hai, biến phân bậc hai chéo, bất đẳng thức Kunita-Watanabe và 2 khái niệm khác.

- **Processus stochastiques et mouvement brownien** - Paul Lévy, 1948, sách, Gauthier-Villars. In French. Studies Brownian motion through its paths, with the midpoint construction, the law of the maximum, local behaviour and the arcsine laws.
- **Stochastic Processes** - Joseph L. Doob, 1953, sách, Wiley. Builds the theory of stochastic processes and martingales on the conditional expectation given a σ-algebra. The ISBN is that of the Wiley Classics reprint of 1990.
- [Brownian Motion and Stochastic Calculus](https://doi.org/10.1007/978-1-4612-0949-2) - Ioannis Karatzas và Steven E. Shreve, 1991, sách, Springer. A graduate text on continuous martingales, the stochastic integral, Brownian motion and stochastic differential equations; Chapter 1 treats the Doob-Meyer decomposition and continuous square-integrable martingales.
- [Continuous Martingales and Brownian Motion](https://doi.org/10.1007/978-3-662-06400-9) - Daniel Revuz và Marc Yor, 1999, sách, Springer. A graduate treatise on continuous martingales and Brownian motion; Chapter IV builds the bracket of continuous local martingales and the stochastic integral.
- **Brownian Motion** - Peter Mörters và Yuval Peres, 2010, sách, Cambridge University Press. A graduate text on Brownian motion through its paths, with Lévy's construction, nowhere differentiability, the reflection principle, Donsker's theorem and the fractal properties of the paths.
- [Brownian Motion, Martingales, and Stochastic Calculus](https://doi.org/10.1007/978-3-319-31089-3) - Jean-François Le Gall, 2016, sách, Springer. A short graduate text on Brownian motion and stochastic calculus; Chapter 4 treats continuous local martingales, the quadratic variation and continuous semimartingales.
- [A decomposition theorem for supermartingales](https://doi.org/10.1215/ijm/1255632318) - Paul-André Meyer, 1962, bài báo (miễn phí), Illinois Journal of Mathematics. Proves that a right-continuous supermartingale of class D is the difference of a martingale and an increasing process, the continuous-time form of Doob's decomposition.
- [Decomposition of supermartingales: the uniqueness theorem](https://doi.org/10.1215/ijm/1255637477) - Paul-André Meyer, 1963, bài báo (miễn phí), Illinois Journal of Mathematics. Proves that the increasing process in the decomposition of a supermartingale is unique when it is chosen natural, which gives the bracket of a square-integrable martingale.
- [Transformation of Markov processes by multiplicative functionals](https://doi.org/10.5802/aif.192) - Kiyosi Itô và Shinzo Watanabe, 1965, bài báo (miễn phí), Annales de l'Institut Fourier. Introduces local martingales, processes that become martingales when stopped along a sequence of stopping times, and uses them to study multiplicative functionals of Markov processes.
- [Differential-space](https://doi.org/10.1002/sapm192321131) - Norbert Wiener, 1923, bài báo, Journal of Mathematics and Physics. Builds a measure on the space of continuous functions under which the increments are independent and Gaussian, the first rigorous construction of Brownian motion, and shows that almost every path is continuous.
- [On square integrable martingales](https://doi.org/10.1017/S0027763000012484) - Hiroshi Kunita và Shinzo Watanabe, 1967, bài báo, Nagoya Mathematical Journal. Builds the covariation of two square-integrable martingales, proves the inequality that now carries the authors' names, and defines the stochastic integral on the space of square-integrable martingales.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 2. Tích phân Itô

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/p6/ito-integral/).

Khái niệm chính: quá trình sơ cấp, tích phân Itô, phép đẳng cự Itô, tích phân Wiener, tích phân Stratonovich, định lý Wong-Zakai.

- **Stochastic Processes** - Joseph L. Doob, 1953, sách, Wiley. Builds the theory of stochastic processes and martingales on the conditional expectation given a σ-algebra. The ISBN is that of the Wiley Classics reprint of 1990.
- **Stochastic Differential Equations and Diffusion Processes** - Nobuyuki Ikeda và Shinzo Watanabe, 1989, sách, North-Holland. Published jointly with Kodansha, Tokyo; xvi+555 pages. MR1011252. A graduate treatise on stochastic differential equations and diffusions. Chapter VI, Section 7 proves the approximation theorems of Wong-Zakai type for equations driven by piecewise linear approximations of Brownian motion. Crossref lists only the first edition of 1981, so this entry has no DOI.
- [Brownian Motion and Stochastic Calculus](https://doi.org/10.1007/978-1-4612-0949-2) - Ioannis Karatzas và Steven E. Shreve, 1991, sách, Springer. A graduate text on continuous martingales, the stochastic integral, Brownian motion and stochastic differential equations; Chapter 1 treats the Doob-Meyer decomposition and continuous square-integrable martingales.
- [Continuous Martingales and Brownian Motion](https://doi.org/10.1007/978-3-662-06400-9) - Daniel Revuz và Marc Yor, 1999, sách, Springer. A graduate treatise on continuous martingales and Brownian motion; Chapter IV builds the bracket of continuous local martingales and the stochastic integral.
- [Brownian Motion, Martingales, and Stochastic Calculus](https://doi.org/10.1007/978-3-319-31089-3) - Jean-François Le Gall, 2016, sách, Springer. A short graduate text on Brownian motion and stochastic calculus; Chapter 4 treats continuous local martingales, the quadratic variation and continuous semimartingales.
- [Stochastic integral](https://doi.org/10.3792/pia/1195572786) - Kiyosi Itô, 1944, bài báo (miễn phí), Proceedings of the Imperial Academy. Defines the integral of a nonanticipating random function against Brownian motion, the start of stochastic calculus.
- [On the convergence of ordinary integrals to stochastic integrals](https://doi.org/10.1214/aoms/1177699916) - Eugene Wong và Moshe Zakai, 1965, bài báo (miễn phí), Annals of Mathematical Statistics. Shows that integrals against smooth approximations of Brownian motion converge to the integral that is now named after Stratonovich, not to the Itô integral.
- [Differential-space](https://doi.org/10.1002/sapm192321131) - Norbert Wiener, 1923, bài báo, Journal of Mathematics and Physics. Builds a measure on the space of continuous functions under which the increments are independent and Gaussian, the first rigorous construction of Brownian motion, and shows that almost every path is continuous.
- [Notes on random functions](https://doi.org/10.1007/BF01474606) - R. E. A. C. Paley, Norbert Wiener và cs., 1933, bài báo, Mathematische Zeitschrift. Proves that almost every path of Brownian motion is nowhere differentiable, and studies random Fourier series.
- [A new representation for stochastic integrals and equations](https://doi.org/10.1137/0304028) - R. L. Stratonovich, 1966, bài báo, SIAM Journal on Control. Defines the symmetric stochastic integral, for which the rules of ordinary calculus hold, and compares it with the Itô integral.
- [On square integrable martingales](https://doi.org/10.1017/S0027763000012484) - Hiroshi Kunita và Shinzo Watanabe, 1967, bài báo, Nagoya Mathematical Journal. Builds the covariation of two square-integrable martingales, proves the inequality that now carries the authors' names, and defines the stochastic integral on the space of square-integrable martingales.
- [Formalization of Brownian motion in Lean](https://arxiv.org/abs/2511.20118) - Rémy Degenne, David Ledvinka và cs., 2025, bản thảo (miễn phí). A preprint of November 25, 2025, revised on December 1, 2025. Builds Brownian motion in Lean on top of Mathlib, with the extension theorems of Carathéodory and Kolmogorov, Gaussian measures on Banach spaces and the theorem of Kolmogorov and Chentsov for continuous paths. Not refereed when the P6 plan was written.
- [A Machine-Checked Itô Calculus for Brownian Motion](https://arxiv.org/abs/2606.15089) - Raphael Coelho, 2026, bản thảo (miễn phí). A preprint of June 13, 2026, revised on June 27, 2026. A Lean 4 development on Mathlib and the BrownianMotion package that builds the Itô integral against Brownian motion on [0, T] as an isometry, proves that it is a continuous martingale, proves Itô's formula for functions in C^3 with bounded derivatives, and extends the integral to a local martingale on [0, ∞). Not refereed when the P6 plan was written.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 3. Công thức Itô

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/p6/ito-formula/).

Khái niệm chính: quy tắc tích Itô, công thức Itô, hàm mũ ngẫu nhiên, quá trình Bessel, quá trình Bessel bình phương.

- **Stochastic Integrals** - Henry P. McKean, 1969, sách, Academic Press. A short book on the integral and the formula of Itô, with Brownian motion in several dimensions, Bessel processes and stochastic differential equations. Reprinted by the American Mathematical Society in 2005.
- [Brownian Motion and Stochastic Calculus](https://doi.org/10.1007/978-1-4612-0949-2) - Ioannis Karatzas và Steven E. Shreve, 1991, sách, Springer. A graduate text on continuous martingales, the stochastic integral, Brownian motion and stochastic differential equations; Chapter 1 treats the Doob-Meyer decomposition and continuous square-integrable martingales.
- [Continuous Martingales and Brownian Motion](https://doi.org/10.1007/978-3-662-06400-9) - Daniel Revuz và Marc Yor, 1999, sách, Springer. A graduate treatise on continuous martingales and Brownian motion; Chapter IV builds the bracket of continuous local martingales and the stochastic integral.
- [Brownian Motion, Martingales, and Stochastic Calculus](https://doi.org/10.1007/978-3-319-31089-3) - Jean-François Le Gall, 2016, sách, Springer. A short graduate text on Brownian motion and stochastic calculus; Chapter 4 treats continuous local martingales, the quadratic variation and continuous semimartingales.
- [On a formula concerning stochastic differentials](https://doi.org/10.1017/S0027763000012216) - Kiyosi Itô, 1951, bài báo, Nagoya Mathematical Journal. Proves the change of variables formula for stochastic differentials, the formula now named after Itô; a smooth function of a process with a stochastic differential has one too, with a term of second order.
- [On square integrable martingales](https://doi.org/10.1017/S0027763000012484) - Hiroshi Kunita và Shinzo Watanabe, 1967, bài báo, Nagoya Mathematical Journal. Builds the covariation of two square-integrable martingales, proves the inequality that now carries the authors' names, and defines the stochastic integral on the space of square-integrable martingales.
- [Quelques applications de la formule de changement de variables pour les semimartingales](https://doi.org/10.1007/BF00534595) - Catherine Doléans-Dade, 1970, bài báo, Zeitschrift für Wahrscheinlichkeitstheorie und Verwandte Gebiete. Introduces the exponential of a semimartingale as the solution of Z = 1 + ∫ Z dX, now called the stochastic exponential or the Doléans-Dade exponential.
- [Formalization of Brownian motion in Lean](https://arxiv.org/abs/2511.20118) - Rémy Degenne, David Ledvinka và cs., 2025, bản thảo (miễn phí). A preprint of November 25, 2025, revised on December 1, 2025. Builds Brownian motion in Lean on top of Mathlib, with the extension theorems of Carathéodory and Kolmogorov, Gaussian measures on Banach spaces and the theorem of Kolmogorov and Chentsov for continuous paths. Not refereed when the P6 plan was written.
- [A Machine-Checked Itô Calculus for Brownian Motion](https://arxiv.org/abs/2606.15089) - Raphael Coelho, 2026, bản thảo (miễn phí). A preprint of June 13, 2026, revised on June 27, 2026. A Lean 4 development on Mathlib and the BrownianMotion package that builds the Itô integral against Brownian motion on [0, T] as an isometry, proves that it is a continuous martingale, proves Itô's formula for functions in C^3 with bounded derivatives, and extends the integral to a local martingale on [0, ∞). Not refereed when the P6 plan was written.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 4. Đặc trưng Lévy và các bất đẳng thức Burkholder-Davis-Gundy

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/p6/levy-bdg/).

Khái niệm chính: đặc trưng Lévy của chuyển động Brown, định lý Dambis-Dubins-Schwarz, chuyển động Brown phức, tính bất biến bảo giác của chuyển động Brown, bất đẳng thức Burkholder-Davis-Gundy.

- **Processus stochastiques et mouvement brownien** - Paul Lévy, 1948, sách, Gauthier-Villars. In French. Studies Brownian motion through its paths, with the midpoint construction, the law of the maximum, local behaviour and the arcsine laws.
- [Brownian Motion and Stochastic Calculus](https://doi.org/10.1007/978-1-4612-0949-2) - Ioannis Karatzas và Steven E. Shreve, 1991, sách, Springer. A graduate text on continuous martingales, the stochastic integral, Brownian motion and stochastic differential equations; Chapter 1 treats the Doob-Meyer decomposition and continuous square-integrable martingales.
- [Continuous Martingales and Brownian Motion](https://doi.org/10.1007/978-3-662-06400-9) - Daniel Revuz và Marc Yor, 1999, sách, Springer. A graduate treatise on continuous martingales and Brownian motion; Chapter IV builds the bracket of continuous local martingales and the stochastic integral.
- [Brownian Motion, Martingales, and Stochastic Calculus](https://doi.org/10.1007/978-3-319-31089-3) - Jean-François Le Gall, 2016, sách, Springer. A short graduate text on Brownian motion and stochastic calculus; Chapter 4 treats continuous local martingales, the quadratic variation and continuous semimartingales.
- [On continuous martingales](https://doi.org/10.1073/pnas.53.5.913) - Lester E. Dubins và Gideon Schwarz, 1965, bài báo (miễn phí), Proceedings of the National Academy of Sciences. Proves that a continuous martingale is a time-changed Brownian motion, found at the same time as Dambis.
- [Distribution function inequalities for martingales](https://doi.org/10.1214/aop/1176997023) - D. L. Burkholder, 1973, bài báo (miễn phí), The Annals of Probability. The Wald lectures of 1971. Introduces the good lambda inequalities between the maximal function and the square function, and proves with them the inequalities of Burkholder, Davis and Gundy.
- [On the decomposition of continuous submartingales](https://doi.org/10.1137/1110048) - K. E. Dambis, 1965, bài báo, Theory of Probability and Its Applications. Shows that a continuous martingale is a Brownian motion run with the clock of its quadratic variation, one of the two first proofs of the time change theorem.
- [On the integrability of the martingale square function](https://doi.org/10.1007/BF02771313) - Burgess Davis, 1970, bài báo, Israel Journal of Mathematics. Proves that the maximal function and the square function of a discrete martingale have comparable means, the case p = 1 of the inequalities of Burkholder, Davis and Gundy.
- [A reduction of continuous square-integrable martingales to Brownian motion](https://doi.org/10.1007/BFb0065888) - Frank B. Knight, 1971, chương sách, Martingales. Proves that several continuous martingales with zero covariations, each run with its own clock, become independent Brownian motions.
- [Integral inequalities for convex functions of operators on martingales](https://doi.org/10.1525/9780520423671-018) - D. L. Burkholder, B. J. Davis và cs., 1972, bài báo hội nghị, Proceedings of the Sixth Berkeley Symposium on Mathematical Statistics and Probability, Volume 2, Probability Theory. Proves that the maximal function and the square function of a martingale have comparable moments of each order, and more generally comparable means of convex functions of moderate growth.
- [Formalization of Brownian motion in Lean](https://arxiv.org/abs/2511.20118) - Rémy Degenne, David Ledvinka và cs., 2025, bản thảo (miễn phí). A preprint of November 25, 2025, revised on December 1, 2025. Builds Brownian motion in Lean on top of Mathlib, with the extension theorems of Carathéodory and Kolmogorov, Gaussian measures on Banach spaces and the theorem of Kolmogorov and Chentsov for continuous paths. Not refereed when the P6 plan was written.
- [A Machine-Checked Itô Calculus for Brownian Motion](https://arxiv.org/abs/2606.15089) - Raphael Coelho, 2026, bản thảo (miễn phí). A preprint of June 13, 2026, revised on June 27, 2026. A Lean 4 development on Mathlib and the BrownianMotion package that builds the Itô integral against Brownian motion on [0, T] as an isometry, proves that it is a continuous martingale, proves Itô's formula for functions in C^3 with bounded derivatives, and extends the integral to a local martingale on [0, ∞). Not refereed when the P6 plan was written.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 5. Nghiệm mạnh của phương trình vi phân ngẫu nhiên

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/p6/strong-solutions/).

Khái niệm chính: phương trình vi phân ngẫu nhiên, nghiệm mạnh, tính duy nhất theo quỹ đạo, luồng ngẫu nhiên, chuyển động Brown hình học, lược đồ Euler-Maruyama.

- [On stochastic differential equations](https://doi.org/10.1090/memo/0004) - Kiyosi Itô, 1951, sách, American Mathematical Society. The memoir of 51 pages that builds the theory of stochastic differential equations driven by Brownian motion; existence and uniqueness under a Lipschitz condition, and the Markov property of the solution.
- **Stochastic Stability of Differential Equations** - Rafail Z. Has'minskii, 1980, sách, Sijthoff and Noordhoff. Translated from the Russian by D. Louvish. Treats the stability and the long time behaviour of stochastic differential equations by Lyapunov functions, with the test for no explosion by a function V with LV at most cV.
- **Stochastic Flows and Stochastic Differential Equations** - Hiroshi Kunita, 1990, sách, Cambridge University Press. A monograph on stochastic flows; the solutions of a stochastic differential equation with smooth coefficients form a flow of homeomorphisms and of diffeomorphisms.
- [Brownian Motion and Stochastic Calculus](https://doi.org/10.1007/978-1-4612-0949-2) - Ioannis Karatzas và Steven E. Shreve, 1991, sách, Springer. A graduate text on continuous martingales, the stochastic integral, Brownian motion and stochastic differential equations; Chapter 1 treats the Doob-Meyer decomposition and continuous square-integrable martingales.
- [Numerical Solution of Stochastic Differential Equations](https://doi.org/10.1007/978-3-662-12616-5) - Peter E. Kloeden và Eckhard Platen, 1992, sách, Springer. The standard work on numerical schemes for stochastic differential equations; Chapter 10 proves the strong orders of the schemes of Euler and Maruyama and of Milstein, and later chapters treat weak orders.
- [Continuous Martingales and Brownian Motion](https://doi.org/10.1007/978-3-662-06400-9) - Daniel Revuz và Marc Yor, 1999, sách, Springer. A graduate treatise on continuous martingales and Brownian motion; Chapter IV builds the bracket of continuous local martingales and the stochastic integral.
- [Stochastic Differential Equations: An Introduction with Applications](https://doi.org/10.1007/978-3-642-14394-6) - Bernt Øksendal, 2003, sách, Springer. An introduction to the Itô integral and stochastic differential equations with applications to filtering, stopping, control and finance; Chapter 5 proves existence and uniqueness for Lipschitz coefficients.
- [Brownian Motion, Martingales, and Stochastic Calculus](https://doi.org/10.1007/978-3-319-31089-3) - Jean-François Le Gall, 2016, sách, Springer. A short graduate text on Brownian motion and stochastic calculus; Chapter 4 treats continuous local martingales, the quadratic variation and continuous semimartingales.
- [On a stochastic integral equation](https://doi.org/10.3792/pja/1195572371) - Kiyosi Itô, 1946, bài báo (miễn phí), Proceedings of the Japan Academy. The first paper on a stochastic integral equation. It solves an equation driven by Brownian motion by successive approximation, with coefficients that satisfy a Lipschitz condition.
- [Continuous Markov processes and stochastic equations](https://doi.org/10.1007/BF02846028) - Gisiro Maruyama, 1955, bài báo, Rendiconti del Circolo Matematico di Palermo. Studies diffusions as solutions of stochastic equations and approximates them by the scheme with frozen coefficients on each step, the scheme now named after Euler and Maruyama.
- [On the uniqueness of solutions of stochastic differential equations](https://doi.org/10.1215/kjm/1250523691) - Toshio Yamada và Shinzo Watanabe, 1971, bài báo, Journal of Mathematics of Kyoto University. Proves pathwise uniqueness in dimension one when the diffusion coefficient has a modulus h with the integral of 1/h^2 near 0 infinite, and shows that weak existence with pathwise uniqueness gives a strong solution.
- [Approximate integration of stochastic differential equations](https://doi.org/10.1137/1119062) - G. N. Milstein, 1974, bài báo, Theory of Probability and Its Applications. The English translation of the paper in Teoriya Veroyatnostei i ee Primeneniya 19, pages 583 to 588, of 1974. Adds a term with the derivative of the diffusion coefficient to the scheme of Euler and Maruyama and gets mean square order 1.
- [A theory of the term structure of interest rates](https://doi.org/10.2307/1911242) - John C. Cox, Jonathan E. Ingersoll và cs., 1985, bài báo, Econometrica. Derives the term structure of interest rates from an equilibrium model; the short rate follows the equation dr = k(theta - r) dt + sigma sqrt(r) dB, now named after the three authors.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

## Khóa học

- [15.070J Advanced Stochastic Processes](https://ocw.mit.edu/courses/15-070j-advanced-stochastic-processes-fall-2013/) - MIT OpenCourseWare, David Gamarnik, Fall 2013, đề thi, bài giảng, bài tập, lời giải (miễn phí). Lecture notes, problem sets and exams with solutions on martingales, large deviations, Brownian motion, the Ito integral and Ito formula, and functional limit theorems.
- [18.S096 Topics in Mathematics with Applications in Finance](https://ocw.mit.edu/courses/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/) - MIT OpenCourseWare, Peter Kempthorne, Choongbum Lee và cs., Fall 2013, bài giảng, bài tập, video (miễn phí). Video lectures and notes that include Ito calculus, stochastic differential equations and the Black-Scholes formula with risk-neutral valuation, with problem sets.
- [Part III Stochastic Calculus](https://www.statslab.cam.ac.uk/~jpm205/teaching/lent2016/) - University of Cambridge, Jason Miller, Lent 2016, bài giảng, bài tập (miễn phí). Lecture notes and four example sheets on the stochastic integral, Ito calculus, stochastic differential equations and diffusion processes.

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- [Kiyosi Itô](https://mathshistory.st-andrews.ac.uk/Biographies/Ito/) - 1915 đến 2008, Stochastic analysis. Built the stochastic integral and stochastic differential equations, and proved the change of variables formula that the stochastic calculus volume calls Itô's formula. Các tập: [P6](../volumes/P6-stochastic-calculus.md). Số công trình được trích dẫn: 5.
- **Shinzo Watanabe** - Các tập: [P6](../volumes/P6-stochastic-calculus.md). Số công trình được trích dẫn: 4.
- **Burgess Davis** - Các tập: [P6](../volumes/P6-stochastic-calculus.md). Số công trình được trích dẫn: 2.
- **D. L. Burkholder** - Các tập: [P6](../volumes/P6-stochastic-calculus.md). Số công trình được trích dẫn: 2.
- **Hiroshi Kunita** - Các tập: [P6](../volumes/P6-stochastic-calculus.md). Số công trình được trích dẫn: 2.
- [Norbert Wiener](https://mathshistory.st-andrews.ac.uk/Biographies/Wiener_Norbert/) - 1894 đến 1964, Harmonic analysis, Brownian motion and cybernetics. Built Brownian motion as a measure on paths, proved the Tauberian theorems and the Paley-Wiener theorems, and used Fourier analysis in the theory of signals. Các tập: [N6](../volumes/N6-measure.md), [N7](../volumes/N7-functional-analysis.md), [N8](../volumes/N8-fourier-analysis.md), [N9](../volumes/N9-partial-differential-equations.md), [N12](../volumes/N12-spectral-theory.md), [N13](../volumes/N13-harmonic-analysis.md), [N16](../volumes/N16-ergodic-theory.md), [N24](../volumes/N24-integral-equations.md) và 4 tập khác. Số công trình được trích dẫn: 12.
- **Paul-André Meyer** - Các tập: [P6](../volumes/P6-stochastic-calculus.md). Số công trình được trích dẫn: 2.

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [A Machine-Checked Itô Calculus for Brownian Motion](https://arxiv.org/abs/2606.15089) - Raphael Coelho, 2026, bản thảo (miễn phí). A preprint of June 13, 2026, revised on June 27, 2026. A Lean 4 development on Mathlib and the BrownianMotion package that builds the Itô integral against Brownian motion on [0, T] as an isometry, proves that it is a continuous martingale, proves Itô's formula for functions in C^3 with bounded derivatives, and extends the integral to a local martingale on [0, ∞). Not refereed when the P6 plan was written.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).
- [Formalization of Brownian motion in Lean](https://arxiv.org/abs/2511.20118) - Rémy Degenne, David Ledvinka và cs., 2025, bản thảo (miễn phí). A preprint of November 25, 2025, revised on December 1, 2025. Builds Brownian motion in Lean on top of Mathlib, with the extension theorems of Carathéodory and Kolmogorov, Gaussian measures on Banach spaces and the theorem of Kolmogorov and Chentsov for continuous paths. Not refereed when the P6 plan was written.

### Nghiên cứu gần đây trong kế hoạch

Lyons's rough paths (1998) and Hairer's regularity structures (2014; Fields Medal 2014) extend stochastic calculus to equations that Itô's theory cannot treat (P11). Gatheral, Jaisson and Rosenbaum (2018) found that volatility in markets is rough, which started the study of models driven by fractional Brownian motion with small Hurst index. Mean field games, introduced by Lasry and Lions (2007) and by Huang, Malhamé and Caines, are studied by the master equation of Cardaliaguet, Delarue, Lasry and Lions (2019). Score-based diffusion models for generating images (2021) rest on the time reversal of diffusions (Anderson, 1982), and their convergence is an active field.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Probability/BrownianMotion`, `Mathlib/Probability/Process` (`Predictable.lean`, `Stopping.lean`, `LocalProperty.lean`), `Mathlib/Probability/Martingale`; the Itô integral has little support.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
