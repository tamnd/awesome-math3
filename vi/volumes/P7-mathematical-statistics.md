# P7 Thống kê toán học

Trang này bằng tiếng Anh: [English](../../volumes/P7-mathematical-statistics.md).

[Awesome Math 3.0](../README.md) / [Xác suất và thống kê](../shelves/P-probability-and-statistics.md) / P7

Sau đại học. Trạng thái: đang viết. Độ dài: 450 trang. Đã viết 4 trong số 12 chương.

## Đọc tập này

- [Đọc trực tuyến](https://math3.tamnd.com/vi/read/p7/) - Tập sách trên trang web, theo từng chương.
- [PDF tiếng Anh](https://github.com/tamnd/math3-handbook/releases/latest/download/P7-mathematical-statistics.pdf) - Bản tiếng Anh trong một tệp PDF.
- [EPUB tiếng Anh](https://github.com/tamnd/math3-handbook/releases/latest/download/P7-mathematical-statistics.epub) - Bản tiếng Anh dưới dạng sách điện tử.

## Trước và sau

Đọc trước: [P2 Thống kê](../volumes/P2-statistics.md), [P8 Xác suất nhiều chiều](../volumes/P8-high-dimensional-probability.md).

Đọc tiếp: [P15 High-Dimensional Statistics](../volumes/P15-high-dimensional-statistics.md), [P16 Causal Inference](../volumes/P16-causal-inference.md), [P17 Bayesian Nonparametrics](../volumes/P17-bayesian-nonparametrics.md), [P18 Distribution-Free Inference](../volumes/P18-distribution-free-inference.md).

## Vì sao nên đọc

Which estimator is best, and best in what sense? Mathematical statistics answers with decision theory and asymptotics: it gives lower bounds that no method can beat and shows which methods reach them. This volume is the base of every research volume on statistics in this shelf.

**Cột mốc.** The Hájek-Le Cam convolution theorem and the local asymptotic minimax theorem for locally asymptotically normal models: no regular estimator beats the efficient one, and the maximum likelihood estimator reaches the bound.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Theory of Point Estimation](https://doi.org/10.1007/b98854) - E. L. Lehmann và George Casella, 1998, sách, Springer. The standard graduate text; sufficiency, completeness and exponential families in Chapter 1, unbiased estimation in Chapter 2.
- [Testing Statistical Hypotheses](https://doi.org/10.1007/978-3-030-70578-7) - E. L. Lehmann và Joseph P. Romano, 2022, sách, Springer. The standard graduate text on tests, with sufficiency and exponential families in the first chapters.
- [Asymptotic Statistics](https://doi.org/10.1017/CBO9780511802256) - A. W. van der Vaart, 1998, sách, Cambridge University Press. The graduate text on large-sample theory. Chapter 2 has Slutsky's lemma, Chapter 3 the delta method, Chapter 5 the consistency and asymptotic normality of M-estimators and the maximum likelihood estimator, and Corollary 21.5 the asymptotic normality of sample quantiles.
- [Statistical Methods in Research and Production](https://openlibrary.org/books/OL5337599M) - O. L. Davies và P. L. Goldsmith, 1972, sách, Oliver and Boyd. Edited by Davies and Goldsmith. A handbook for the chemical industry, first published in 1947. The source of the thirty yields of dyestuff from six batches.

## Các chương

### Chương 1. Mô hình thống kê, tính đủ và họ mũ

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/p7/models-sufficiency/).

Khái niệm chính: mô hình bị trội, bổ đề Halmos-Savage, thống kê đủ cực tiểu, không gian tham số tự nhiên, họ mũ đủ hạng, họ mũ cong, ánh xạ trung bình, thống kê đầy đủ bị chặn và 4 khái niệm khác.

- [Theory of Point Estimation](https://doi.org/10.1007/b98854) - E. L. Lehmann và George Casella, 1998, sách, Springer. The standard graduate text; sufficiency, completeness and exponential families in Chapter 1, unbiased estimation in Chapter 2.
- [Testing Statistical Hypotheses](https://doi.org/10.1007/978-3-030-70578-7) - E. L. Lehmann và Joseph P. Romano, 2022, sách, Springer. The standard graduate text on tests, with sufficiency and exponential families in the first chapters.
- [On the mathematical foundations of theoretical statistics](https://doi.org/10.1098/rsta.1922.0009) - R. A. Fisher, 1922, bài báo (miễn phí), Philosophical Transactions of the Royal Society of London. A. Names the criteria of consistency, efficiency and sufficiency. Page 310: A statistic satisfies the criterion of sufficiency when no other statistic which can be calculated from the same sample provides any additional information as to the value of the parameter to be estimated.
- [On distributions admitting a sufficient statistic](https://doi.org/10.1090/S0002-9947-1936-1501854-3) - B. O. Koopman, 1936, bài báo (miễn phí), Transactions of the American Mathematical Society. One of three early papers on the families with a short sufficient statistic for every sample size.
- [Application of the Radon-Nikodym theorem to the theory of sufficient statistics](https://doi.org/10.1214/aoms/1177730032) - Paul R. Halmos và L. J. Savage, 1949, bài báo (miễn phí), The Annals of Mathematical Statistics. Sufficient statistics for dominated families, with the lemma on a countable equivalent subfamily.
- [Sufficient data reduction and exponential families](https://doi.org/10.7146/math.scand.a-10883) - Ole Barndorff-Nielsen và Karl Pedersen, 1968, bài báo (miễn phí), Mathematica Scandinavica. Families with a continuous sufficient statistic of a small dimension are exponential families, under exact conditions.
- **Sur les lois de probabilité à estimation exhaustive** - Georges Darmois, 1935, bài báo, Comptes rendus de l'Académie des sciences, Paris. In French. One of three early papers on the families with a short sufficient statistic for every sample size.
- **Su un teorema concernente le cosiddette statistiche sufficienti** - Jerzy Neyman, 1935, bài báo, Giornale dell'Istituto Italiano degli Attuari. In Italian. The factorization theorem for sufficient statistics.
- [Sufficient statistics and intrinsic accuracy](https://doi.org/10.1017/S0305004100019307) - E. J. G. Pitman, 1936, bài báo, Mathematical Proceedings of the Cambridge Philosophical Society. One of three early papers on the families with a short sufficient statistic for every sample size.
- [Completeness, similar regions, and unbiased estimation. Part I](https://www.jstor.org/stable/25048038) - E. L. Lehmann và Henry Scheffé, 1950, bài báo, Sankhyā: The Indian Journal of Statistics. Introduces complete statistics and proves that an unbiased function of a complete sufficient statistic has the least variance.
- **On statistics independent of a complete sufficient statistic** - D. Basu, 1955, bài báo, Sankhyā: The Indian Journal of Statistics. The source of Basu's theorem on ancillary statistics.
- **On unbiased estimates of uniformly minimum variance** - R. R. Bahadur, 1957, bài báo, Sankhyā: The Indian Journal of Statistics. Complete sufficient statistics and best unbiased estimates.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 2. Lý thuyết quyết định: rủi ro, tính chấp nhận được, quy tắc Bayes và quy tắc minimax

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/p7/decision-theory/).

Khái niệm chính: bài toán quyết định thống kê, quy tắc quyết định, quy tắc quyết định ngẫu nhiên hóa, hàm rủi ro, quy tắc chấp nhận được, quy tắc Bayes, quy tắc Bayes suy rộng, quy tắc minimax và 9 khái niệm khác.

- [Theory of Point Estimation](https://doi.org/10.1007/b98854) - E. L. Lehmann và George Casella, 1998, sách, Springer. The standard graduate text; sufficiency, completeness and exponential families in Chapter 1, unbiased estimation in Chapter 2.
- [Statistical decision functions](https://doi.org/10.1214/aoms/1177730030) - Abraham Wald, 1949, bài báo (miễn phí), The Annals of Mathematical Statistics. The theory of decision problems with minimax rules, least favorable priors and complete classes, before the book of 1950.
- [Some problems in minimax point estimation](https://doi.org/10.1214/aoms/1177729838) - J. L. Hodges và E. L. Lehmann, 1950, bài báo (miễn phí), The Annals of Mathematical Statistics. Finds minimax estimates from Bayes rules with constant risk, among them the one for a proportion.
- [On minimax statistical decision procedures and their admissibility](https://doi.org/10.1214/aoms/1177729690) - Colin R. Blyth, 1951, bài báo (miễn phí), The Annals of Mathematical Statistics. Proves that a rule is admissible by a comparison with the Bayes rules of a sequence of priors.
- [A necessary and sufficient condition for admissibility](https://doi.org/10.1214/aoms/1177728497) - Charles Stein, 1955, bài báo (miễn phí), The Annals of Mathematical Statistics. Characterizes the admissible rules by sequences of priors.
- [Admissible estimators, recurrent diffusions, and insoluble boundary value problems](https://doi.org/10.1214/aoms/1177693318) - L. D. Brown, 1971, bài báo (miễn phí), The Annals of Mathematical Statistics. Links the admissibility of estimates of a normal mean with the recurrence of a diffusion.
- [Estimating a bounded normal mean](https://doi.org/10.1214/aos/1176345527) - George Casella và William E. Strawderman, 1981, bài báo (miễn phí), The Annals of Statistics. Finds the least favorable priors for a normal mean in a short interval; two points are enough up to the half width 1.0567.
- [Estimation of the mean of a multivariate normal distribution](https://doi.org/10.1214/aos/1176345632) - Charles M. Stein, 1981, bài báo (miễn phí), The Annals of Statistics. Computes the risk of shrinkage rules with an integration by parts, and gives an unbiased estimate of the risk.
- [The multiplicative weights update method: a meta-algorithm and applications](https://doi.org/10.4086/toc.2012.v008a006) - Sanjeev Arora, Elad Hazan và cs., 2012, bài báo (miễn phí), Theory of Computing. A survey of the method of multiplicative weights, with games, linear programs and learning.
- [The estimation of the location and scale parameters of a continuous population of any given form](https://doi.org/10.1093/biomet/30.3-4.391) - E. J. G. Pitman, 1939, bài báo, Biometrika. Finds the best equivariant estimators of a location and of a scale.
- [Some applications of the Cramér-Rao inequality](https://doi.org/10.1525/9780520411586-003) - J. L. Hodges và E. L. Lehmann, 1951, bài báo hội nghị, Proceedings of the Second Berkeley Symposium on Mathematical Statistics and Probability. Proves with the Cramér-Rao inequality that the mean of normal data is admissible.
- [Inadmissibility of the usual estimator for the mean of a multivariate normal distribution](https://doi.org/10.1525/9780520313880-018) - Charles Stein, 1956, bài báo hội nghị, Proceedings of the Third Berkeley Symposium on Mathematical Statistics and Probability, Volume 1: Contributions to the Theory of Statistics. Proves that the mean of normal data is admissible in dimensions 1 and 2 and not in higher ones.
- [Data analysis using Stein's estimator and its generalizations](https://doi.org/10.1080/01621459.1975.10479864) - Bradley Efron và Carl Morris, 1975, bài báo, Journal of the American Statistical Association. Applies shrinkage to data; its Table 1 has the batting averages of 18 players in 1970.
- [Stein's paradox in statistics](https://doi.org/10.1038/scientificamerican0577-119) - Bradley Efron và Carl Morris, 1977, bài báo, Scientific American. Explains the batting averages and the paradox of Stein for general readers.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 3. Ước lượng không chệch và cận Cramér-Rao

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/p7/unbiased-estimation/).

Khái niệm chính: ước lượng không chệch của số 0, tham số phiền nhiễu, thông tin hiệu quả, cận Hammersley-Chapman-Robbins, bất đẳng thức van Trees, thống kê U, hạch của thống kê U, mô hình hiệu ứng ngẫu nhiên và 1 khái niệm khác.

- [Mathematical Methods of Statistics](https://doi.org/10.1515/9781400883868) - Harald Cramér, 1946, sách, Princeton University Press. A text of mathematical statistics that proves the lower bound for the variance of an unbiased estimator, found independently of Rao (see kannan2021).
- [Detection, Estimation, and Modulation Theory. Part I](https://zbmath.org/0202.18002) - Harry L. Van Trees, 1968, sách, John Wiley and Sons. A text on signals in noise. The lower bound for the mean squared error of a random parameter has its name from this book. Reprinted in 2001 (doi 10.1002/0471221082).
- [Statistical Methods in Research and Production](https://openlibrary.org/books/OL5337599M) - O. L. Davies và P. L. Goldsmith, 1972, sách, Oliver and Boyd. Edited by Davies and Goldsmith. A handbook for the chemical industry, first published in 1947. The source of the thirty yields of dyestuff from six batches.
- [Theory of Point Estimation](https://doi.org/10.1007/b98854) - E. L. Lehmann và George Casella, 1998, sách, Springer. The standard graduate text; sufficiency, completeness and exponential families in Chapter 1, unbiased estimation in Chapter 2.
- [Asymptotic Statistics](https://doi.org/10.1017/CBO9780511802256) - A. W. van der Vaart, 1998, sách, Cambridge University Press. The graduate text on large-sample theory. Chapter 2 has Slutsky's lemma, Chapter 3 the delta method, Chapter 5 the consistency and asymptotic normality of M-estimators and the maximum likelihood estimator, and Corollary 21.5 the asymptotic normality of sample quantiles.
- [A class of statistics with asymptotically normal distribution](https://doi.org/10.1214/aoms/1177730196) - Wassily Hoeffding, 1948, bài báo (miễn phí), The Annals of Mathematical Statistics. The paper on U-statistics, with their variance and their limit law.
- [Minimum variance estimation without regularity assumptions](https://doi.org/10.1214/aoms/1177729548) - Douglas G. Chapman và Herbert Robbins, 1951, bài báo (miễn phí), The Annals of Mathematical Statistics. A lower bound for the variance of an unbiased estimator that needs no derivatives in the parameter.
- [Applications of the van Trees inequality: a Bayesian Cramér-Rao bound](https://doi.org/10.2307/3318681) - Richard D. Gill và Boris Y. Levit, 1995, bài báo (miễn phí), Bernoulli. Uses the inequality of van Trees for lower bounds in large samples, also for vectors of parameters.
- [Fitting linear mixed-effects models using lme4](https://doi.org/10.18637/jss.v067.i01) - Douglas Bates, Martin Mächler và cs., 2015, bài báo (miễn phí), Journal of Statistical Software. The paper on the R package lme4, which contains the dyestuff data under the name Dyestuff.
- [Information and the accuracy attainable in the estimation of statistical parameters](https://mathscinet.ams.org/mathscinet/relay-station?mr=15748) - C. Radhakrishna Rao, 1945, bài báo, Bulletin of the Calcutta Mathematical Society. Proves the lower bound 1/I for the variance of an unbiased estimator by the Cauchy-Schwarz inequality, and the improvement of an estimator by conditioning on a sufficient statistic. MR0015748. Reprinted in Breakthroughs in Statistics, volume 1 (1992).
- [An empirical approach to economic intelligence in World War II](https://doi.org/10.1080/01621459.1947.10501915) - Richard Ruggles và Henry Brodie, 1947, bài báo, Journal of the American Statistical Association. Estimates of German production from the serial numbers on captured equipment.
- [On estimating restricted parameters](https://doi.org/10.1111/j.2517-6161.1950.tb00056.x) - J. M. Hammersley, 1950, bài báo, Journal of the Royal Statistical Society. Series B. On estimates of a parameter that can take only some values, such as whole numbers. A source of the lower bound for the variance without derivatives. A discussion follows on pages 230-240.
- [Completeness, similar regions, and unbiased estimation. Part I](https://www.jstor.org/stable/25048038) - E. L. Lehmann và Henry Scheffé, 1950, bài báo, Sankhyā: The Indian Journal of Statistics. Introduces complete statistics and proves that an unbiased function of a complete sufficient statistic has the least variance.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 4. Tests: the Neyman-Pearson lemma and uniformly most powerful tests

[Đọc chương này trực tuyến bằng tiếng Anh](https://math3.tamnd.com/read/p7/optimal-tests/).

Khái niệm chính: bổ đề Neyman-Pearson suy rộng, kiểm định không chệch, kiểm định không chệch mạnh nhất đều, kiểm định đồng dạng, cấu trúc Neyman, kiểm định có điều kiện, bất biến cực đại, kiểm định bất biến và 3 khái niệm khác.

- **The Design of Experiments** - Ronald A. Fisher, 1935, sách, Oliver and Boyd. Chapter II opens with the lady who claims to taste whether the milk or the tea was added first, tested with 8 cups, 4 of each kind, in a random order.
- [Statistical Methods in Research and Production](https://openlibrary.org/books/OL5337599M) - O. L. Davies và P. L. Goldsmith, 1972, sách, Oliver and Boyd. Edited by Davies and Goldsmith. A handbook for the chemical industry, first published in 1947. The source of the thirty yields of dyestuff from six batches.
- [Asymptotic Statistics](https://doi.org/10.1017/CBO9780511802256) - A. W. van der Vaart, 1998, sách, Cambridge University Press. The graduate text on large-sample theory. Chapter 2 has Slutsky's lemma, Chapter 3 the delta method, Chapter 5 the consistency and asymptotic normality of M-estimators and the maximum likelihood estimator, and Corollary 21.5 the asymptotic normality of sample quantiles.
- [Testing Statistical Hypotheses](https://doi.org/10.1007/978-3-030-70578-7) - E. L. Lehmann và Joseph P. Romano, 2022, sách, Springer. The standard graduate text on tests, with sufficiency and exponential families in the first chapters.
- [On the problem of the most efficient tests of statistical hypotheses](https://doi.org/10.1098/rsta.1933.0009) - Jerzy Neyman và Egon S. Pearson, 1933, bài báo (miễn phí), Philosophical Transactions of the Royal Society of London. Series A, Containing Papers of a Mathematical or Physical Character. Names the errors of the first kind and of the second kind, and finds the test with the highest power for a fixed chance of an error of the first kind.
- [Invariance, minimax sequential estimation, and continuous time processes](https://doi.org/10.1214/aoms/1177706874) - J. Kiefer, 1957, bài báo (miễn phí), The Annals of Mathematical Statistics. Conditions under which a minimax rule can be found among the invariant rules, for general decision problems and for sequential estimation.
- [E-statistics, group invariance and anytime-valid testing](https://doi.org/10.1214/24-AOS2394) - Muriel Felipe Pérez-Ortiz, Tyron Lardy và cs., 2024, bài báo (miễn phí), The Annals of Statistics. Tests that stay valid at every time, for models with a group. Section 1 describes the condition of Hunt and Stein on the group and gives examples.
- [Neue Begründung der Theorie quadratischer Formen von unendlichvielen Veränderlichen](https://doi.org/10.1515/crll.1909.136.210) - Ernst Hellinger, 1909, bài báo, Journal für die reine und angewandte Mathematik. Quadratic forms in infinitely many variables, with the integrals that now carry the name of the author. In German.
- [Outline of a theory of statistical estimation based on the classical theory of probability](https://doi.org/10.1098/rsta.1937.0005) - Jerzy Neyman, 1937, bài báo, Philosophical Transactions of the Royal Society of London. Series A, Mathematical and Physical Sciences. The theory of confidence intervals, with the confidence level as a property of the method over all samples.
- [Note on the sampling error of the difference between correlated proportions or percentages](https://doi.org/10.1007/BF02295996) - Quinn McNemar, 1947, bài báo, Psychometrika. The test for two proportions that come from the same persons.
- [Completeness, similar regions, and unbiased estimation. Part I](https://www.jstor.org/stable/25048038) - E. L. Lehmann và Henry Scheffé, 1950, bài báo, Sankhyā: The Indian Journal of Statistics. Introduces complete statistics and proves that an unbiased function of a complete sufficient statistic has the least variance.
- [Length of confidence intervals](https://doi.org/10.1080/01621459.1961.10480644) - John W. Pratt, 1961, bài báo, Journal of the American Statistical Association. The mean length of a confidence interval as an integral of the chances to contain false values.
- [The Fisher, Neyman-Pearson theories of testing hypotheses: one theory or two?](https://doi.org/10.1080/01621459.1993.10476404) - E. L. Lehmann, 1993, bài báo, Journal of the American Statistical Association. Lehmann compares the test of significance of Fisher with the decision rule of Neyman and Pearson, and the long dispute between them, and he argues that the two can be joined into one theory.
- [Some history of optimality](https://doi.org/10.1214/09-LNMS5703) - E. L. Lehmann, 2009, bài báo, Institute of Mathematical Statistics Lecture Notes - Monograph Series. Lehmann tells how the theory of best tests and estimates grew. Section 6 is on the theorem of Hunt and Stein and says that the F test has the largest least power against each invariant set of alternatives.
- [Charles Stein and invariance: Beginning with the Hunt-Stein theorem](https://doi.org/10.1214/21-AOS2075) - Morris L. Eaton và Edward I. George, 2021, bài báo, The Annals of Statistics. The history of the theorem of Hunt and Stein and of Stein's later work on invariance.
- [Global optimality under amenable symmetry constraints](https://arxiv.org/abs/2402.07613) - Peter Orbanz, 2024, bản thảo (miễn phí). When an invariant convex problem has an invariant solution, for amenable groups. Section 5.3 states the theorem of Hunt and Stein.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

## Khóa học

- [18.655 Mathematical Statistics](https://ocw.mit.edu/courses/18-655-mathematical-statistics-spring-2016/) - MIT OpenCourseWare, Peter Kempthorne, Spring 2016, đề thi, bài giảng, bài tập (miễn phí). Lecture notes, problem sets and exams on decision theory, estimation, confidence intervals, hypothesis tests, exponential families and large sample theory with asymptotic efficiency.
- [Stats 300B Theory of Statistics II](https://web.stanford.edu/class/stats300b/) - Stanford University, John Duchi, Winter 2021, bài giảng, bài tập (miễn phí). Lecture slides, notes and exercises on asymptotic statistics, uniform central limit theorems, efficiency, contiguity and local asymptotic normality.
- [Stat 210A Theoretical Statistics](https://stat210a.berkeley.edu/fall-2024/) - University of California, Berkeley, Will Fithian, Fall 2024, bài giảng, bài tập (miễn phí). Handwritten lecture notes and homework on sufficiency, exponential families, unbiased, Bayes and minimax estimation, optimal tests, likelihood asymptotics, the bootstrap and multiple testing.

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- [Erich L. Lehmann](https://statistics.berkeley.edu/about/memoriam/memory-erich-lehmann) - 1917 đến 2009, Mathematical statistics. Wrote Testing Statistical Hypotheses and Theory of Point Estimation, and gave completeness and the Lehmann-Scheffé theorem on unbiased estimators of minimum variance. Các tập: [S22](../volumes/S22-statistics.md), [P2](../volumes/P2-statistics.md), [P7](../volumes/P7-mathematical-statistics.md). Số công trình được trích dẫn: 9.
- **Charles Stein** - Các tập: [P7](../volumes/P7-mathematical-statistics.md), [P8](../volumes/P8-high-dimensional-probability.md). Số công trình được trích dẫn: 4.
- [Jerzy Neyman](https://mathshistory.st-andrews.ac.uk/Biographies/Neyman/) - 1894 đến 1981, Mathematical statistics. Proved the Neyman-Pearson lemma on optimal tests with Egon Pearson, and introduced confidence intervals and the theory of sampling from finite populations. Các tập: [S22](../volumes/S22-statistics.md), [P2](../volumes/P2-statistics.md), [P7](../volumes/P7-mathematical-statistics.md). Số công trình được trích dẫn: 4.
- [Bradley Efron](https://dbds.stanford.edu/people/bradley-efron/) - Statistics. Introduced the bootstrap, studied Stein's estimator and cross-validation, gave least angle regression with Hastie, Johnstone and Tibshirani, and wrote Computer Age Statistical Inference with Hastie. Các tập: [P2](../volumes/P2-statistics.md), [P7](../volumes/P7-mathematical-statistics.md), [P8](../volumes/P8-high-dimensional-probability.md), [C5](../volumes/C5-data-analysis.md). Số công trình được trích dẫn: 10.
- **Carl Morris** - Các tập: [P7](../volumes/P7-mathematical-statistics.md). Số công trình được trích dẫn: 2.
- **E. J. G. Pitman** - Các tập: [P7](../volumes/P7-mathematical-statistics.md). Số công trình được trích dẫn: 2.
- [George Casella](https://en.wikipedia.org/wiki/George_Casella) - 1951 đến 2012, Statistics and Monte Carlo methods. Wrote Statistical Inference with Berger and Theory of Point Estimation with Lehmann, two texts for the statistics volumes, and worked on Markov chain Monte Carlo methods. Các tập: [P1](../volumes/P1-probability.md), [P2](../volumes/P2-statistics.md), [P7](../volumes/P7-mathematical-statistics.md). Số công trình được trích dẫn: 3.
- [Joseph L. Hodges](https://statistics.berkeley.edu/about/memoriam/memory-joe-hodges) - 1922 đến 2000, Statistics. Gave the Hodges-Lehmann estimator, the first nearest neighbour rule with Fix, and Hodges' example of a superefficient estimator. Các tập: [P2](../volumes/P2-statistics.md), [P7](../volumes/P7-mathematical-statistics.md), [C5](../volumes/C5-data-analysis.md). Số công trình được trích dẫn: 4.
- [Ronald A. Fisher](https://mathshistory.st-andrews.ac.uk/Biographies/Fisher/) - 1890 đến 1962, Statistics and genetics. Founded much of modern statistics, with maximum likelihood, sufficiency, Fisher information, the analysis of variance and the design of experiments. Các tập: [S21](../volumes/S21-counting-and-probability.md), [S22](../volumes/S22-statistics.md), [A1](../volumes/A1-linear-algebra.md), [D5](../volumes/D5-coding-theory.md), [D7](../volumes/D7-extremal-combinatorics.md), [P2](../volumes/P2-statistics.md), [P7](../volumes/P7-mathematical-statistics.md), [C5](../volumes/C5-data-analysis.md). Số công trình được trích dẫn: 9.

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).
- [Global optimality under amenable symmetry constraints](https://arxiv.org/abs/2402.07613) - Peter Orbanz, 2024, bản thảo (miễn phí). When an invariant convex problem has an invariant solution, for amenable groups. Section 5.3 states the theorem of Hunt and Stein.
- [E-statistics, group invariance and anytime-valid testing](https://doi.org/10.1214/24-AOS2394) - Muriel Felipe Pérez-Ortiz, Tyron Lardy và cs., 2024, bài báo (miễn phí), The Annals of Statistics. Tests that stay valid at every time, for models with a group. Section 1 describes the condition of Hunt and Stein on the group and gives examples.
- [Charles Stein and invariance: Beginning with the Hunt-Stein theorem](https://doi.org/10.1214/21-AOS2075) - Morris L. Eaton và Edward I. George, 2021, bài báo, The Annals of Statistics. The history of the theorem of Hunt and Stein and of Stein's later work on invariance.

### Nghiên cứu gần đây trong kế hoạch

Lugosi and Mendelson (2019) built mean estimators with sub-Gaussian error under only a second moment, and Diakonikolas, Kamath, Kane, Li, Moitra and Stewart (2016) and Lai, Rao and Vempala (2016) gave the first efficient robust estimators in high dimension. Duchi, Jordan and Wainwright (2018) found the minimax rates under local differential privacy. Barber and Candès (2015) controlled the false discovery rate with knockoffs (P18). The Bernstein-von Mises theorem for semiparametric and nonparametric models is still an active field (P17).

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Probability/Decision` (`Risk`, `BayesEstimator.lean`), `Mathlib/Probability/Kernel`; most of statistics has little support.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
