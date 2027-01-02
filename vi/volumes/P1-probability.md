# P1 Xác suất

Trang này bằng tiếng Anh: [English](../../volumes/P1-probability.md).

[Awesome Math 3.0](../README.md) / [Xác suất và thống kê](../shelves/P-probability-and-statistics.md) / P1

Đại học, năm 1. Trạng thái: đã phát hành. Độ dài: 450 trang.

## Đọc tập này

- [Đọc trực tuyến](https://math3.tamnd.com/vi/read/p1/) - Tập sách trên trang web, theo từng chương.
- [PDF](https://github.com/tamnd/math3-handbook/releases/latest/download/P1-probability-vi.pdf) - Bản tiếng Việt của tập sách trong một tệp PDF, từ bản phát hành mới nhất.
- [EPUB](https://github.com/tamnd/math3-handbook/releases/latest/download/P1-probability-vi.epub) - Bản tiếng Việt của tập sách dưới dạng sách điện tử, từ bản phát hành mới nhất.
- [PDF tiếng Anh](https://github.com/tamnd/math3-handbook/releases/latest/download/P1-probability.pdf) - Bản tiếng Anh trong một tệp PDF.
- [EPUB tiếng Anh](https://github.com/tamnd/math3-handbook/releases/latest/download/P1-probability.epub) - Bản tiếng Anh dưới dạng sách điện tử.

## Trước và sau

Đọc trước: [N1 Giải tích](../volumes/N1-calculus.md), [D1 Toán rời rạc](../volumes/D1-discrete-mathematics.md).

Đọc tiếp: [T20 Arithmetic Statistics](../volumes/T20-arithmetic-statistics.md), [D12 Thuật toán](../volumes/D12-algorithms.md), [P2 Thống kê](../volumes/P2-statistics.md), [P3 Lý thuyết xác suất](../volumes/P3-probability-theory.md), [P5 Lý thuyết thông tin](../volumes/P5-information-theory.md), [C6 Xử lý tín hiệu](../volumes/C6-signal-processing.md), [C9 Mật mã học](../volumes/C9-cryptography.md).

## Vì sao nên đọc

Xác suất là toán học của sự bất định, và mọi ngành khoa học đều dùng nó. Tập sách này dạy bạn xây dựng một mô hình xác suất, tính toán với các biến ngẫu nhiên, phân phối và kỳ vọng của chúng, và chứng minh hai định luật làm cho các giá trị trung bình trở nên dự đoán được: luật số lớn và định lý giới hạn trung tâm. Nó cũng giới thiệu xích Markov và mô phỏng, để bạn có thể kiểm tra từng đáp số trên máy tính.

**Cột mốc.** The central limit theorem for independent identically distributed variables with a moment generating function finite near 0, proved by Taylor expansion of the moment generating function (05_year_one.md, chapter 11).

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- **Probability and Random Processes** - Geoffrey Grimmett và David Stirzaker, 2020, sách, Oxford University Press. A full undergraduate text that states the measure theoretic setting early and computes with discrete and continuous variables, as this volume does.
- **An Introduction to Probability Theory and Its Applications, Volume I** - William Feller, 1968, sách, Wiley. The classic first course on discrete probability, with many worked problems on coin tossing, random walks and occupancy.
- **Introduction to Probability** - Joseph K. Blitzstein và Jessica Hwang, 2019, sách (miễn phí), CRC Press. A friendly first course with many stories and puzzles; the authors give a free online edition.
- [Introduction to Probability](https://math.dartmouth.edu/~prob/prob/prob.pdf) - Charles M. Grinstead và J. Laurie Snell, 1997, sách (miễn phí), American Mathematical Society. A free first course with many simulations and historical remarks.
- **Probability and Measure** - Patrick Billingsley, 1995, sách, Wiley. The graduate text that builds probability on measure theory. Read it after N6 for the general proofs this volume only states.

## Các chương

### Chương 1. Không gian xác suất

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/p1/probability-spaces/).

Khái niệm chính: không gian mẫu, kết cục, σ-đại số, không gian đo được, biến cố, độ đo xác suất, không gian xác suất, không gian xác suất rời rạc và 2 khái niệm khác.

- **Essai d'arithmétique morale** - Georges-Louis Leclerc, Comte de Buffon, 1777, sách (miễn phí), Imprimerie Royale. The essay that poses and solves the problem of the needle thrown on a floor with parallel lines, an early problem of geometric probability.
- **Sul problema della misura dei gruppi di punti di una retta** - Giuseppe Vitali, 1905, sách (miễn phí), Tipografia Gamberini e Parmeggiani. A short note, printed in Bologna, that builds a set of reals with no length that is invariant under shifts; the first set that is not measurable.
- [Introduction to Probability](https://math.dartmouth.edu/~prob/prob/prob.pdf) - Charles M. Grinstead và J. Laurie Snell, 1997, sách (miễn phí), American Mathematical Society. A free first course with many simulations and historical remarks.
- **Introduction to Probability** - Joseph K. Blitzstein và Jessica Hwang, 2019, sách (miễn phí), CRC Press. A friendly first course with many stories and puzzles; the authors give a free online edition.
- **Grundbegriffe der Wahrscheinlichkeitsrechnung** - Andrey N. Kolmogorov, 1933, sách, Springer. The short book that set probability on the axioms of a measure space with total mass 1. An English translation, Foundations of the Theory of Probability, appeared with Chelsea in 1950.
- **An Introduction to Probability Theory and Its Applications, Volume I** - William Feller, 1968, sách, Wiley. The classic first course on discrete probability, with many worked problems on coin tossing, random walks and occupancy.
- **Probability and Measure** - Patrick Billingsley, 1995, sách, Wiley. The graduate text that builds probability on measure theory. Read it after N6 for the general proofs this volume only states.
- **Probability and Random Processes** - Geoffrey Grimmett và David Stirzaker, 2020, sách, Oxford University Press. A full undergraduate text that states the measure theoretic setting early and computes with discrete and continuous variables, as this volume does.
- [Intégrale, longueur, aire](https://doi.org/10.1007/BF02420592) - Henri Lebesgue, 1902, bài báo, Annali di Matematica Pura ed Applicata. In French. Lebesgue's thesis, which defines the measure of a set and the Lebesgue integral, and proves that a bounded function is Riemann integrable exactly when its set of discontinuities has measure zero.

### Chương 2. Xác suất có điều kiện và tính độc lập

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/p1/conditional-probability/).

Khái niệm chính: xác suất có điều kiện, độc lập, độc lập toàn phần, độc lập từng đôi, giới hạn trên của dãy biến cố.

- [Introduction to Probability](https://math.dartmouth.edu/~prob/prob/prob.pdf) - Charles M. Grinstead và J. Laurie Snell, 1997, sách (miễn phí), American Mathematical Society. A free first course with many simulations and historical remarks.
- **Introduction to Probability** - Joseph K. Blitzstein và Jessica Hwang, 2019, sách (miễn phí), CRC Press. A friendly first course with many stories and puzzles; the authors give a free online edition.
- **Grundbegriffe der Wahrscheinlichkeitsrechnung** - Andrey N. Kolmogorov, 1933, sách, Springer. The short book that set probability on the axioms of a measure space with total mass 1. An English translation, Foundations of the Theory of Probability, appeared with Chelsea in 1950.
- **An Introduction to Probability Theory and Its Applications, Volume I** - William Feller, 1968, sách, Wiley. The classic first course on discrete probability, with many worked problems on coin tossing, random walks and occupancy.
- **Probability and Random Processes** - Geoffrey Grimmett và David Stirzaker, 2020, sách, Oxford University Press. A full undergraduate text that states the measure theoretic setting early and computes with discrete and continuous variables, as this volume does.
- [An essay towards solving a problem in the doctrine of chances](https://doi.org/10.1098/rstl.1763.0053) - Thomas Bayes, 1763, bài báo (miễn phí), Philosophical Transactions of the Royal Society of London. Published after the death of Bayes by Richard Price. It finds the probability of a cause from an observed effect, the problem that Bayes's rule solves.
- [Memoir on the probability of the causes of events](https://doi.org/10.1214/ss/1177013621) - Pierre-Simon Laplace, 1986, bài báo (miễn phí), Statistical Science. The English translation by Stephen M. Stigler of Laplace's memoir of 1774, Mémoire sur la probabilité des causes par les événements, where Laplace states the rule of Bayes in the form used today.
- [Who solved the secretary problem?](https://doi.org/10.1214/ss/1177012493) - Thomas S. Ferguson, 1989, bài báo (miễn phí), Statistical Science. The history of the secretary problem and its variants, with the classical solution in full.
- [Les probabilités dénombrables et leurs applications arithmétiques](https://doi.org/10.1007/BF03019651) - Émile Borel, 1909, bài báo, Rendiconti del Circolo Matematico di Palermo. Borel's paper on infinite sequences of independent trials, with the first form of the lemma of Borel and Cantelli and the strong law for coin tossing.
- **Sulla probabilità come limite della frequenza** - Francesco Paolo Cantelli, 1917, bài báo, Rendiconti della Reale Accademia dei Lincei. Cantelli proves that the events of summable probabilities occur only finitely often, with no condition of independence.
- [Dynamic programming and decision theory](https://doi.org/10.2307/2985407) - Dennis V. Lindley, 1961, bài báo, Applied Statistics. Among other problems, Lindley solves the secretary problem by backward induction and finds the rule with the limit 1/e.
- [A problem in probability](https://doi.org/10.1080/00031305.1975.10479121) - Steve Selvin, 1975, bài báo, The American Statistician. A letter to the editor that states the puzzle of the three doors of a game show and its answer 2/3.
- [Interpretation of statistical evidence in criminal trials: the prosecutor's fallacy and the defense attorney's fallacy](https://doi.org/10.1007/BF01044641) - William C. Thompson và Edward L. Schumann, 1987, bài báo, Law and Human Behavior. The paper that named the prosecutor's fallacy, with experiments on how people read a match probability.

### Chương 3. Biến ngẫu nhiên và phân phối

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/p1/random-variables/).

Khái niệm chính: hàm đo được, biến ngẫu nhiên, phân phối, hàm phân phối, biến ngẫu nhiên rời rạc, hàm khối xác suất, mật độ, hàm phân vị và 1 khái niệm khác.

- [Leçons sur l'intégration et la recherche des fonctions primitives](https://archive.org/details/leonssurlint00lebeuoft) - Henri Lebesgue, 1904, sách (miễn phí), Gauthier-Villars. In French. Lectures at the Collège de France on the new integral and on the search for a function from its derivative, with continuous increasing functions that are not the integral of their derivative.
- [Introduction to Probability](https://math.dartmouth.edu/~prob/prob/prob.pdf) - Charles M. Grinstead và J. Laurie Snell, 1997, sách (miễn phí), American Mathematical Society. A free first course with many simulations and historical remarks.
- **Introduction to Probability** - Joseph K. Blitzstein và Jessica Hwang, 2019, sách (miễn phí), CRC Press. A friendly first course with many stories and puzzles; the authors give a free online edition.
- **Grundbegriffe der Wahrscheinlichkeitsrechnung** - Andrey N. Kolmogorov, 1933, sách, Springer. The short book that set probability on the axioms of a measure space with total mass 1. An English translation, Foundations of the Theory of Probability, appeared with Chelsea in 1950.
- **An Introduction to Probability Theory and Its Applications, Volume I** - William Feller, 1968, sách, Wiley. The classic first course on discrete probability, with many worked problems on coin tossing, random walks and occupancy.
- **Probability and Measure** - Patrick Billingsley, 1995, sách, Wiley. The graduate text that builds probability on measure theory. Read it after N6 for the general proofs this volume only states.
- **Probability and Random Processes** - Geoffrey Grimmett và David Stirzaker, 2020, sách, Oxford University Press. A full undergraduate text that states the measure theoretic setting early and computes with discrete and continuous variables, as this volume does.
- [De la puissance des ensembles parfaits de points](https://doi.org/10.1007/BF02418423) - Georg Cantor, 1884, bài báo, Acta Mathematica. In French, an extract of a letter to the editor. Builds the function that is constant on each middle third removed from [0, 1], now called the Cantor function.

### Chương 4. Kỳ vọng

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/p1/expectation/).

Khái niệm chính: kỳ vọng, khả tích, phương sai, độ lệch chuẩn, mômen.

- **De ratiociniis in ludo aleae** - Christiaan Huygens, 1657, sách (miễn phí), Johannes Elsevier. In Latin. The first printed book on probability. It computes the value of a game, which the Latin translation calls the expectation, as the fair price to play.
- [Introduction to Probability](https://math.dartmouth.edu/~prob/prob/prob.pdf) - Charles M. Grinstead và J. Laurie Snell, 1997, sách (miễn phí), American Mathematical Society. A free first course with many simulations and historical remarks.
- **Introduction to Probability** - Joseph K. Blitzstein và Jessica Hwang, 2019, sách (miễn phí), CRC Press. A friendly first course with many stories and puzzles; the authors give a free online edition.
- **Grundbegriffe der Wahrscheinlichkeitsrechnung** - Andrey N. Kolmogorov, 1933, sách, Springer. The short book that set probability on the axioms of a measure space with total mass 1. An English translation, Foundations of the Theory of Probability, appeared with Chelsea in 1950.
- **An Introduction to Probability Theory and Its Applications, Volume I** - William Feller, 1968, sách, Wiley. The classic first course on discrete probability, with many worked problems on coin tossing, random walks and occupancy.
- **Probability and Measure** - Patrick Billingsley, 1995, sách, Wiley. The graduate text that builds probability on measure theory. Read it after N6 for the general proofs this volume only states.
- **Probability and Random Processes** - Geoffrey Grimmett và David Stirzaker, 2020, sách, Oxford University Press. A full undergraduate text that states the measure theoretic setting early and computes with discrete and continuous variables, as this volume does.
- **Specimen theoriae novae de mensura sortis** - Daniel Bernoulli, 1738, bài báo (miễn phí), Commentarii Academiae Scientiarum Imperialis Petropolitanae. In Latin. Poses the game of St Petersburg, whose payoff has an infinite expectation, and proposes to value a game by the mean of the logarithm of the wealth. An English translation by Louise Sommer appeared as "Exposition of a new theory on the measurement of risk", Econometrica 22 (1954), 23-36, doi 10.2307/1909829.
- **Considérations à l'appui de la découverte de Laplace sur la loi de probabilité dans la méthode des moindres carrés** - Irénée-Jules Bienaymé, 1853, bài báo (miễn phí), Comptes rendus hebdomadaires des séances de l'Académie des sciences. In French. Contains the inequality that bounds the probability of a large deviation by the variance, fourteen years before Chebyshev's paper.
- **Des valeurs moyennes** - Pafnuty L. Chebyshev, 1867, bài báo (miễn phí), Journal de mathématiques pures et appliquées, 2e série. In French. Proves the inequality for the deviation of a sum of independent variables from its mean that now carries the name of Chebyshev, and from it a law of large numbers.
- [Intégrale, longueur, aire](https://doi.org/10.1007/BF02420592) - Henri Lebesgue, 1902, bài báo, Annali di Matematica Pura ed Applicata. In French. Lebesgue's thesis, which defines the measure of a set and the Lebesgue integral, and proves that a bounded function is Riemann integrable exactly when its set of discontinuities has measure zero.
- [Sur les fonctions convexes et les inégalités entre les valeurs moyennes](https://doi.org/10.1007/BF02418571) - Johan Ludwig William Valdemar Jensen, 1906, bài báo, Acta Mathematica. In French. Defines convex functions by the inequality at the midpoint, proves the inequality for finite means that now carries the name of Jensen, and derives many classical inequalities between means from it.
- **Rasprostranenie zakona bol'shikh chisel na velichiny, zavisyashchie drug ot druga** - Andrei A. Markov, 1906, bài báo, Izvestiya Fiziko-matematicheskogo obshchestva pri Kazanskom universitete, 2-ya seriya. In Russian. The title means "The extension of the law of large numbers to quantities that depend on each other". The first paper on the chains that now carry the name of Markov, used in Section 9.1.
- [Note on the law of large numbers and "fair" games](https://doi.org/10.1214/aoms/1177731094) - William Feller, 1945, bài báo, The Annals of Mathematical Statistics. Shows that the total payoff of n games of St Petersburg, divided by n log2 n, tends to 1 in probability, so that a price of log2 n for each game is fair in this sense.

### Chương 5. Các phân phối rời rạc kinh điển

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/p1/discrete-distributions/).

Khái niệm chính: phân phối Bernoulli, phân phối nhị thức, phân phối hình học, phân phối nhị thức âm, không nhớ, phân phối siêu bội, phân phối Poisson.

- **Ars conjectandi** - Jacob Bernoulli, 1713, sách (miễn phí), Thurneysen. In Latin. Published in Basel eight years after the death of the author. Part I comments on the book of Huygens, Part II treats permutations and combinations, and Part IV proves the first law of large numbers, for repeated independent trials with a fixed chance of success.
- **Recherches sur la probabilité des jugements en matière criminelle et en matière civile, précédées des règles générales du calcul des probabilités** - Siméon Denis Poisson, 1837, sách (miễn phí), Bachelier. In French. Studies the verdicts of juries with the calculus of probabilities, and derives the law that now carries his name as the limit of binomial probabilities when the number of trials is large and the chance of success is small.
- **Das Gesetz der kleinen Zahlen** - Ladislaus von Bortkiewicz, 1898, sách (miễn phí), B. G. Teubner. In German. Shows that counts of rare events in large populations follow the Poisson law. Pages 23 to 25 give the soldiers of the Prussian army killed by the kick of a horse, by army corps and year, from 1875 to 1894.
- [Introduction to Probability](https://math.dartmouth.edu/~prob/prob/prob.pdf) - Charles M. Grinstead và J. Laurie Snell, 1997, sách (miễn phí), American Mathematical Society. A free first course with many simulations and historical remarks.
- **Introduction to Probability** - Joseph K. Blitzstein và Jessica Hwang, 2019, sách (miễn phí), CRC Press. A friendly first course with many stories and puzzles; the authors give a free online edition.
- **An Introduction to Probability Theory and Its Applications, Volume I** - William Feller, 1968, sách, Wiley. The classic first course on discrete probability, with many worked problems on coin tossing, random walks and occupancy.
- **Probability and Random Processes** - Geoffrey Grimmett và David Stirzaker, 2020, sách, Oxford University Press. A full undergraduate text that states the measure theoretic setting early and computes with discrete and continuous variables, as this volume does.
- [An approximation theorem for the Poisson binomial distribution](https://projecteuclid.org/euclid.pjm/1103038058) - Lucien Le Cam, 1960, bài báo (miễn phí), Pacific Journal of Mathematics. Bounds the distance between the law of a sum of independent indicators and the Poisson law with the same mean by twice the sum of the squared probabilities, and gives sharper bounds.

### Chương 6. Các phân phối liên tục kinh điển

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/p1/continuous-distributions/).

Khái niệm chính: phân phối đều, phân phối mũ, cường độ, phân phối chuẩn, phân phối chuẩn tắc, phân phối gamma, phân phối beta, phân phối khi bình phương và 1 khái niệm khác.

- [Theoria motus corporum coelestium in sectionibus conicis solem ambientium](https://www.e-rara.ch/zut/doi/10.3931/e-rara-522) - Carl Friedrich Gauss, 1809, sách (miễn phí), Friedrich Perthes und I. H. Besser. [doi](https://doi.org/10.3931/e-rara-522). The theory of the orbits of planets and comets; Book 2, Section 3 derives least squares from the normal law of errors, and Gauss says that he used the method since 1795.
- [Non-Uniform Random Variate Generation](https://luc.devroye.org/rnbookindex.html) - Luc Devroye, 1986, sách (miễn phí), Springer-Verlag. The standard work on sampling from a given law.
- [Introduction to Probability](https://math.dartmouth.edu/~prob/prob/prob.pdf) - Charles M. Grinstead và J. Laurie Snell, 1997, sách (miễn phí), American Mathematical Society. A free first course with many simulations and historical remarks.
- **Introduction to Probability** - Joseph K. Blitzstein và Jessica Hwang, 2019, sách (miễn phí), CRC Press. A friendly first course with many stories and puzzles; the authors give a free online edition.
- **The Doctrine of Chances: or, A Method of Calculating the Probabilities of Events in Play** - Abraham de Moivre, 1756, sách, A. Millar. The third edition, with the normal approximation of 1733; the ISBN is that of the AMS reprint of 2000.
- **An Introduction to Probability Theory and Its Applications, Volume I** - William Feller, 1968, sách, Wiley. The classic first course on discrete probability, with many worked problems on coin tossing, random walks and occupancy.
- **The History of Statistics: The Measurement of Uncertainty before 1900** - Stephen M. Stigler, 1986, sách, Belknap Press of Harvard University Press. The history of the normal law from de Moivre to Pearson.
- **Probability and Random Processes** - Geoffrey Grimmett và David Stirzaker, 2020, sách, Oxford University Press. A full undergraduate text that states the measure theoretic setting early and computes with discrete and continuous variables, as this volume does.
- [Illustrations of the dynamical theory of gases. Part I. On the motions and collisions of perfectly elastic spheres](https://doi.org/10.1080/14786446008642818) - James Clerk Maxwell, 1860, bài báo (miễn phí), The London, Edinburgh, and Dublin Philosophical Magazine and Journal of Science, Series 4. Proposition IV gets the normal law for each component of the velocity of a molecule.
- [On the criterion that a given system of deviations from the probable in the case of a correlated system of variables is such that it can be reasonably supposed to have arisen from random sampling](https://doi.org/10.1080/14786440009463897) - Karl Pearson, 1900, bài báo (miễn phí), The London, Edinburgh, and Dublin Philosophical Magazine and Journal of Science, Series 5. The chi-squared test of fit and the chi-squared law.
- [The probable error of a mean](https://doi.org/10.1093/biomet/6.1.1) - Student, 1908, bài báo (miễn phí), Biometrika. Gosset, who wrote as Student, finds the t law of a small normal sample.
- [A note on the generation of random normal deviates](https://doi.org/10.1214/aoms/1177706645) - George E. P. Box và Mervin E. Muller, 1958, bài báo (miễn phí), The Annals of Mathematical Statistics. Two uniform numbers give two independent normal numbers.
- [Studies in the history of probability and statistics. XXXIII. Cauchy and the witch of Agnesi: an historical note on the Cauchy distribution](https://doi.org/10.1093/biomet/61.2.375) - Stephen M. Stigler, 1974, bài báo, Biometrika. The Cauchy law in the work of Poisson (1824) and Cauchy (1853).

### Chương 7. Phân phối đồng thời

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/p1/joint-distributions/).

Khái niệm chính: vectơ ngẫu nhiên, hàm phân phối đồng thời, hàm khối xác suất đồng thời, mật độ đồng thời, phân phối biên, các biến ngẫu nhiên độc lập, tích chập, hiệp phương sai và 3 khái niệm khác.

- **Calcul des probabilités** - Joseph Bertrand, 1889, sách (miễn phí), Gauthier-Villars. In French. A course on probability. Chapter 1 finds three answers to the question of a random chord.
- **Introduction to Probability** - Joseph K. Blitzstein và Jessica Hwang, 2019, sách (miễn phí), CRC Press. A friendly first course with many stories and puzzles; the authors give a free online edition.
- **An Introduction to Probability Theory and Its Applications, Volume I** - William Feller, 1968, sách, Wiley. The classic first course on discrete probability, with many worked problems on coin tossing, random walks and occupancy.
- **Probability and Measure** - Patrick Billingsley, 1995, sách, Wiley. The graduate text that builds probability on measure theory. Read it after N6 for the general proofs this volume only states.
- **The Cauchy-Schwarz Master Class: An Introduction to the Art of Mathematical Inequalities** - J. Michael Steele, 2004, sách, Cambridge University Press. Chapter 1 gives the history of the inequality, with Cauchy 1821, Bunyakovsky 1859 and Schwarz 1888.
- **Probability and Random Processes** - Geoffrey Grimmett và David Stirzaker, 2020, sách, Oxford University Press. A full undergraduate text that states the measure theoretic setting early and computes with discrete and continuous variables, as this volume does.
- **Considérations à l'appui de la découverte de Laplace sur la loi de probabilité dans la méthode des moindres carrés** - Irénée-Jules Bienaymé, 1853, bài báo (miễn phí), Comptes rendus hebdomadaires des séances de l'Académie des sciences. In French. Contains the inequality that bounds the probability of a large deviation by the variance, fourteen years before Chebyshev's paper.
- [A note on the generation of random normal deviates](https://doi.org/10.1214/aoms/1177706645) - George E. P. Box và Mervin E. Muller, 1958, bài báo (miễn phí), The Annals of Mathematical Statistics. Makes two independent standard normal values from two independent uniform values.
- [Regression towards mediocrity in hereditary stature](https://doi.org/10.2307/2841583) - Francis Galton, 1886, bài báo, The Journal of the Anthropological Institute of Great Britain and Ireland. Heights of 928 adult children and their parents, with elliptic lines of equal frequency and the regression to the mean.
- [The well-posed problem](https://doi.org/10.1007/BF00709116) - Edwin T. Jaynes, 1973, bài báo, Foundations of Physics. Invariance selects one model of a random chord in Bertrand's problem, and an experiment with straws agrees.

### Chương 8. Phân phối có điều kiện và kỳ vọng có điều kiện

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/p1/conditional-expectation/).

Khái niệm chính: hàm khối xác suất có điều kiện, mật độ có điều kiện, kỳ vọng có điều kiện, phương sai có điều kiện.

- [Introduction to Probability](https://math.dartmouth.edu/~prob/prob/prob.pdf) - Charles M. Grinstead và J. Laurie Snell, 1997, sách (miễn phí), American Mathematical Society. A free first course with many simulations and historical remarks.
- **Introduction to Probability** - Joseph K. Blitzstein và Jessica Hwang, 2019, sách (miễn phí), CRC Press. A friendly first course with many stories and puzzles; the authors give a free online edition.
- **Éléments de la théorie des probabilités** - Émile Borel, 1909, sách, A. Hermann et fils. A textbook of probability. It discusses the law of a point on a sphere given that it lies on a great circle, the problem that Kolmogorov explained in 1933.
- **Grundbegriffe der Wahrscheinlichkeitsrechnung** - Andrey N. Kolmogorov, 1933, sách, Springer. The short book that set probability on the axioms of a measure space with total mass 1. An English translation, Foundations of the Theory of Probability, appeared with Chelsea in 1950.
- **Stochastic Processes** - Joseph L. Doob, 1953, sách, Wiley. Builds the theory of stochastic processes and martingales on the conditional expectation given a σ-algebra. The ISBN is that of the Wiley Classics reprint of 1990.
- **An Introduction to Probability Theory and Its Applications, Volume I** - William Feller, 1968, sách, Wiley. The classic first course on discrete probability, with many worked problems on coin tossing, random walks and occupancy.
- **Probability and Measure** - Patrick Billingsley, 1995, sách, Wiley. The graduate text that builds probability on measure theory. Read it after N6 for the general proofs this volume only states.
- **Probability and Random Processes** - Geoffrey Grimmett và David Stirzaker, 2020, sách, Oxford University Press. A full undergraduate text that states the measure theoretic setting early and computes with discrete and continuous variables, as this volume does.
- [Regression towards mediocrity in hereditary stature](https://doi.org/10.2307/2841583) - Francis Galton, 1886, bài báo, The Journal of the Anthropological Institute of Great Britain and Ireland. Heights of 928 adult children and their parents, with elliptic lines of equal frequency and the regression to the mean.
- [On cumulative sums of random variables](https://doi.org/10.1214/aoms/1177731235) - Abraham Wald, 1944, bài báo, The Annals of Mathematical Statistics. Proves that the mean of a sum of independent terms up to a stopping time is the mean number of terms times the mean of one term, the identity used in sequential analysis.

### Chương 9. Hàm sinh và các phép biến đổi

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/p1/generating-functions-and-transforms/).

Khái niệm chính: hàm sinh xác suất, quá trình phân nhánh, xác suất tuyệt chủng, hàm sinh mômen.

- **Introduction to Probability** - Joseph K. Blitzstein và Jessica Hwang, 2019, sách (miễn phí), CRC Press. A friendly first course with many stories and puzzles; the authors give a free online edition.
- **An Introduction to Probability Theory and Its Applications, Volume I** - William Feller, 1968, sách, Wiley. The classic first course on discrete probability, with many worked problems on coin tossing, random walks and occupancy.
- **Concrete Mathematics: A Foundation for Computer Science** - Ronald L. Graham, Donald E. Knuth và cs., 1994, sách, Addison-Wesley. Chapter 1 solves recurrences such as the tower puzzle by guessing a closed form and proving it by induction. Chapter 2 treats sum notation, Chapter 5 the binomial coefficients and Chapter 6 the Fibonacci numbers.
- **Probability and Random Processes** - Geoffrey Grimmett và David Stirzaker, 2020, sách, Oxford University Press. A full undergraduate text that states the measure theoretic setting early and computes with discrete and continuous variables, as this volume does.
- [On the probability of the extinction of families](https://doi.org/10.2307/2841222) - Henry William Watson và Francis Galton, 1875, bài báo (miễn phí), The Journal of the Anthropological Institute of Great Britain and Ireland. Galton states the problem of the extinction of family names, and Watson solves it by iterating the generating function of the number of sons. Watson's conclusion that every name dies out was wrong; the smallest fixed point gives the answer.
- [Branching processes since 1873](https://doi.org/10.1112/jlms/s1-41.1.385) - David G. Kendall, 1966, bài báo, Journal of the London Mathematical Society. A history of branching processes from the question of Galton in 1873, with the error in the first solution and its correction.

### Chương 10. Các bất đẳng thức và luật số lớn

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/p1/laws-of-large-numbers/).

Khái niệm chính: hội tụ theo xác suất, hội tụ hầu chắc chắn, hội tụ theo phân phối, trung bình mẫu, tích phân Monte Carlo.

- **Ars conjectandi** - Jacob Bernoulli, 1713, sách (miễn phí), Thurneysen. In Latin. Published in Basel eight years after the death of the author. Part I comments on the book of Huygens, Part II treats permutations and combinations, and Part IV proves the first law of large numbers, for repeated independent trials with a fixed chance of success.
- [Introduction to Probability](https://math.dartmouth.edu/~prob/prob/prob.pdf) - Charles M. Grinstead và J. Laurie Snell, 1997, sách (miễn phí), American Mathematical Society. A free first course with many simulations and historical remarks.
- **Introduction to Probability** - Joseph K. Blitzstein và Jessica Hwang, 2019, sách (miễn phí), CRC Press. A friendly first course with many stories and puzzles; the authors give a free online edition.
- **Grundbegriffe der Wahrscheinlichkeitsrechnung** - Andrey N. Kolmogorov, 1933, sách, Springer. The short book that set probability on the axioms of a measure space with total mass 1. An English translation, Foundations of the Theory of Probability, appeared with Chelsea in 1950.
- **An Introduction to Probability Theory and Its Applications, Volume I** - William Feller, 1968, sách, Wiley. The classic first course on discrete probability, with many worked problems on coin tossing, random walks and occupancy.
- **Probability and Measure** - Patrick Billingsley, 1995, sách, Wiley. The graduate text that builds probability on measure theory. Read it after N6 for the general proofs this volume only states.
- **Probability and Random Processes** - Geoffrey Grimmett và David Stirzaker, 2020, sách, Oxford University Press. A full undergraduate text that states the measure theoretic setting early and computes with discrete and continuous variables, as this volume does.
- **Des valeurs moyennes** - Pafnuty L. Chebyshev, 1867, bài báo (miễn phí), Journal de mathématiques pures et appliquées, 2e série. In French. Proves the inequality for the deviation of a sum of independent variables from its mean that now carries the name of Chebyshev, and from it a law of large numbers.
- **Démonstration du théorème de Weierstrass fondée sur le calcul des probabilités** - Sergei Bernstein, 1912, bài báo (miễn phí), Communications de la Société mathématique de Kharkow, 2e série. In French. Defines the Bernstein polynomials and proves the Weierstrass approximation theorem with the law of large numbers for coin tossing.
- **Sur la loi des grands nombres** - Aleksandr Khinchin, 1929, bài báo (miễn phí), Comptes rendus hebdomadaires des séances de l'Académie des sciences. In French, under the name A. Khintchine. Proves the weak law of large numbers for independent identically distributed variables with a finite mean only, by truncation.
- [A measure of asymptotic efficiency for tests of a hypothesis based on the sum of observations](https://doi.org/10.1214/aoms/1177729330) - Herman Chernoff, 1952, bài báo (miễn phí), Annals of Mathematical Statistics. Bounds the tails of a sum of independent variables with the moment generating function, and finds their exact exponential rate.
- [Les probabilités dénombrables et leurs applications arithmétiques](https://doi.org/10.1007/BF03019651) - Émile Borel, 1909, bài báo, Rendiconti del Circolo Matematico di Palermo. Borel's paper on infinite sequences of independent trials, with the first form of the lemma of Borel and Cantelli and the strong law for coin tossing.
- **Sulla probabilità come limite della frequenza** - Francesco Paolo Cantelli, 1917, bài báo, Rendiconti della Reale Accademia dei Lincei. Cantelli proves that the events of summable probabilities occur only finitely often, with no condition of independence.
- [The Monte Carlo method](https://doi.org/10.1080/01621459.1949.10483310) - Nicholas Metropolis và Stanislaw Ulam, 1949, bài báo, Journal of the American Statistical Association. The first published description of the Monte Carlo method, which estimates quantities of physics and mathematics by the means of random samples.
- [Probability inequalities for sums of bounded random variables](https://doi.org/10.1080/01621459.1963.10500830) - Wassily Hoeffding, 1963, bài báo, Journal of the American Statistical Association. Proves the exponential bound for sums of independent bounded variables that now carries the name of Hoeffding, with the lemma on the mgf of a bounded variable.
- [An elementary proof of the strong law of large numbers](https://doi.org/10.1007/BF01013465) - Nasrollah Etemadi, 1981, bài báo, Zeitschrift für Wahrscheinlichkeitstheorie und verwandte Gebiete. Proves the strong law for pairwise independent identically distributed variables with a finite mean, by truncation and subsequences. Mathlib follows this proof.

### Chương 11. Định lý giới hạn trung tâm

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/p1/central-limit-theorem/).

Khái niệm chính: tổng chuẩn hóa, phân phối Gumbel, bảng Galton, hiệu chỉnh liên tục, sai số chuẩn, khoảng tin cậy.

- **Methodus Differentialis: sive Tractatus de Summatione et Interpolatione Serierum Infinitarum** - James Stirling, 1730, sách (miễn phí), London. In Latin. Example 2 of Proposition 28 computes the logarithm of a factorial with a series and finds the constant as the square root of twice pi, which completes the formula that de Moivre found with an unknown constant. An annotated English translation by Ian Tweddle, James Stirling's Methodus Differentialis, appeared with Springer in 2003.
- **The Doctrine of Chances** - Abraham de Moivre, 1738, sách (miễn phí), H. Woodfall. The second edition contains in English the approximation of the binomial terms by the curve of the normal density, first printed by de Moivre in Latin in 1733, for a coin and then for any fixed chance of success.
- **Théorie analytique des probabilités** - Pierre-Simon Laplace, 1812, sách (miễn phí), Courcier. In French. Extends the approximation of de Moivre to sums of many independent errors with a general law, the first form of the central limit theorem, and applies it to the method of least squares.
- **Natural Inheritance** - Francis Galton, 1889, sách (miễn phí), Macmillan. Describes the quincunx, a board of pins on which falling shot piles up in the shape of the normal curve, and uses it to explain the law of errors and regression.
- [Introduction to Probability](https://math.dartmouth.edu/~prob/prob/prob.pdf) - Charles M. Grinstead và J. Laurie Snell, 1997, sách (miễn phí), American Mathematical Society. A free first course with many simulations and historical remarks.
- **Introduction to Probability** - Joseph K. Blitzstein và Jessica Hwang, 2019, sách (miễn phí), CRC Press. A friendly first course with many stories and puzzles; the authors give a free online edition.
- **An Introduction to Probability Theory and Its Applications, Volume I** - William Feller, 1968, sách, Wiley. The classic first course on discrete probability, with many worked problems on coin tossing, random walks and occupancy.
- **Probability and Measure** - Patrick Billingsley, 1995, sách, Wiley. The graduate text that builds probability on measure theory. Read it after N6 for the general proofs this volume only states.
- **Probability and Random Processes** - Geoffrey Grimmett và David Stirzaker, 2020, sách, Oxford University Press. A full undergraduate text that states the measure theoretic setting early and computes with discrete and continuous variables, as this volume does.
- [The accuracy of the Gaussian approximation to the sum of independent variates](https://doi.org/10.1090/S0002-9947-1941-0003498-3) - Andrew C. Berry, 1941, bài báo (miễn phí), Transactions of the American Mathematical Society. Bounds the distance between the distribution function of a standardized sum and the normal one by a constant times the third absolute moment divided by the square root of n.
- **Nouvelle forme du théorème sur la limite de probabilité** - Aleksandr Mikhailovich Lyapunov, 1901, bài báo, Mémoires de l'Académie impériale des sciences de St.-Pétersbourg, Classe physico-mathématique. In French. Proves the central limit theorem for independent summands with finite moments of an order larger than 2, by characteristic functions.
- [Über den zentralen Grenzwertsatz der Wahrscheinlichkeitsrechnung und das Momentenproblem](https://doi.org/10.1007/BF01206525) - George Pólya, 1920, bài báo, Mathematische Zeitschrift. In German. Gives the theorem its name, the central limit theorem, and proves that convergence of distribution functions to a continuous limit is uniform.
- [Eine neue Herleitung des Exponentialgesetzes in der Wahrscheinlichkeitsrechnung](https://doi.org/10.1007/BF01494395) - Jarl Waldemar Lindeberg, 1922, bài báo, Mathematische Zeitschrift. In German. Proves the central limit theorem for independent summands that need not have the same law, under the condition now named after Lindeberg, by replacing the summands with normal variables one at a time.
- [A note on the theory of moment generating functions](https://doi.org/10.1214/aoms/1177731541) - John H. Curtiss, 1942, bài báo, Annals of Mathematical Statistics. Proves that the convergence of moment generating functions on an interval around 0 implies convergence in distribution, the continuity theorem used in the mgf proof of the central limit theorem.
- **On the Liapounoff limit of error in the theory of probability** - Carl-Gustav Esseen, 1942, bài báo, Arkiv för Matematik, Astronomi och Fysik. Proves the bound of Berry independently, with the same order 1/sqrt(n), and gives a first value of the constant.
- [On the absolute constants in the Berry-Esseen type inequalities for identically distributed summands](https://arxiv.org/abs/1111.6554) - Irina Shevtsova, 2011, trang web (miễn phí), arXiv, 1111.6554. Shows that the constant of the Berry-Esseen inequality for independent identically distributed summands can be taken as 0.4748.

### Chương 12. Xích Markov

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/p1/markov/).

Khái niệm chính: ma trận chuyển, tính chất Markov, đồ thị chuyển, bước ngẫu nhiên đơn giản, lớp liên thông, lớp đóng, trạng thái hấp thụ, xích tối giản và 12 khái niệm khác.

- [Introduction to Probability](https://math.dartmouth.edu/~prob/prob/prob.pdf) - Charles M. Grinstead và J. Laurie Snell, 1997, sách (miễn phí), American Mathematical Society. A free first course with many simulations and historical remarks.
- [Markov Chains and Mixing Times](https://pages.uoregon.edu/dlevin/MARKOV/) - David A. Levin, Yuval Peres và cs., 2017, sách (miễn phí), American Mathematical Society. The standard text on how fast a chain converges, with total variation distance and coupling as the main tools.
- **An Introduction to Probability Theory and Its Applications, Volume I** - William Feller, 1968, sách, Wiley. The classic first course on discrete probability, with many worked problems on coin tossing, random walks and occupancy.
- **Markov Chains** - J. R. Norris, 1997, sách, Cambridge University Press. A short and careful first text on discrete and continuous time chains, with first step analysis, recurrence and the ergodic theorem.
- **Markov Chains and Stochastic Stability** - Sean Meyn và Richard L. Tweedie, 2009, sách, Cambridge University Press. A research text on chains with general state spaces. Chapter 17 proves the central limit theorem for functions of a chain, with the variance that includes the correlations at all lags.
- **Probability and Random Processes** - Geoffrey Grimmett và David Stirzaker, 2020, sách, Oxford University Press. A full undergraduate text that states the measure theoretic setting early and computes with discrete and continuous variables, as this volume does.
- [On the notion of recurrence in discrete stochastic processes](https://doi.org/10.1090/S0002-9904-1947-08927-8) - Mark Kac, 1947, bài báo (miễn phí), Bulletin of the American Mathematical Society. Cited for the formula for the mean return time to a set of a stationary sequence, which makes the mean return time to a state of a chain the reciprocal of its stationary probability.
- **Rasprostranenie zakona bol'shikh chisel na velichiny, zavisyashchie drug ot druga** - Andrei A. Markov, 1906, bài báo, Izvestiya Fiziko-matematicheskogo obshchestva pri Kazanskom universitete, 2-ya seriya. In Russian. The title means "The extension of the law of large numbers to quantities that depend on each other". The first paper on the chains that now carry the name of Markov, used in Section 9.1.
- **Über zwei bekannte Einwände gegen das Boltzmannsche H-Theorem** - Paul Ehrenfest và Tatiana Ehrenfest, 1907, bài báo, Physikalische Zeitschrift. In German. The urn model of two boxes of balls, used to explain how a system that returns to every state can still look irreversible.
- [Über eine Aufgabe der Wahrscheinlichkeitsrechnung betreffend die Irrfahrt im Straßennetz](https://doi.org/10.1007/BF01458701) - George Pólya, 1921, bài báo, Mathematische Annalen. In German. Proves that the simple random walk on the integer lattice returns to its start with probability one in dimensions one and two, and with probability less than one in dimension three.
- **Exposé de la théorie des chaînes simples constantes de Markoff à un nombre fini d'états** - Wolfgang Doeblin, 1938, bài báo, Revue Mathématique de l'Union Interbalkanique. In French. Introduces the coupling argument for the convergence of a finite Markov chain to its stationary distribution.
- **Three triple integrals** - G. N. Watson, 1939, bài báo, The Quarterly Journal of Mathematics. Evaluates the lattice integrals that give the return probability of the simple random walk in three dimensions, about 0.34.
- [The anatomy of a large-scale hypertextual Web search engine](https://doi.org/10.1016/S0169-7552(98)00110-X) - Sergey Brin và Lawrence Page, 1998, bài báo, Computer Networks and ISDN Systems. The description of the Google search engine, with PageRank as the steady state of a random surfer with damping 0.85, the subject of Section 9.2.

### Chương 13. Mô phỏng

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/p1/simulation/).

Khái niệm chính: bộ sinh số giả ngẫu nhiên, bảng bí danh, bộ lấy mẫu loại bỏ, ước lượng Monte Carlo, thống kê khi bình phương.

- **Essai d'arithmétique morale** - Georges-Louis Leclerc, Comte de Buffon, 1777, sách (miễn phí), Imprimerie Royale. The essay that poses and solves the problem of the needle thrown on a floor with parallel lines, an early problem of geometric probability.
- [Non-Uniform Random Variate Generation](https://luc.devroye.org/rnbookindex.html) - Luc Devroye, 1986, sách (miễn phí), Springer-Verlag. The standard work on sampling from a given law.
- [Markov Chains and Mixing Times](https://pages.uoregon.edu/dlevin/MARKOV/) - David A. Levin, Yuval Peres và cs., 2017, sách (miễn phí), American Mathematical Society. The standard text on how fast a chain converges, with total variation distance and coupling as the main tools.
- **The Art of Computer Programming, Volume 2: Seminumerical Algorithms** - Donald E. Knuth, 1997, sách, Addison-Wesley. Section 4.3.2 treats modular arithmetic, the Chinese remainder theorem with its history from Sunzi and Qin Jiushao, and Garner's conversion from residues to mixed-radix digits. Section 4.5.2 treats Euclid's algorithm and its history, and Section 4.5.3 analyses the number of steps, with Lamé's theorem and the average count. Section 4.6.2 factors polynomials over finite fields, with Berlekamp's method, and over the integers, with factors modulo a prime and a bound on the coefficients of a factor.
- **Monte Carlo Statistical Methods** - Christian P. Robert và George Casella, 2004, sách, Springer. Sampling methods, Monte Carlo integration, variance reduction and Markov chain Monte Carlo, with the proofs of convergence.
- **Markov Chains and Stochastic Stability** - Sean Meyn và Richard L. Tweedie, 2009, sách, Cambridge University Press. A research text on chains with general state spaces. Chapter 17 proves the central limit theorem for functions of a chain, with the variance that includes the correlations at all lags.
- [On the criterion that a given system of deviations from the probable in the case of a correlated system of variables is such that it can be reasonably supposed to have arisen from random sampling](https://doi.org/10.1080/14786440009463897) - Karl Pearson, 1900, bài báo (miễn phí), The London, Edinburgh, and Dublin Philosophical Magazine and Journal of Science, Series 5. The chi-squared test of fit and the chi-squared law.
- [A note on the generation of random normal deviates](https://doi.org/10.1214/aoms/1177706645) - George E. P. Box và Mervin E. Muller, 1958, bài báo (miễn phí), The Annals of Mathematical Statistics. Two uniform numbers give two independent normal numbers.
- [Random numbers fall mainly in the planes](https://doi.org/10.1073/pnas.61.1.25) - George Marsaglia, 1968, bài báo (miễn phí), Proceedings of the National Academy of Sciences of the United States of America. The proof that the d-tuples of a linear congruential generator lie on a small number of parallel hyperplanes.
- [The ziggurat method for generating random variables](https://doi.org/10.18637/jss.v005.i08) - George Marsaglia và Wai Wan Tsang, 2000, bài báo (miễn phí), Journal of Statistical Software. The ziggurat method, a fast rejection sampler for the normal and exponential laws.
- **Sulla determinazione empirica di una legge di distribuzione** - Andrey N. Kolmogorov, 1933, bài báo, Giornale dell'Istituto Italiano degli Attuari. The limit law of the largest distance between the empirical distribution function and the true one, the base of the Kolmogorov-Smirnov test.
- [The Monte Carlo method](https://doi.org/10.1080/01621459.1949.10483310) - Nicholas Metropolis và Stanislaw Ulam, 1949, bài báo, Journal of the American Statistical Association. The first published description of the Monte Carlo method, which estimates quantities of physics and mathematics by the means of random samples.
- **Mathematical methods in large-scale computing units** - Derrick H. Lehmer, 1951, chương sách, Proceedings of a Second Symposium on Large-Scale Digital Calculating Machinery, 1949. The multiplicative congruential generator.
- **Various techniques used in connection with random digits** - John von Neumann, 1951, chương sách, Monte Carlo Method. The middle-square generator, the rejection method, and the remark that arithmetic methods of producing random digits are a state of sin.
- [Equation of state calculations by fast computing machines](https://doi.org/10.1063/1.1699114) - Nicholas Metropolis, Arianna W. Rosenbluth và cs., 1953, bài báo, The Journal of Chemical Physics. The Metropolis algorithm, a Markov chain whose stationary law is a given Boltzmann law, used to compute the properties of a system of hard disks.
- [A convenient method for generating normal variables](https://doi.org/10.1137/1006063) - George Marsaglia và Thomas A. Bray, 1964, bài báo, SIAM Review. The polar method, a form of the Box-Muller transform without sines and cosines.
- [Monte Carlo sampling methods using Markov chains and their applications](https://doi.org/10.1093/biomet/57.1.97) - W. Keith Hastings, 1970, bài báo, Biometrika. The extension of the Metropolis algorithm to proposals that are not symmetric.
- [An efficient method for generating discrete random variables with general distributions](https://doi.org/10.1145/355744.355749) - Alastair J. Walker, 1977, bài báo, ACM Transactions on Mathematical Software. The alias method, which samples a law on n values in constant time after a table is built.
- [A linear algorithm for generating random numbers with a given distribution](https://doi.org/10.1109/32.92917) - Michael D. Vose, 1991, bài báo, IEEE Transactions on Software Engineering. A construction of the alias table in linear time, with two lists of small and large columns.
- [Mersenne twister: a 623-dimensionally equidistributed uniform pseudo-random number generator](https://doi.org/10.1145/272991.272995) - Makoto Matsumoto và Takuji Nishimura, 1998, bài báo, ACM Transactions on Modeling and Computer Simulation. The Mersenne Twister, a generator with the period 2^19937 - 1, the default generator of many languages for two decades.
- [TestU01: a C library for empirical testing of random number generators](https://doi.org/10.1145/1268776.1268777) - Pierre L'Ecuyer và Richard Simard, 2007, bài báo, ACM Transactions on Mathematical Software. A library of statistical tests for uniform generators, with the batteries SmallCrush, Crush and BigCrush.
- [PCG: a family of simple fast space-efficient statistically good algorithms for random number generation](https://www.pcg-random.org/paper.html) - Melissa E. O'Neill, 2014, báo cáo (miễn phí), Harvey Mudd College, Department of Computer Science. The PCG generators, a linear congruential step followed by a permutation of the output bits.
- [Monte Carlo theory, methods and examples](https://artowen.su.domains/mc/) - Art B. Owen, 2013, trang web (miễn phí). A free book on Monte Carlo methods, with chapters on uniform generators, sampling of laws, variance reduction and importance sampling.

## Khóa học

- [18.05 Introduction to Probability and Statistics](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/) - MIT OpenCourseWare, Jeremy Orloff và Jennifer French Kamrin, Spring 2022, đề thi, bài giảng, bài tập, lời giải (miễn phí). A first course that teaches probability and then Bayesian and frequentist statistics, with reading notes, problem sets and exams with solutions, and R exercises.
- [6.041SC Probabilistic Systems Analysis and Applied Probability](https://ocw.mit.edu/courses/6-041sc-probabilistic-systems-analysis-and-applied-probability-fall-2013/) - MIT OpenCourseWare, John Tsitsiklis, Fall 2013, đề thi, bài tập, lời giải, video (miễn phí). Video lectures and problem-solving videos on probability models, random variables, limit theorems and Markov chains, with problem sets and exams with solutions.
- [18.600 Probability and Random Variables](https://ocw.mit.edu/courses/18-600-probability-and-random-variables-fall-2019/) - MIT OpenCourseWare, Scott Sheffield, Fall 2019, đề thi, bài giảng, bài tập, lời giải (miễn phí). Lecture notes on the standard discrete and continuous distributions, conditional probability, joint distributions and the limit theorems, with problem sets and exams with solutions.

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- [Georg Cantor](https://mathshistory.st-andrews.ac.uk/Biographies/Cantor/) - 1845 đến 1918, Set theory and real analysis. Founded set theory, proved that the rational and algebraic numbers are countable but the real numbers are not, and built the transfinite ordinal and cardinal numbers. Các tập: [F1](../volumes/F1-proofs.md), [F2](../volumes/F2-logic.md), [F3](../volumes/F3-set-theory.md), [F4](../volumes/F4-formal-mathematics.md), [A5](../volumes/A5-galois-theory.md), [N1](../volumes/N1-calculus.md), [N3](../volumes/N3-real-analysis.md), [N6](../volumes/N6-measure.md) và 4 tập khác. Số công trình được trích dẫn: 9.
- [Pafnuty Chebyshev](https://mathshistory.st-andrews.ac.uk/Biographies/Chebyshev/) - 1821 đến 1894, Number theory, probability and approximation. Bounded the number of primes up to x between two multiples of x over log x, proved Bertrand's postulate, and found the polynomials of least deviation that carry his name. Các tập: [S22](../volumes/S22-statistics.md), [N3](../volumes/N3-real-analysis.md), [N23](../volumes/N23-special-functions-asymptotics-approximation.md), [G3](../volumes/G3-curves-and-surfaces.md), [T1](../volumes/T1-elementary-number-theory.md), [T8](../volumes/T8-diophantine-approximation.md), [D1](../volumes/D1-discrete-mathematics.md), [P1](../volumes/P1-probability.md) và 2 tập khác. Số công trình được trích dẫn: 4.
- [Francis Galton](https://mathshistory.st-andrews.ac.uk/Biographies/Galton/) - 1822 đến 1911, Statistics and heredity. Found regression to the mean and the idea of correlation in data on heredity, and studied the extinction of family names, the first branching process. Các tập: [S13](../volumes/S13-data-and-chance.md), [S14](../volumes/S14-linear-functions.md), [S22](../volumes/S22-statistics.md), [D2](../volumes/D2-combinatorics.md), [P1](../volumes/P1-probability.md), [P2](../volumes/P2-statistics.md), [P4](../volumes/P4-stochastic-processes.md). Số công trình được trích dẫn: 4.
- **George Marsaglia** - Các tập: [P1](../volumes/P1-probability.md), [C13](../volumes/C13-monte-carlo-methods.md). Số công trình được trích dẫn: 4.
- [Abraham de Moivre](https://mathshistory.st-andrews.ac.uk/Biographies/De_Moivre/) - 1667 đến 1754, Probability and analytic geometry. Wrote The Doctrine of Chances and found the normal approximation to the binomial distribution, the first case of the central limit theorem. Các tập: [S21](../volumes/S21-counting-and-probability.md), [S22](../volumes/S22-statistics.md), [S23](../volumes/S23-vectors-and-complex-numbers.md), [N1](../volumes/N1-calculus.md), [P1](../volumes/P1-probability.md). Số công trình được trích dẫn: 2.
- [Andrey N. Kolmogorov](https://mathshistory.st-andrews.ac.uk/Biographies/Kolmogorov/) - 1903 đến 1987, Probability theory, analysis and turbulence. Gave probability its axioms in measure theory, with conditional expectation, the extension theorem and the strong law of large numbers that the probability volumes build on. Các tập: [S21](../volumes/S21-counting-and-probability.md), [F5](../volumes/F5-computability.md), [N6](../volumes/N6-measure.md), [N8](../volumes/N8-fourier-analysis.md), [N10](../volumes/N10-dynamical-systems.md), [N13](../volumes/N13-harmonic-analysis.md), [N16](../volumes/N16-ergodic-theory.md), [G13](../volumes/G13-schemes.md) và 8 tập khác. Số công trình được trích dẫn: 15.
- [Donald E. Knuth](https://www-cs-faculty.stanford.edu/~knuth/) - Sinh năm 1938, Analysis of algorithms and combinatorics. Wrote The Art of Computer Programming and, with Graham and Patashnik, Concrete Mathematics; D1, D2 and D12 use these books, his string matching algorithm with Morris and Pratt, and his meanings of O, Omega and Theta. Các tập: [S17](../volumes/S17-functions-and-graphs.md), [S20](../volumes/S20-sequences-and-series.md), [S21](../volumes/S21-counting-and-probability.md), [S24](../volumes/S24-precalculus.md), [F1](../volumes/F1-proofs.md), [F5](../volumes/F5-computability.md), [A4](../volumes/A4-rings.md), [N1](../volumes/N1-calculus.md) và 14 tập khác. Số công trình được trích dẫn: 11.
- **George E. P. Box** - Các tập: [N6](../volumes/N6-measure.md), [P1](../volumes/P1-probability.md). Số công trình được trích dẫn: 2.
- [George Pólya](https://mathshistory.st-andrews.ac.uk/Biographies/Polya/) - 1887 đến 1985, Probability, analysis and combinatorics. Proved that the simple random walk returns to its start in one and two dimensions but not in three, and named the central limit theorem. Các tập: [S2](../volumes/S2-adding-and-subtracting.md), [S3](../volumes/S3-multiplying-and-dividing.md), [S4](../volumes/S4-big-numbers.md), [S5](../volumes/S5-fractions.md), [S8](../volumes/S8-patterns-rules-and-data.md), [S11](../volumes/S11-expressions-and-equations.md), [F1](../volumes/F1-proofs.md), [A3](../volumes/A3-groups.md) và 12 tập khác. Số công trình được trích dẫn: 13.
- [Henri Lebesgue](https://mathshistory.st-andrews.ac.uk/Biographies/Lebesgue/) - 1875 đến 1941, Measure and integration. Built the theory of measure and the Lebesgue integral, with the dominated convergence theorem and the differentiation of integrals that the measure volume teaches. Các tập: [F9](../volumes/F9-forcing.md), [N1](../volumes/N1-calculus.md), [N2](../volumes/N2-multivariable-calculus.md), [N3](../volumes/N3-real-analysis.md), [N6](../volumes/N6-measure.md), [N8](../volumes/N8-fourier-analysis.md), [N9](../volumes/N9-partial-differential-equations.md), [N20](../volumes/N20-geometric-measure-theory.md) và 3 tập khác. Số công trình được trích dẫn: 7.
- **Mervin E. Muller** - Các tập: [N6](../volumes/N6-measure.md), [P1](../volumes/P1-probability.md). Số công trình được trích dẫn: 2.
- [Nicholas Metropolis](https://en.wikipedia.org/wiki/Nicholas_Metropolis) - 1915 đến 1999, Monte Carlo methods and computing. Developed the Monte Carlo method at Los Alamos with Ulam and von Neumann, and gave his name to the Metropolis algorithm for sampling from a distribution with a Markov chain. Các tập: [N2](../volumes/N2-multivariable-calculus.md), [N10](../volumes/N10-dynamical-systems.md), [D15](../volumes/D15-randomized-algorithms.md), [P1](../volumes/P1-probability.md), [P4](../volumes/P4-stochastic-processes.md), [P7](../volumes/P7-mathematical-statistics.md), [C13](../volumes/C13-monte-carlo-methods.md). Số công trình được trích dẫn: 3.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Probability` (`ProbabilityMassFunction`, `Distributions`, `Moments`, `Independence`, `StrongLaw.lean`, `CentralLimitTheorem.lean`, `BorelCantelli.lean`, `CDF.lean`); finite Markov chains have little support.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `90b7cc1`, ngày 1 tháng 1 năm 2027, bản phát hành v0.1.98. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
