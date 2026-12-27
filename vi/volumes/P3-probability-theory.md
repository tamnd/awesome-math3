# P3 Lý thuyết xác suất

Trang này bằng tiếng Anh: [English](../../volumes/P3-probability-theory.md).

[Awesome Math 3.0](../README.md) / [Xác suất và thống kê](../shelves/P-probability-and-statistics.md) / P3

Đại học, năm 3. Trạng thái: đã phát hành. Độ dài: 466 trang.

## Đọc tập này

- [Đọc trực tuyến](https://math3.tamnd.com/vi/read/p3/) - Tập sách trên trang web, theo từng chương.
- [PDF](https://github.com/tamnd/math3-handbook/releases/latest/download/P3-probability-theory-vi.pdf) - Bản tiếng Việt của tập sách trong một tệp PDF, từ bản phát hành mới nhất.
- [EPUB](https://github.com/tamnd/math3-handbook/releases/latest/download/P3-probability-theory-vi.epub) - Bản tiếng Việt của tập sách dưới dạng sách điện tử, từ bản phát hành mới nhất.
- [PDF tiếng Anh](https://github.com/tamnd/math3-handbook/releases/latest/download/P3-probability-theory.pdf) - Bản tiếng Anh trong một tệp PDF.
- [EPUB tiếng Anh](https://github.com/tamnd/math3-handbook/releases/latest/download/P3-probability-theory.epub) - Bản tiếng Anh dưới dạng sách điện tử.

## Trước và sau

Đọc trước: [P1 Xác suất](../volumes/P1-probability.md), [N6 Độ đo](../volumes/N6-measure.md).

Đọc tiếp: [F21 Algorithmic Randomness](../volumes/F21-algorithmic-randomness.md), [N16 Lý thuyết ergodic](../volumes/N16-ergodic-theory.md), [N21 Optimal Transport](../volumes/N21-optimal-transport.md), [N31 Kinetic Theory](../volumes/N31-kinetic-theory.md), [D4 Phương pháp xác suất](../volumes/D4-probabilistic-method.md), [P4 Quá trình ngẫu nhiên](../volumes/P4-stochastic-processes.md), [P8 Xác suất nhiều chiều](../volumes/P8-high-dimensional-probability.md), [C19 Statistical Mechanics](../volumes/C19-statistical-mechanics.md), [C21 Game Theory](../volumes/C21-game-theory.md), [C30 Topological Data Analysis](../volumes/C30-topological-data-analysis.md), [C31 First-Order Methods](../volumes/C31-first-order-methods.md).

## Vì sao nên đọc

P1 stated several theorems in general but proved them in two cases. With the Lebesgue integral of N6, this volume proves them all, and it adds the tools that the rest of probability rests on: weak convergence, characteristic functions, conditional expectation and martingales.

**Cột mốc.** Doob's martingale convergence theorem, with uniform integrability and its first uses: Lévy's upward theorem and a martingale proof of Kolmogorov's 0-1 law.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- **Probability: Theory and Examples** - Rick Durrett, 2019, sách, Cambridge University Press. A graduate text on measure-theoretic probability with many examples, from the laws of large numbers through martingales and Markov chains to Brownian motion. Its order of topics is close to that of P3.
- **Probability and Measure** - Patrick Billingsley, 1995, sách, Wiley. The graduate text that builds probability on measure theory. Read it after N6 for the general proofs this volume only states.
- **Probability with Martingales** - David Williams, 1991, sách, Cambridge University Press. A short course on measure-theoretic probability built around Doob's theory of martingales in discrete time. The ISBN is that of the paperback.
- **Grundbegriffe der Wahrscheinlichkeitsrechnung** - Andrey N. Kolmogorov, 1933, sách, Springer. The short book that set probability on the axioms of a measure space with total mass 1. An English translation, Foundations of the Theory of Probability, appeared with Chelsea in 1950.
- **Stochastic Processes** - Joseph L. Doob, 1953, sách, Wiley. Builds the theory of stochastic processes and martingales on the conditional expectation given a σ-algebra. The ISBN is that of the Wiley Classics reprint of 1990.

## Các chương

### Chương 1. Không gian xác suất, biến ngẫu nhiên và phân phối trên nền lý thuyết độ đo

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/p3/measure-foundations/).

Khái niệm chính: phần tử ngẫu nhiên, σ-đại số sinh bởi biến ngẫu nhiên, bổ đề Doob-Dynkin, phân phối liên tục kỳ dị.

- [Leçons sur l'intégration et la recherche des fonctions primitives](https://archive.org/details/leonssurlint00lebeuoft) - Henri Lebesgue, 1904, sách (miễn phí), Gauthier-Villars. In French. Lectures at the Collège de France on the new integral and on the search for a function from its derivative, with continuous increasing functions that are not the integral of their derivative.
- **Sul problema della misura dei gruppi di punti di una retta** - Giuseppe Vitali, 1905, sách (miễn phí), Tipografia Gamberini e Parmeggiani. A short note, printed in Bologna, that builds a set of reals with no length that is invariant under shifts; the first set that is not measurable.
- **Grundbegriffe der Wahrscheinlichkeitsrechnung** - Andrey N. Kolmogorov, 1933, sách, Springer. The short book that set probability on the axioms of a measure space with total mass 1. An English translation, Foundations of the Theory of Probability, appeared with Chelsea in 1950.
- **Stochastic Processes** - Joseph L. Doob, 1953, sách, Wiley. Builds the theory of stochastic processes and martingales on the conditional expectation given a σ-algebra. The ISBN is that of the Wiley Classics reprint of 1990.
- **Probability with Martingales** - David Williams, 1991, sách, Cambridge University Press. A short course on measure-theoretic probability built around Doob's theory of martingales in discrete time. The ISBN is that of the paperback.
- **Probability and Measure** - Patrick Billingsley, 1995, sách, Wiley. The graduate text that builds probability on measure theory. Read it after N6 for the general proofs this volume only states.
- **Probability: Theory and Examples** - Rick Durrett, 2019, sách, Cambridge University Press. A graduate text on measure-theoretic probability with many examples, from the laws of large numbers through martingales and Markov chains to Brownian motion. Its order of topics is close to that of P3.
- [De la puissance des ensembles parfaits de points](https://doi.org/10.1007/BF02418423) - Georg Cantor, 1884, bài báo, Acta Mathematica. In French, an extract of a letter to the editor. Builds the function that is constant on each middle third removed from [0, 1], now called the Cantor function.
- [Les probabilités dénombrables et leurs applications arithmétiques](https://doi.org/10.1007/BF03019651) - Émile Borel, 1909, bài báo, Rendiconti del Circolo Matematico di Palermo. Borel's paper on infinite sequences of independent trials, with the first form of the lemma of Borel and Cantelli and the strong law for coin tossing.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 2. Kỳ vọng như một tích phân và các định lý hội tụ

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/p3/expectation-integral/).

Khái niệm chính: hội tụ theo trung bình, bất đẳng thức Lyapunov, tiêu chuẩn de la Vallée Poussin, bổ đề Scheffé, phép đổi xác suất.

- [Leçons sur l'intégration et la recherche des fonctions primitives](https://archive.org/details/leonssurlint00lebeuoft) - Henri Lebesgue, 1904, sách (miễn phí), Gauthier-Villars. In French. Lectures at the Collège de France on the new integral and on the search for a function from its derivative, with continuous increasing functions that are not the integral of their derivative.
- **Grundbegriffe der Wahrscheinlichkeitsrechnung** - Andrey N. Kolmogorov, 1933, sách, Springer. The short book that set probability on the axioms of a measure space with total mass 1. An English translation, Foundations of the Theory of Probability, appeared with Chelsea in 1950.
- **Probability with Martingales** - David Williams, 1991, sách, Cambridge University Press. A short course on measure-theoretic probability built around Doob's theory of martingales in discrete time. The ISBN is that of the paperback.
- **Probability and Measure** - Patrick Billingsley, 1995, sách, Wiley. The graduate text that builds probability on measure theory. Read it after N6 for the general proofs this volume only states.
- **Probability: Theory and Examples** - Rick Durrett, 2019, sách, Cambridge University Press. A graduate text on measure-theoretic probability with many examples, from the laws of large numbers through martingales and Markov chains to Brownian motion. Its order of topics is close to that of P3.
- **Sur l'intégrale de Lebesgue** - Charles-Jean de la Vallée Poussin, 1915, bài báo (miễn phí), Transactions of the American Mathematical Society. In French. A survey of the Lebesgue integral with the condition of uniform absolute continuity for passing to the limit under the integral sign, and its form with a function G with G(x)/x tending to infinity.
- **A useful convergence theorem for probability distributions** - Henry Scheffé, 1947, bài báo (miễn phí), The Annals of Mathematical Statistics. Proves that if probability densities converge almost everywhere to a probability density, then the integrals of the densities over each set converge, uniformly over the sets.
- **Nouvelle forme du théorème sur la limite de probabilité** - Aleksandr Mikhailovich Lyapunov, 1901, bài báo, Mémoires de l'Académie impériale des sciences de St.-Pétersbourg, Classe physico-mathématique. In French. Proves the central limit theorem for independent summands with finite moments of an order larger than 2, by characteristic functions.
- **Sopra l'integrazione delle serie** - Beppo Levi, 1906, bài báo, Rendiconti del Reale Istituto Lombardo di Scienze e Lettere. In Italian. Proves that the integral of a series of nonnegative functions is the series of the integrals, the monotone convergence theorem for the Lebesgue integral.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 3. Tính độc lập, độ đo tích và luật 0-1 Kolmogorov

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/p3/independence-zero-one/).

Khái niệm chính: các σ-đại số độc lập, σ-đại số đuôi, biến cố đuôi, luật 0-1 Kolmogorov, σ-đại số hoán đổi được, luật 0-1 Hewitt-Savage.

- **Grundbegriffe der Wahrscheinlichkeitsrechnung** - Andrey N. Kolmogorov, 1933, sách, Springer. The short book that set probability on the axioms of a measure space with total mass 1. An English translation, Foundations of the Theory of Probability, appeared with Chelsea in 1950.
- **Probability with Martingales** - David Williams, 1991, sách, Cambridge University Press. A short course on measure-theoretic probability built around Doob's theory of martingales in discrete time. The ISBN is that of the paperback.
- **Probability and Measure** - Patrick Billingsley, 1995, sách, Wiley. The graduate text that builds probability on measure theory. Read it after N6 for the general proofs this volume only states.
- **Probability: Theory and Examples** - Rick Durrett, 2019, sách, Cambridge University Press. A graduate text on measure-theoretic probability with many examples, from the laws of large numbers through martingales and Markov chains to Brownian motion. Its order of topics is close to that of P3.
- [Symmetric measures on Cartesian products](https://doi.org/10.1090/S0002-9947-1955-0076206-8) - Edwin Hewitt và Leonard J. Savage, 1955, bài báo (miễn phí), Transactions of the American Mathematical Society. Studies the probabilities on a countable product that do not change under finite permutations of the coordinates. Proves de Finetti's theorem in general and the 0-1 law for symmetric events of an independent identically distributed sequence.
- [Les probabilités dénombrables et leurs applications arithmétiques](https://doi.org/10.1007/BF03019651) - Émile Borel, 1909, bài báo, Rendiconti del Circolo Matematico di Palermo. Borel's paper on infinite sequences of independent trials, with the first form of the lemma of Borel and Cantelli and the strong law for coin tossing.
- **Sulla probabilità come limite della frequenza** - Francesco Paolo Cantelli, 1917, bài báo, Rendiconti della Reale Accademia dei Lincei. Cantelli proves that the events of summable probabilities occur only finitely often, with no condition of independence.
- [Percolation processes: I. Crystals and mazes](https://doi.org/10.1017/S0305004100032680) - S. R. Broadbent và J. M. Hammersley, 1957, bài báo, Mathematical Proceedings of the Cambridge Philosophical Society. Introduces percolation, a fluid that spreads through a random medium such as a maze whose passages are open or closed at random, and shows that it has a critical probability.
- **On Cantor's series with convergent ∑1/q_n** - Paul Erdős và Alfréd Rényi, 1959, bài báo, Annales Universitatis Scientiarum Budapestinensis de Rolando Eötvös Nominatae, Sectio Mathematica. A study of the digits of the Cantor series of a random number. As a tool, it proves the second lemma of Borel and Cantelli for events that are only pairwise independent, by Chebyshev's inequality.
- [A lower bound for the critical probability in a certain percolation process](https://doi.org/10.1017/S0305004100034241) - Theodore E. Harris, 1960, bài báo, Mathematical Proceedings of the Cambridge Philosophical Society. Shows that bond percolation on the square lattice has no infinite open cluster at p = 1/2, so the critical value is at least 1/2.
- [On a new law of large numbers](https://doi.org/10.1007/BF02795493) - Paul Erdős và Alfréd Rényi, 1970, bài báo, Journal d'Analyse Mathématique. Proves that the largest mean of a block of c log n consecutive terms of an independent sequence has an almost sure limit, given by the rate function of the terms. For fair coin tossing it gives the length log2 n of the longest run of heads.
- [The critical probability of bond percolation on the square lattice equals 1/2](https://doi.org/10.1007/BF01197577) - Harry Kesten, 1980, bài báo, Communications in Mathematical Physics. Proves that bond percolation on the square lattice has an infinite open cluster with probability 1 when p > 1/2. With the result of Harris of 1960 for p = 1/2, the critical value is exactly 1/2.
- [An elementary proof of the strong law of large numbers](https://doi.org/10.1007/BF01013465) - Nasrollah Etemadi, 1981, bài báo, Zeitschrift für Wahrscheinlichkeitstheorie und verwandte Gebiete. Proves the strong law for pairwise independent identically distributed variables with a finite mean, by truncation and subsequences. Mathlib follows this proof.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 4. Luật mạnh trong trường hợp tổng quát

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/p3/strong-law/).

Khái niệm chính: chuỗi ngẫu nhiên, bất đẳng thức cực đại Kolmogorov, định lý ba chuỗi, bổ đề Kronecker, luật mạnh Kolmogorov, luật lôgarit lặp.

- **Grundbegriffe der Wahrscheinlichkeitsrechnung** - Andrey N. Kolmogorov, 1933, sách, Springer. The short book that set probability on the axioms of a measure space with total mass 1. An English translation, Foundations of the Theory of Probability, appeared with Chelsea in 1950.
- **Probability with Martingales** - David Williams, 1991, sách, Cambridge University Press. A short course on measure-theoretic probability built around Doob's theory of martingales in discrete time. The ISBN is that of the paperback.
- **Probability and Measure** - Patrick Billingsley, 1995, sách, Wiley. The graduate text that builds probability on measure theory. Read it after N6 for the general proofs this volume only states.
- **Probability: Theory and Examples** - Rick Durrett, 2019, sách, Cambridge University Press. A graduate text on measure-theoretic probability with many examples, from the laws of large numbers through martingales and Markov chains to Brownian motion. Its order of topics is close to that of P3.
- [Über einen Satz der Wahrscheinlichkeitsrechnung](https://doi.org/10.4064/fm-6-1-9-20) - Aleksandr Khinchin, 1924, bài báo (miễn phí), Fundamenta Mathematicae. In German, under the name A. Khintchine. Proves the law of the iterated logarithm for the number of successes in Bernoulli trials, the first exact rate of the strong law.
- **Über Konvergenz von Reihen, deren Glieder durch den Zufall bestimmt werden** - Aleksandr Khinchin và Andrey N. Kolmogorov, 1925, bài báo (miễn phí), Matematicheskii Sbornik. In German. Proves that a series of independent centred terms with a summable sum of variances converges almost surely, and that the signed series of the a_n converges if and only if the sum of the squares is finite.
- **Sur la loi forte des grands nombres** - Andrey N. Kolmogorov, 1930, bài báo (miễn phí), Comptes rendus hebdomadaires des séances de l'Académie des sciences. In French. States the strong law for independent variables with a summable sum of Var(X_n)/n^2, and the strong law for independent identically distributed variables with a finite mean.
- [Les probabilités dénombrables et leurs applications arithmétiques](https://doi.org/10.1007/BF03019651) - Émile Borel, 1909, bài báo, Rendiconti del Circolo Matematico di Palermo. Borel's paper on infinite sequences of independent trials, with the first form of the lemma of Borel and Cantelli and the strong law for coin tossing.
- **Sulla probabilità come limite della frequenza** - Francesco Paolo Cantelli, 1917, bài báo, Rendiconti della Reale Accademia dei Lincei. Cantelli proves that the events of summable probabilities occur only finitely often, with no condition of independence.
- [Über die Summen durch den Zufall bestimmter unabhängiger Größen](https://doi.org/10.1007/BF01459098) - Andrey N. Kolmogorov, 1928, bài báo, Mathematische Annalen. In German. Proves the maximal inequality for sums of independent variables and the three series theorem.
- [Sulla determinazione empirica delle leggi di probabilità](https://zbmath.org/?q=an:59.1166.05) - Francesco Paolo Cantelli, 1933, bài báo, Giornale dell'Istituto Italiano degli Attuari. Extends Glivenko's theorem on the uniform convergence of the empirical distribution function to every distribution function, with jumps allowed. The paper has the same title as Glivenko's.
- [Sulla determinazione empirica delle leggi di probabilità](https://zbmath.org/?q=an:0006.17403) - Valery Glivenko, 1933, bài báo, Giornale dell'Istituto Italiano degli Attuari. Proves that the empirical distribution function converges to F uniformly on the line, almost surely, when F is continuous. The paper follows Kolmogorov's paper on the limit law of the distance in the same volume.
- [On the law of the iterated logarithm](https://doi.org/10.2307/2371287) - Philip Hartman và Aurel Wintner, 1941, bài báo, American Journal of Mathematics. Proves the law of the iterated logarithm for independent identically distributed variables with a finite variance.
- [A mathematical theory of communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) - Claude E. Shannon, 1948, bài báo, Bell System Technical Journal. Defines the entropy of a source and proves that its messages can be coded with a mean length close to the entropy and no shorter. Part II is in the same volume, pages 623 to 656.
- [An elementary proof of the strong law of large numbers](https://doi.org/10.1007/BF01013465) - Nasrollah Etemadi, 1981, bài báo, Zeitschrift für Wahrscheinlichkeitstheorie und verwandte Gebiete. Proves the strong law for pairwise independent identically distributed variables with a finite mean, by truncation and subsequences. Mathlib follows this proof.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 5. Hội tụ yếu, tính chặt và định lý Prokhorov

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/p3/weak-convergence/).

Khái niệm chính: tập liên tục, định lý portmanteau, định lý ánh xạ liên tục, định lý chọn Helly, chặt, định lý Prokhorov, định lý biểu diễn Skorokhod, bổ đề Slutsky và 1 khái niệm khác.

- **Calcul des probabilités** - Paul Lévy, 1925, sách, Gauthier-Villars. In French. Lévy's first book on probability, with characteristic functions, stable laws and the distance between distribution functions that now has his name.
- **Convergence of Probability Measures** - Patrick Billingsley, 1968, sách, Wiley. The standard text on weak convergence in metric spaces, with the portmanteau theorem, Prokhorov's theorem and the functional limit theorems. A second edition appeared in 1999.
- **Probability and Measure** - Patrick Billingsley, 1995, sách, Wiley. The graduate text that builds probability on measure theory. Read it after N6 for the general proofs this volume only states.
- **Probability: Theory and Examples** - Rick Durrett, 2019, sách, Cambridge University Press. A graduate text on measure-theoretic probability with many examples, from the laws of large numbers through martingales and Markov chains to Brownian motion. Its order of topics is close to that of P3.
- **Über lineare Funktionaloperationen** - Eduard Helly, 1912, bài báo, Sitzungsberichte der Kaiserlichen Akademie der Wissenschaften in Wien, Mathematisch-Naturwissenschaftliche Klasse, Abteilung IIa. In German. Proves that a bounded sequence of monotone functions has a subsequence that converges at each point, the selection theorem of Chapter 5.
- **Über stochastische Asymptoten und Grenzwerte** - E. Slutsky, 1925, bài báo, Metron. Slutsky's paper on limits of random sequences, with the theorem on sums, products and quotients of a sequence converging in law and a sequence converging in probability to a constant.
- **Additive set-functions in abstract spaces** - A. D. Alexandroff, 1943, bài báo, Matematicheskii Sbornik (N.S.). The third part of a long paper on measures on topological spaces. It gives the equivalent forms of weak convergence that are now called the portmanteau theorem.
- [Convergence of random processes and limit theorems in probability theory](https://doi.org/10.1137/1101016) - Yu. V. Prokhorov, 1956, bài báo, Theory of Probability and Its Applications. Proves that a family of laws on a complete separable metric space is relatively compact if and only if it is tight, defines the metric on laws that now has his name, and applies both to random processes.
- [Limit theorems for stochastic processes](https://doi.org/10.1137/1101022) - A. V. Skorokhod, 1956, bài báo, Theory of Probability and Its Applications. Introduces the topologies on paths with jumps, and shows that weak convergence on a complete separable metric space can be realized by almost sure convergence on one probability space.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 6. Hàm đặc trưng và định lý liên tục Lévy

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/p3/characteristic-functions/).

Khái niệm chính: biến ngẫu nhiên phức, hàm đặc trưng, công thức nghịch đảo, định lý liên tục Lévy, phương pháp Cramér-Wold, định lý Bochner.

- **Théorie analytique des probabilités** - Pierre-Simon Laplace, 1812, sách (miễn phí), Courcier. In French. Extends the approximation of de Moivre to sums of many independent errors with a general law, the first form of the central limit theorem, and applies it to the method of least squares.
- **Calcul des probabilités** - Paul Lévy, 1925, sách, Gauthier-Villars. In French. Lévy's first book on probability, with characteristic functions, stable laws and the distance between distribution functions that now has his name.
- **Vorlesungen über Fouriersche Integrale** - Salomon Bochner, 1932, sách, Akademische Verlagsgesellschaft. In German. Lectures on Fourier integrals, with the theorem that the continuous positive definite functions are the Fourier transforms of finite measures.
- **An Introduction to Probability Theory and Its Applications, Volume II** - William Feller, 1971, sách, Wiley. The second volume, on laws with densities, characteristic functions, Bochner's theorem, stable and infinitely divisible laws, and limit theorems.
- **Probability and Measure** - Patrick Billingsley, 1995, sách, Wiley. The graduate text that builds probability on measure theory. Read it after N6 for the general proofs this volume only states.
- **Probability: Theory and Examples** - Rick Durrett, 2019, sách, Cambridge University Press. A graduate text on measure-theoretic probability with many examples, from the laws of large numbers through martingales and Markov chains to Brownian motion. Its order of topics is close to that of P3.
- **Nouvelle forme du théorème sur la limite de probabilité** - Aleksandr Mikhailovich Lyapunov, 1901, bài báo, Mémoires de l'Académie impériale des sciences de St.-Pétersbourg, Classe physico-mathématique. In French. Proves the central limit theorem for independent summands with finite moments of an order larger than 2, by characteristic functions.
- [Some theorems on distribution functions](https://doi.org/10.1112/jlms/s1-11.4.290) - Harald Cramér và Herman Wold, 1936, bài báo, Journal of the London Mathematical Society. Shows that the law of a random vector is fixed by the laws of its linear combinations, the device that reduces limit theorems for vectors to the line.
- **Remarks on characteristic functions** - George Pólya, 1949, bài báo hội nghị, Proceedings of the Berkeley Symposium on Mathematical Statistics and Probability. Gives the criterion that an even, continuous function that is convex and decreasing on the positive half line, with the value 1 at 0, is a characteristic function.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 7. Định lý Lindeberg-Feller và các kết quả liên quan

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/p3/lindeberg-feller/).

Khái niệm chính: mảng tam giác, điều kiện Lindeberg, điều kiện Lyapunov, định lý Lindeberg-Feller, vectơ Gauss, định lý Berry-Esseen, phân phối ổn định, miền hấp dẫn và 1 khái niệm khác.

- **Calcul des probabilités** - Paul Lévy, 1925, sách, Gauthier-Villars. In French. Lévy's first book on probability, with characteristic functions, stable laws and the distance between distribution functions that now has his name.
- **Limit Distributions for Sums of Independent Random Variables** - Boris V. Gnedenko và Andrey N. Kolmogorov, 1954, sách, Addison-Wesley. Translated from the Russian edition of 1949 by Kai Lai Chung. The classical account of infinitely divisible and stable laws, their domains of attraction, and limit theorems for triangular arrays.
- **An Introduction to Probability Theory and Its Applications, Volume II** - William Feller, 1971, sách, Wiley. The second volume, on laws with densities, characteristic functions, Bochner's theorem, stable and infinitely divisible laws, and limit theorems.
- **Probability and Measure** - Patrick Billingsley, 1995, sách, Wiley. The graduate text that builds probability on measure theory. Read it after N6 for the general proofs this volume only states.
- **Probability: Theory and Examples** - Rick Durrett, 2019, sách, Cambridge University Press. A graduate text on measure-theoretic probability with many examples, from the laws of large numbers through martingales and Markov chains to Brownian motion. Its order of topics is close to that of P3.
- [On the criterion that a given system of deviations from the probable in the case of a correlated system of variables is such that it can be reasonably supposed to have arisen from random sampling](https://doi.org/10.1080/14786440009463897) - Karl Pearson, 1900, bài báo (miễn phí), The London, Edinburgh, and Dublin Philosophical Magazine and Journal of Science, Series 5. The chi-squared test of fit and the chi-squared law.
- [The accuracy of the Gaussian approximation to the sum of independent variates](https://doi.org/10.1090/S0002-9947-1941-0003498-3) - Andrew C. Berry, 1941, bài báo (miễn phí), Transactions of the American Mathematical Society. Bounds the distance between the distribution function of a standardized sum and the normal one by a constant times the third absolute moment divided by the square root of n.
- **Nouvelle forme du théorème sur la limite de probabilité** - Aleksandr Mikhailovich Lyapunov, 1901, bài báo, Mémoires de l'Académie impériale des sciences de St.-Pétersbourg, Classe physico-mathématique. In French. Proves the central limit theorem for independent summands with finite moments of an order larger than 2, by characteristic functions.
- [Eine neue Herleitung des Exponentialgesetzes in der Wahrscheinlichkeitsrechnung](https://doi.org/10.1007/BF01494395) - Jarl Waldemar Lindeberg, 1922, bài báo, Mathematische Zeitschrift. In German. Proves the central limit theorem for independent summands that need not have the same law, under the condition now named after Lindeberg, by replacing the summands with normal variables one at a time.
- [Über den zentralen Grenzwertsatz der Wahrscheinlichkeitsrechnung](https://doi.org/10.1007/BF01218878) - William Feller, 1936, bài báo, Mathematische Zeitschrift. In German. Proves that Lindeberg's condition is also necessary for the central limit theorem when each summand is small compared with the whole sum.
- **On the Liapounoff limit of error in the theory of probability** - Carl-Gustav Esseen, 1942, bài báo, Arkiv för Matematik, Astronomi och Fysik. Proves the bound of Berry independently, with the same order 1/sqrt(n), and gives a first value of the constant.
- [A method for simulating stable random variables](https://doi.org/10.1080/01621459.1976.10480344) - John M. Chambers, Colin L. Mallows và cs., 1976, bài báo, Journal of the American Statistical Association. Gives a formula that turns a uniform angle and an exponential variable into a value of a stable law.
- [On the absolute constants in the Berry-Esseen type inequalities for identically distributed summands](https://arxiv.org/abs/1111.6554) - Irina Shevtsova, 2011, trang web (miễn phí), arXiv, 1111.6554. Shows that the constant of the Berry-Esseen inequality for independent identically distributed summands can be taken as 0.4748.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 8. Độ lệch lớn và định lý Cramér

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/p3/large-deviations/).

Khái niệm chính: hàm sinh tích lũy, biến đổi Legendre, hàm tốc độ, phép nghiêng mũ, định lý Cramér, nguyên lý độ lệch lớn, entropy tương đối, phương pháp kiểu và 1 khái niệm khác.

- **An Introduction to Probability Theory and Its Applications, Volume II** - William Feller, 1971, sách, Wiley. The second volume, on laws with densities, characteristic functions, Bochner's theorem, stable and infinitely divisible laws, and limit theorems.
- **Large Deviations Techniques and Applications** - Amir Dembo và Ofer Zeitouni, 1998, sách, Springer. The standard graduate text on large deviations, from Cramér's and Sanov's theorems on finite alphabets to the general theory and its uses in statistics and physics.
- **Probability: Theory and Examples** - Rick Durrett, 2019, sách, Cambridge University Press. A graduate text on measure-theoretic probability with many examples, from the laws of large numbers through martingales and Markov chains to Brownian motion. Its order of topics is close to that of P3.
- [Sur un nouveau théorème-limite de la théorie des probabilités](https://arxiv.org/abs/1802.05988) - Harald Cramér, 1938, chương sách (miễn phí), Colloque consacré à la théorie des probabilités, Actualités scientifiques et industrielles 736. In French; the link is an English translation by Hugo Touchette. Finds the exact exponential rate of the tail of a sum of independent variables by a change of the law, and so starts the theory of large deviations.
- [A measure of asymptotic efficiency for tests of a hypothesis based on the sum of observations](https://doi.org/10.1214/aoms/1177729330) - Herman Chernoff, 1952, bài báo (miễn phí), Annals of Mathematical Statistics. Bounds the tails of a sum of independent variables with the moment generating function, and finds their exact exponential rate.
- **On the probability of large deviations of random variables** - Ivan N. Sanov, 1957, bài báo, Matematicheskii Sbornik. In Russian. Shows that the probability that the empirical law of a sample lies in a set of laws decays exponentially, with the smallest relative entropy in the set as the rate.
- [Probability inequalities for sums of bounded random variables](https://doi.org/10.1080/01621459.1963.10500830) - Wassily Hoeffding, 1963, bài báo, Journal of the American Statistical Association. Proves the exponential bound for sums of independent bounded variables that now carries the name of Hoeffding, with the lemma on the mgf of a bounded variable.
- [Asymptotic probabilities and differential equations](https://doi.org/10.1002/cpa.3160190303) - S. R. Srinivasa Varadhan, 1966, bài báo, Communications on Pure and Applied Mathematics. Gives the general definition of a large deviation principle and the lemma on the exponential integrals of functions under such a principle.
- **I. Approximerad framställning af sannolikhetsfunktionen. II. Återförsäkring af kollektivrisker** - Filip Lundberg, 1903, luận án, Uppsala University. In Swedish. Models the surplus of an insurance company by a compound Poisson process, the start of the theory of ruin; the exponential bound on the ruin probability carries his name.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 9. Kỳ vọng có điều kiện

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/p3/conditional-expectations/).

Khái niệm chính: xác suất có điều kiện theo σ-đại số, độc lập có điều kiện, hạch xác suất, phân phối có điều kiện chính quy, phép phân rã độ đo.

- **Essai philosophique sur les probabilités** - Pierre-Simon Laplace, 1814, sách (miễn phí), Courcier. In French. A book for the general reader without formulas, written up from lectures that Laplace gave at the École Normale in 1795. It defines the probability of an event as the number of favourable cases divided by the number of all possible cases, when the cases are equally possible. An English translation by Truscott and Emory, A Philosophical Essay on Probabilities, appeared with Wiley in 1902.
- **Grundbegriffe der Wahrscheinlichkeitsrechnung** - Andrey N. Kolmogorov, 1933, sách, Springer. The short book that set probability on the axioms of a measure space with total mass 1. An English translation, Foundations of the Theory of Probability, appeared with Chelsea in 1950.
- **Stochastic Processes** - Joseph L. Doob, 1953, sách, Wiley. Builds the theory of stochastic processes and martingales on the conditional expectation given a σ-algebra. The ISBN is that of the Wiley Classics reprint of 1990.
- **Probability with Martingales** - David Williams, 1991, sách, Cambridge University Press. A short course on measure-theoretic probability built around Doob's theory of martingales in discrete time. The ISBN is that of the paperback.
- **Probability and Measure** - Patrick Billingsley, 1995, sách, Wiley. The graduate text that builds probability on measure theory. Read it after N6 for the general proofs this volume only states.
- **Probability: Theory and Examples** - Rick Durrett, 2019, sách, Cambridge University Press. A graduate text on measure-theoretic probability with many examples, from the laws of large numbers through martingales and Markov chains to Brownian motion. Its order of topics is close to that of P3.
- [Sur une généralisation des intégrales de M. J. Radon](https://doi.org/10.4064/fm-15-1-131-179) - Otton Nikodym, 1930, bài báo (miễn phí), Fundamenta Mathematicae. In French. Extends Radon's integral and his density theorem from the Borel sets of ℝ^n to countably additive set functions on an abstract σ-algebra.
- **A new approach to linear filtering and prediction problems** - Rudolf E. Kalman, 1960, bài báo, Journal of Basic Engineering. Estimates the state of a linear system from noisy measurements by a recursion that updates the conditional mean and the error covariance with each new measurement. This recursion is now called the Kalman filter.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 10. Martingale

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/p3/martingales/).

Khái niệm chính: bộ lọc, thích nghi, martingale, martingale dưới, martingale trên, khả đoán, phép biến đổi martingale, thời điểm dừng và 7 khái niệm khác.

- **Théorie de l'addition des variables aléatoires** - Paul Lévy, 1937, sách, Gauthier-Villars. Studies sums of dependent variables whose conditional mean, given the past terms, is zero, the condition that defines a martingale.
- **Étude critique de la notion de collectif** - Jean Ville, 1939, sách, Gauthier-Villars. Ville's thesis. It names the martingale as a betting system, proves the maximal inequality for nonnegative martingales, and shows that martingales test randomness better than the selection rules of von Mises.
- **Stochastic Processes** - Joseph L. Doob, 1953, sách, Wiley. Builds the theory of stochastic processes and martingales on the conditional expectation given a σ-algebra. The ISBN is that of the Wiley Classics reprint of 1990.
- **Probability with Martingales** - David Williams, 1991, sách, Cambridge University Press. A short course on measure-theoretic probability built around Doob's theory of martingales in discrete time. The ISBN is that of the paperback.
- **The Probabilistic Method** - Noga Alon và Joel H. Spencer, 2016, sách, Wiley. The standard book on the probabilistic method in combinatorics, from linearity of expectation and the large cut to the deletion method and the local lemma.
- **Probability: Theory and Examples** - Rick Durrett, 2019, sách, Cambridge University Press. A graduate text on measure-theoretic probability with many examples, from the laws of large numbers through martingales and Markov chains to Brownian motion. Its order of topics is close to that of P3.
- [Regularity properties of certain families of chance variables](https://doi.org/10.1090/S0002-9947-1940-0002052-6) - J. L. Doob, 1940, bài báo, Transactions of the American Mathematical Society. Proves the first convergence theorems for the families that Doob later called martingales.
- [On cumulative sums of random variables](https://doi.org/10.1214/aoms/1177731235) - Abraham Wald, 1944, bài báo, The Annals of Mathematical Statistics. Proves that the mean of a sum of independent terms up to a stopping time is the mean number of terms times the mean of one term, the identity used in sequential analysis.
- [Probability inequalities for sums of bounded random variables](https://doi.org/10.1080/01621459.1963.10500830) - Wassily Hoeffding, 1963, bài báo, Journal of the American Statistical Association. Proves the exponential bound for sums of independent bounded variables that now carries the name of Hoeffding, with the lemma on the mgf of a bounded variable.
- [Weighted sums of certain dependent random variables](https://doi.org/10.2748/tmj/1178243286) - Kazuoki Azuma, 1967, bài báo, Tôhoku Mathematical Journal. Extends the exponential bounds of Hoeffding from independent sums to martingales with bounded increments.
- [Longest common subsequences of two random sequences](https://doi.org/10.2307/3212444) - Václav Chvátal và David Sankoff, 1975, bài báo, Journal of Applied Probability. Proves that the mean length of a longest common subsequence of two random words grows linearly, and bounds the constant.
- [A martingale approach to the study of occurrence of sequence patterns in repeated experiments](https://doi.org/10.1214/aop/1176994578) - Shuo-Yen Robert Li, 1980, bài báo, The Annals of Probability. Finds the mean waiting time of a pattern with a casino of gamblers and the optional stopping theorem.
- [String overlaps, pattern matching, and nontransitive games](https://doi.org/10.1016/0097-3165(81)90005-4) - L. J. Guibas và A. M. Odlyzko, 1981, bài báo, Journal of Combinatorial Theory, Series A. Introduces the correlation polynomial of a word, finds the generating function of the words that avoid a pattern, and proves Conway's rule for Penney's game.
- [Sharp concentration of the chromatic number on random graphs G_{n,p}](https://doi.org/10.1007/BF02579208) - E. Shamir và J. Spencer, 1987, bài báo, Combinatorica. Uses the vertex exposure martingale to show that the chromatic number of a random graph is within O(√n) of its mean with high probability.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 11. Hội tụ martingale

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/p3/martingale-convergence/).

Khái niệm chính: bình Pólya, lần vượt lên, bất đẳng thức lần vượt lên, định lý hội tụ martingale, martingale khả tích đều, martingale đóng, định lý đi lên của Lévy, luật 0-1 của Lévy và 2 khái niệm khác.

- **Théorie de l'addition des variables aléatoires** - Paul Lévy, 1937, sách, Gauthier-Villars. Studies sums of dependent variables whose conditional mean, given the past terms, is zero, the condition that defines a martingale.
- **Stochastic Processes** - Joseph L. Doob, 1953, sách, Wiley. Builds the theory of stochastic processes and martingales on the conditional expectation given a σ-algebra. The ISBN is that of the Wiley Classics reprint of 1990.
- **Probability with Martingales** - David Williams, 1991, sách, Cambridge University Press. A short course on measure-theoretic probability built around Doob's theory of martingales in discrete time. The ISBN is that of the paperback.
- **Probability: Theory and Examples** - Rick Durrett, 2019, sách, Cambridge University Press. A graduate text on measure-theoretic probability with many examples, from the laws of large numbers through martingales and Markov chains to Brownian motion. Its order of topics is close to that of P3.
- [La prévision : ses lois logiques, ses sources subjectives](https://www.numdam.org/item/AIHP_1937__7_1_1_0/) - Bruno de Finetti, 1937, bài báo (miễn phí), Annales de l'Institut Henri Poincaré. Proves that an exchangeable sequence of events is a mixture of independent sequences with a common chance, and uses it to found subjective probability.
- [Symmetric measures on Cartesian products](https://doi.org/10.1090/S0002-9947-1955-0076206-8) - Edwin Hewitt và Leonard J. Savage, 1955, bài báo (miễn phí), Transactions of the American Mathematical Society. Studies the probabilities on a countable product that do not change under finite permutations of the coordinates. Proves de Finetti's theorem in general and the 0-1 law for symmetric events of an independent identically distributed sequence.
- [Über die Statistik verketteter Vorgänge](https://doi.org/10.1002/zamm.19230030407) - F. Eggenberger và G. Pólya, 1923, bài báo, Zeitschrift für Angewandte Mathematik und Mechanik. Introduces the urn in which each drawn ball is returned with one more ball of its colour, as a model of contagion.
- [Regularity properties of certain families of chance variables](https://doi.org/10.1090/S0002-9947-1940-0002052-6) - J. L. Doob, 1940, bài báo, Transactions of the American Mathematical Society. Proves the first convergence theorems for the families that Doob later called martingales.
- [On equivalence of infinite product measures](https://doi.org/10.2307/1969123) - Shizuo Kakutani, 1948, bài báo, Annals of Mathematics. Proves that two infinite products of equivalent probability measures are either equivalent or mutually singular, and gives the criterion by the product of the Hellinger integrals.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 12. Quá trình Markov

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/p3/markov-processes/).

Khái niệm chính: hạch Markov, xích chính tắc, định lý Ionescu-Tulcea, tính Markov mạnh, quá trình Poisson, phép tỉa, xích Markov thời gian liên tục, xích nhảy và 4 khái niệm khác.

- [Markov Chains and Mixing Times](https://pages.uoregon.edu/dlevin/MARKOV/) - David A. Levin, Yuval Peres và cs., 2017, sách (miễn phí), American Mathematical Society. The standard text on how fast a chain converges, with total variation distance and coupling as the main tools.
- **Poisson Processes** - J. F. C. Kingman, 1993, sách, Clarendon Press, Oxford. A short book on Poisson processes in general spaces, with the superposition, mapping, colouring and marking theorems.
- **Markov Chains** - J. R. Norris, 1997, sách, Cambridge University Press. A short and careful first text on discrete and continuous time chains, with first step analysis, recurrence and the ergodic theorem.
- **Probability: Theory and Examples** - Rick Durrett, 2019, sách, Cambridge University Press. A graduate text on measure-theoretic probability with many examples, from the laws of large numbers through martingales and Markov chains to Brownian motion. Its order of topics is close to that of P3.
- **Sandsynlighedsregning og telefonsamtaler** - A. K. Erlang, 1909, bài báo (miễn phí), Nyt Tidsskrift for Matematik B. In Danish. Shows that the calls at a telephone exchange arrive as a Poisson stream, the first use of the Poisson process for traffic.
- **Rasprostranenie zakona bol'shikh chisel na velichiny, zavisyashchie drug ot druga** - Andrei A. Markov, 1906, bài báo, Izvestiya Fiziko-matematicheskogo obshchestva pri Kazanskom universitete, 2-ya seriya. In Russian. The title means "The extension of the law of large numbers to quantities that depend on each other". The first paper on the chains that now carry the name of Markov, used in Section 9.1.
- [Über die analytischen Methoden in der Wahrscheinlichkeitsrechnung](https://doi.org/10.1007/BF01457949) - Andrey Kolmogorov, 1931, bài báo, Mathematische Annalen. In German. Sets up Markov processes in continuous time by their transition functions, and derives the forward and backward differential equations for them.
- **Mesures dans les espaces produits** - C. T. Ionescu Tulcea, 1949, bài báo, Atti della Accademia Nazionale dei Lincei, Rendiconti, Classe di Scienze Fisiche, Matematiche e Naturali (8). In French. Builds a probability on an infinite product of measurable spaces from a sequence of kernels, with no topology on the spaces.
- [Exact stochastic simulation of coupled chemical reactions](https://doi.org/10.1021/j100540a008) - Daniel T. Gillespie, 1977, bài báo, The Journal of Physical Chemistry. Simulates a chain in continuous time from its rates by exponential holding times and jumps, the method now named after Gillespie.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 13. Bước đầu về chuyển động Brown

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/p3/brownian-motion/).

Khái niệm chính: quá trình Gauss, chuyển động Brown, các hàm Schauder, độ đo Wiener, phép co giãn Brown, biến phân bậc hai.

- **Processus stochastiques et mouvement brownien** - Paul Lévy, 1948, sách, Gauthier-Villars. In French. Studies Brownian motion through its paths, with the midpoint construction, the law of the maximum, local behaviour and the arcsine laws.
- **An invariance principle for certain probability limit theorems** - Monroe D. Donsker, 1951, sách, American Mathematical Society. Proves that the rescaled partial sums of independent variables with mean zero and finite variance converge in law to Brownian motion, so that limits of functionals of the walk can be found from any one walk.
- **An Introduction to Probability Theory and Its Applications, Volume I** - William Feller, 1968, sách, Wiley. The classic first course on discrete probability, with many worked problems on coin tossing, random walks and occupancy.
- **Convergence of Probability Measures** - Patrick Billingsley, 1999, sách, Wiley. The second edition of the standard text on weak convergence in metric spaces. Section 6 has Prokhorov's theorem, Skorokhod's representation and the Lévy-Prokhorov metric.
- **Brownian Motion** - Peter Mörters và Yuval Peres, 2010, sách, Cambridge University Press. A graduate text on Brownian motion through its paths, with Lévy's construction, nowhere differentiability, the reflection principle, Donsker's theorem and the fractal properties of the paths.
- **Probability: Theory and Examples** - Rick Durrett, 2019, sách, Cambridge University Press. A graduate text on measure-theoretic probability with many examples, from the laws of large numbers through martingales and Markov chains to Brownian motion. Its order of topics is close to that of P3.
- [Théorie de la spéculation](https://doi.org/10.24033/asens.476) - Louis Bachelier, 1900, bài báo (miễn phí), Annales scientifiques de l'École Normale Supérieure, 3e série. In French. Models the price of a bond on the Paris exchange as a limit of random walks, finds the Gaussian law with variance proportional to time and the law of the maximum by reflection.
- **Nonincrease everywhere of the Brownian motion process** - Aryeh Dvoretzky, Paul Erdős và cs., 1961, bài báo hội nghị (miễn phí), Proceedings of the Fourth Berkeley Symposium on Mathematical Statistics and Probability, Volume 2. Proves that almost every Brownian path has no point of increase. The method, which bounds the chance of a few small consecutive increments, gives a short proof of nowhere differentiability.
- [Über die von der molekularkinetischen Theorie der Wärme geforderte Bewegung von in ruhenden Flüssigkeiten suspendierten Teilchen](https://doi.org/10.1002/andp.19053220806) - Albert Einstein, 1905, bài báo, Annalen der Physik. In German. Shows that the displacement of a small particle in a liquid has a Gaussian law whose variance grows linearly in time, and links the rate to the number of molecules in a mole.
- [Differential-space](https://doi.org/10.1002/sapm192321131) - Norbert Wiener, 1923, bài báo, Journal of Mathematics and Physics. Builds a measure on the space of continuous functions under which the increments are independent and Gaussian, the first rigorous construction of Brownian motion, and shows that almost every path is continuous.
- [Notes on random functions](https://doi.org/10.1007/BF01474606) - R. E. A. C. Paley, Norbert Wiener và cs., 1933, bài báo, Mathematische Zeitschrift. Proves that almost every path of Brownian motion is nowhere differentiable, and studies random Fourier series.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

## Khóa học

- [6.436J Fundamentals of Probability](https://ocw.mit.edu/courses/6-436j-fundamentals-of-probability-fall-2018/) - MIT OpenCourseWare, Yury Polyanskiy, Fall 2018, đề thi, bài giảng, bài tập (miễn phí). A rigorous first graduate course with lecture notes, problem sets and exams on probability spaces, random variables, expectation, transforms, Poisson processes, Markov chains and the limit theorems.
- [18.175 Theory of Probability](https://ocw.mit.edu/courses/18-175-theory-of-probability-spring-2014/) - MIT OpenCourseWare, Scott Sheffield, Spring 2014, bài giảng, bài tập (miễn phí). Lecture notes and problem sets on measure theoretic probability, sums of independent random variables, the central limit theorem, infinitely divisible laws, conditioning, martingales and Brownian motion.
- [Part III Advanced Probability](https://www.statslab.cam.ac.uk/~ps422/advprob.html) - University of Cambridge, Perla Sousi, Michaelmas 2011, bài giảng, bài tập (miễn phí). Lecture notes and four example sheets on conditional expectation, martingales, weak convergence, large deviations, Brownian motion and Poisson random measures.

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- [Charles-Jean de la Vallée Poussin](https://mathshistory.st-andrews.ac.uk/Biographies/Vallee_Poussin/) - 1866 đến 1962, Analytic number theory and analysis. Proved the prime number theorem in 1896, also for primes in arithmetic progressions, and gave the first zero free region of the zeta function with an error term. Các tập: [N5](../volumes/N5-complex-analysis.md), [T1](../volumes/T1-elementary-number-theory.md), [T2](../volumes/T2-algebraic-number-theory.md), [T3](../volumes/T3-analytic-number-theory.md), [P3](../volumes/P3-probability-theory.md). Số công trình được trích dẫn: 3.
- [Georg Cantor](https://mathshistory.st-andrews.ac.uk/Biographies/Cantor/) - 1845 đến 1918, Set theory and real analysis. Founded set theory, proved that the rational and algebraic numbers are countable but the real numbers are not, and built the transfinite ordinal and cardinal numbers. Các tập: [F1](../volumes/F1-proofs.md), [F2](../volumes/F2-logic.md), [F3](../volumes/F3-set-theory.md), [F4](../volumes/F4-formal-mathematics.md), [A5](../volumes/A5-galois-theory.md), [N1](../volumes/N1-calculus.md), [N3](../volumes/N3-real-analysis.md), [N6](../volumes/N6-measure.md) và 3 tập khác. Số công trình được trích dẫn: 9.
- [Andrey N. Kolmogorov](https://mathshistory.st-andrews.ac.uk/Biographies/Kolmogorov/) - 1903 đến 1987, Probability theory, analysis and turbulence. Gave probability its axioms in measure theory, with conditional expectation, the extension theorem and the strong law of large numbers that the probability volumes build on. Các tập: [S21](../volumes/S21-counting-and-probability.md), [F5](../volumes/F5-computability.md), [N6](../volumes/N6-measure.md), [N8](../volumes/N8-fourier-analysis.md), [N10](../volumes/N10-dynamical-systems.md), [N13](../volumes/N13-harmonic-analysis.md), [N16](../volumes/N16-ergodic-theory.md), [G13](../volumes/G13-schemes.md) và 6 tập khác. Số công trình được trích dẫn: 15.
- [Patrick Billingsley](https://news.uchicago.edu/story/patrick-billingsley-probability-theorist-and-actor-1925-2011) - 1925 đến 2011, Probability theory. Wrote Probability and Measure and Convergence of Probability Measures, two graduate texts on measure-theoretic probability and weak convergence. Các tập: [N6](../volumes/N6-measure.md), [P1](../volumes/P1-probability.md), [P2](../volumes/P2-statistics.md), [P3](../volumes/P3-probability-theory.md), [P4](../volumes/P4-stochastic-processes.md). Số công trình được trích dẫn: 3.
- [Paul Erdős](https://mathshistory.st-andrews.ac.uk/Biographies/Erdos/) - 1913 đến 1996, Combinatorics, graph theory and number theory. Proved the random lower bound for Ramsey numbers and started the theory of random graphs with Rényi; the probabilistic method of D4 and many extremal theorems of D3 and D7 come from his papers. Các tập: [F2](../volumes/F2-logic.md), [F9](../volumes/F9-forcing.md), [N16](../volumes/N16-ergodic-theory.md), [G1](../volumes/G1-topology.md), [T1](../volumes/T1-elementary-number-theory.md), [T8](../volumes/T8-diophantine-approximation.md), [D1](../volumes/D1-discrete-mathematics.md), [D2](../volumes/D2-combinatorics.md) và 6 tập khác. Số công trình được trích dẫn: 52.
- [Paul Lévy](https://mathshistory.st-andrews.ac.uk/Biographies/Levy_Paul/) - 1886 đến 1971, Probability theory. Built much of the theory of Brownian motion and of sums of independent variables, with characteristic functions, the continuity theorem, stable laws and martingales. Các tập: [N1](../volumes/N1-calculus.md), [N16](../volumes/N16-ergodic-theory.md), [P3](../volumes/P3-probability-theory.md), [P4](../volumes/P4-stochastic-processes.md), [P6](../volumes/P6-stochastic-calculus.md), [P8](../volumes/P8-high-dimensional-probability.md). Số công trình được trích dẫn: 7.
- [William Feller](https://mathshistory.st-andrews.ac.uk/Biographies/Feller/) - 1906 đến 1970, Probability theory. Wrote the two volumes of An Introduction to Probability Theory and Its Applications, and proved the converse of the Lindeberg central limit theorem. Các tập: [S21](../volumes/S21-counting-and-probability.md), [D1](../volumes/D1-discrete-mathematics.md), [P1](../volumes/P1-probability.md), [P3](../volumes/P3-probability-theory.md), [P4](../volumes/P4-stochastic-processes.md). Số công trình được trích dẫn: 5.
- [Aleksandr Khinchin](https://mathshistory.st-andrews.ac.uk/Biographies/Khinchin/) - 1894 đến 1959, Probability, metric number theory and continued fractions. Proved the Khinchin inequality and the law of the iterated logarithm, and wrote short books on continued fractions and on the mathematical basis of statistical mechanics. Các tập: [N13](../volumes/N13-harmonic-analysis.md), [N16](../volumes/N16-ergodic-theory.md), [T8](../volumes/T8-diophantine-approximation.md), [P1](../volumes/P1-probability.md), [P3](../volumes/P3-probability-theory.md), [P4](../volumes/P4-stochastic-processes.md), [P8](../volumes/P8-high-dimensional-probability.md). Số công trình được trích dẫn: 10.
- [Alfréd Rényi](https://mathshistory.st-andrews.ac.uk/Biographies/Renyi/) - 1921 đến 1970, Probability theory and random graphs. Started the theory of random graphs with Erdős in 1959 and 1960, and proved the friendship theorem with Erdős and Sós; D4 and D3 use these papers. Các tập: [N16](../volumes/N16-ergodic-theory.md), [D3](../volumes/D3-graph-theory.md), [D4](../volumes/D4-probabilistic-method.md), [D11](../volumes/D11-olympiad-combinatorics.md), [P3](../volumes/P3-probability-theory.md). Số công trình được trích dẫn: 9.
- **Francesco Paolo Cantelli** - Các tập: [N6](../volumes/N6-measure.md), [P1](../volumes/P1-probability.md), [P2](../volumes/P2-statistics.md), [P3](../volumes/P3-probability-theory.md). Số công trình được trích dẫn: 2.
- [George Pólya](https://mathshistory.st-andrews.ac.uk/Biographies/Polya/) - 1887 đến 1985, Probability, analysis and combinatorics. Proved that the simple random walk returns to its start in one and two dimensions but not in three, and named the central limit theorem. Các tập: [S2](../volumes/S2-adding-and-subtracting.md), [S3](../volumes/S3-multiplying-and-dividing.md), [S4](../volumes/S4-big-numbers.md), [S5](../volumes/S5-fractions.md), [S8](../volumes/S8-patterns-rules-and-data.md), [S11](../volumes/S11-expressions-and-equations.md), [F1](../volumes/F1-proofs.md), [A3](../volumes/A3-groups.md) và 10 tập khác. Số công trình được trích dẫn: 11.
- **Harald Cramér** - Các tập: [P2](../volumes/P2-statistics.md), [P3](../volumes/P3-probability-theory.md), [P7](../volumes/P7-mathematical-statistics.md). Số công trình được trích dẫn: 3.

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Probability` (`StrongLaw.lean`, `Independence/ZeroOne.lean`, `ConditionalExpectation.lean`, `Martingale` with `Convergence.lean`, `OptionalStopping.lean` and `Upcrossing.lean`, `CentralLimitTheorem.lean`, `Moments/Tilted.lean`), `Mathlib/MeasureTheory/Measure/CharacteristicFunction`, `Mathlib/MeasureTheory/Measure/Portmanteau.lean`, `Mathlib/MeasureTheory/Measure/LevyProkhorovMetric.lean`; Cramér's theorem has little support.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
