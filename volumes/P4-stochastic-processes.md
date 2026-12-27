# P4 Stochastic Processes

[Awesome Math 3.0](../README.md) / [Probability and statistics](../shelves/P-probability-and-statistics.md) / P4

Undergraduate, year 4. Status: released. Size: 455 pages.

## Read it

- [Read online](https://math3.tamnd.com/read/p4/) - The handbook volume on the website, chapter by chapter.
- [PDF](https://github.com/tamnd/math3-handbook/releases/latest/download/P4-stochastic-processes.pdf) - The handbook volume as one PDF, from the latest release.
- [EPUB](https://github.com/tamnd/math3-handbook/releases/latest/download/P4-stochastic-processes.epub) - The handbook volume as an e-book, from the latest release.
- [PDF in Vietnamese](https://github.com/tamnd/math3-handbook/releases/latest/download/P4-stochastic-processes-vi.pdf) - The Vietnamese edition as one PDF.
- [EPUB in Vietnamese](https://github.com/tamnd/math3-handbook/releases/latest/download/P4-stochastic-processes-vi.epub) - The Vietnamese edition as an e-book.

## Before and after

Read first: [P3 Probability Theory](../volumes/P3-probability-theory.md).

Read next: [D15 Randomized Algorithms](../volumes/D15-randomized-algorithms.md), [D18 Random Graphs](../volumes/D18-random-graphs.md), [P6 Stochastic Calculus](../volumes/P6-stochastic-calculus.md), [P10 Percolation and Lattice Models](../volumes/P10-percolation-and-lattice-models.md), [P13 Interacting Particles and KPZ Universality](../volumes/P13-kpz-universality.md), [P14 Mixing Times](../volumes/P14-mixing-times.md), [P17 Bayesian Nonparametrics](../volumes/P17-bayesian-nonparametrics.md), [C13 Monte Carlo Methods](../volumes/C13-monte-carlo-methods.md), [C23 Mathematical Biology](../volumes/C23-mathematical-biology.md), [C24 Control Theory](../volumes/C24-control-theory.md).

## Why read it

A stochastic process is a random quantity that changes in time: a queue, a population, a stock price, a particle in water. This volume builds the main processes (Markov chains in discrete and continuous time, Poisson and renewal processes, branching and Gaussian processes) and Brownian motion, the process that all random walks look like from far away.

**Milestone.** Donsker's invariance principle: a random walk with finite variance, rescaled in space and time, converges in law to Brownian motion in the space of continuous functions.

## Start here

The books that most chapters of this volume cite.

- **Probability: Theory and Examples** - Rick Durrett, 2019, book, Cambridge University Press. A graduate text on measure-theoretic probability with many examples, from the laws of large numbers through martingales and Markov chains to Brownian motion. Its order of topics is close to that of P3.
- **Brownian Motion** - Peter Mörters and Yuval Peres, 2010, book, Cambridge University Press. A graduate text on Brownian motion through its paths, with Lévy's construction, nowhere differentiability, the reflection principle, Donsker's theorem and the fractal properties of the paths.
- **Stochastic Processes** - Joseph L. Doob, 1953, book, Wiley. Builds the theory of stochastic processes and martingales on the conditional expectation given a σ-algebra. The ISBN is that of the Wiley Classics reprint of 1990.
- **Processus stochastiques et mouvement brownien** - Paul Lévy, 1948, book, Gauthier-Villars. In French. Studies Brownian motion through its paths, with the midpoint construction, the law of the maximum, local behaviour and the arcsine laws.
- **Convergence of Probability Measures** - Patrick Billingsley, 1999, book, Wiley. The second edition of the standard text on weak convergence in metric spaces. Section 6 has Prokhorov's theorem, Skorokhod's representation and the Lévy-Prokhorov metric.

## Chapters

### 1. The Kolmogorov extension theorem

[Read the chapter online](https://math3.tamnd.com/read/p4/kolmogorov-extension/).

Key ideas: stochastic process, sample path, finite-dimensional distributions, cylinder σ-algebra, projective family of measures, Kolmogorov extension theorem, canonical process.

- **Grundbegriffe der Wahrscheinlichkeitsrechnung** - Andrey N. Kolmogorov, 1933, book, Springer. The short book that set probability on the axioms of a measure space with total mass 1. An English translation, Foundations of the Theory of Probability, appeared with Chelsea in 1950.
- **Stochastic Processes** - Joseph L. Doob, 1953, book, Wiley. Builds the theory of stochastic processes and martingales on the conditional expectation given a σ-algebra. The ISBN is that of the Wiley Classics reprint of 1990.
- **Probability and Measure** - Patrick Billingsley, 1995, book, Wiley. The graduate text that builds probability on measure theory. Read it after N6 for the general proofs this volume only states.
- **Convergence of Probability Measures** - Patrick Billingsley, 1999, book, Wiley. The second edition of the standard text on weak convergence in metric spaces. Section 6 has Prokhorov's theorem, Skorokhod's representation and the Lévy-Prokhorov metric.
- **Probability: Theory and Examples** - Rick Durrett, 2019, book, Cambridge University Press. A graduate text on measure-theoretic probability with many examples, from the laws of large numbers through martingales and Markov chains to Brownian motion. Its order of topics is close to that of P3.
- [La prévision : ses lois logiques, ses sources subjectives](https://www.numdam.org/item/AIHP_1937__7_1_1_0/) - Bruno de Finetti, 1937, article (free), Annales de l'Institut Henri Poincaré. Proves that an exchangeable sequence of events is a mixture of independent sequences with a common chance, and uses it to found subjective probability.
- [A general form of integral](https://doi.org/10.2307/1967495) - Percy John Daniell, 1918, article, Annals of Mathematics (2). Extends a positive linear functional on a space of elementary functions to a larger class by monotone limits, without a measure of sets.
- [Integrals in an infinite number of dimensions](https://doi.org/10.2307/1967122) - Percy John Daniell, 1919, article, Annals of Mathematics (2). Builds an integral on a product of infinitely many copies of the line from consistent integrals in finitely many dimensions, before Kolmogorov's extension theorem.
- **Mesures dans les espaces produits** - C. T. Ionescu Tulcea, 1949, article, Atti della Accademia Nazionale dei Lincei, Rendiconti, Classe di Scienze Fisiche, Matematiche e Naturali (8). In French. Builds a probability on an infinite product of measurable spaces from a sequence of kernels, with no topology on the spaces.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 2. Markov chains on countable spaces

[Read the chapter online](https://math3.tamnd.com/read/p4/countable-chains/).

Key ideas: hitting time, first return time, excursion of a chain, invariant measure of a chain, null recurrent state, Kac's formula, ergodic theorem for Markov chains.

- **Markov Chains** - J. R. Norris, 1997, book, Cambridge University Press. A short and careful first text on discrete and continuous time chains, with first step analysis, recurrence and the ergodic theorem.
- [Essentials of Stochastic Processes](https://doi.org/10.1007/978-3-319-45614-0) - Richard Durrett, 2016, book, Springer. A first course in stochastic processes with many examples. It covers Markov chains in discrete and continuous time, Poisson processes, renewal processes, queues, martingales and option pricing, with few measure-theoretic details.
- **Probability: Theory and Examples** - Rick Durrett, 2019, book, Cambridge University Press. A graduate text on measure-theoretic probability with many examples, from the laws of large numbers through martingales and Markov chains to Brownian motion. Its order of topics is close to that of P3.
- [On the notion of recurrence in discrete stochastic processes](https://doi.org/10.1090/S0002-9904-1947-08927-8) - Mark Kac, 1947, article (free), Bulletin of the American Mathematical Society. Cited for the formula for the mean return time to a set of a stationary sequence, which makes the mean return time to a state of a chain the reciprocal of its stationary probability.
- [An overview of the Global Historical Climatology Network-Daily database](https://doi.org/10.1175/JTECH-D-11-00103.1) - Matthew J. Menne, Imke Durre and others, 2012, article (free), Journal of Atmospheric and Oceanic Technology. Describes the sources, the format, the quality checks and the flags of GHCN-Daily, the database of daily station records of temperature, precipitation and snow kept by NOAA.
- **Rasprostranenie zakona bol'shikh chisel na velichiny, zavisyashchie drug ot druga** - Andrei A. Markov, 1906, article, Izvestiya Fiziko-matematicheskogo obshchestva pri Kazanskom universitete, 2-ya seriya. In Russian. The title means "The extension of the law of large numbers to quantities that depend on each other". The first paper on the chains that now carry the name of Markov, used in Section 9.1.
- **Über zwei bekannte Einwände gegen das Boltzmannsche H-Theorem** - Paul Ehrenfest and Tatiana Ehrenfest, 1907, article, Physikalische Zeitschrift. In German. The urn model of two boxes of balls, used to explain how a system that returns to every state can still look irreversible.
- [Über eine Aufgabe der Wahrscheinlichkeitsrechnung betreffend die Irrfahrt im Straßennetz](https://doi.org/10.1007/BF01458701) - George Pólya, 1921, article, Mathematische Annalen. In German. Proves that the simple random walk on the integer lattice returns to its start with probability one in dimensions one and two, and with probability less than one in dimension three.
- **Exposé de la théorie des chaînes simples constantes de Markoff à un nombre fini d'états** - Wolfgang Doeblin, 1938, article, Revue Mathématique de l'Union Interbalkanique. In French. Introduces the coupling argument for the convergence of a finite Markov chain to its stationary distribution.
- [A Markov chain model for daily rainfall occurrence at Tel Aviv](https://doi.org/10.1002/qj.49708837511) - K. R. Gabriel and J. Neumann, 1962, article, Quarterly Journal of the Royal Meteorological Society. Fits a Markov chain with two states, wet and dry, to the occurrence of daily rainfall at Tel Aviv. P4 uses the model and applies it to an open record of daily rainfall.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).
- [Global Historical Climatology Network - Daily (GHCN-Daily), Version 3](https://www.ncei.noaa.gov/pub/data/ghcn/daily/) - Matthew J. Menne, Imke Durre and others, 2026, web page (free), NOAA National Centers for Environmental Information. [doi](https://doi.org/10.7289/V5D21VHZ). The subset used is the station file all/USW00093134.dly, Los Angeles Downtown/USC, 34.0236 N, 118.2911 W, elevation 54.6 m, in version 3.35-upd-2026122018. The daily precipitation is in tenths of a mm. Data of United States stations are works of the United States government.

### 3. Harmonic functions, martingales and Foster-Lyapunov criteria

[Read the chapter online](https://math3.tamnd.com/read/p4/harmonic-drift/).

Key ideas: harmonic function of a chain, minimal nonnegative solution, superharmonic function of a chain, Liouville property of a chain, drift of a function, Foster-Lyapunov criterion.

- **Stochastic Processes** - Joseph L. Doob, 1953, book, Wiley. Builds the theory of stochastic processes and martingales on the conditional expectation given a σ-algebra. The ISBN is that of the Wiley Classics reprint of 1990.
- **Markov Chains** - J. R. Norris, 1997, book, Cambridge University Press. A short and careful first text on discrete and continuous time chains, with first step analysis, recurrence and the ergodic theorem.
- **Markov Chains and Stochastic Stability** - Sean Meyn and Richard L. Tweedie, 2009, book, Cambridge University Press. A research text on chains with general state spaces. Chapter 17 proves the central limit theorem for functions of a chain, with the variance that includes the correlations at all lags.
- **Probability: Theory and Examples** - Rick Durrett, 2019, book, Cambridge University Press. A graduate text on measure-theoretic probability with many examples, from the laws of large numbers through martingales and Markov chains to Brownian motion. Its order of topics is close to that of P3.
- [On the Stochastic Matrices Associated with Certain Queuing Processes](https://doi.org/10.1214/aoms/1177728976) - F. G. Foster, 1953, article (free), The Annals of Mathematical Statistics. The paper on the transition matrices of queues for which Foster's criterion for positive recurrence is named.
- [Über eine Aufgabe der Wahrscheinlichkeitsrechnung betreffend die Irrfahrt im Straßennetz](https://doi.org/10.1007/BF01458701) - George Pólya, 1921, article, Mathematische Annalen. In German. Proves that the simple random walk on the integer lattice returns to its start with probability one in dimensions one and two, and with probability less than one in dimension three.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 4. Mixing, a first look

[Read the chapter online](https://math3.tamnd.com/read/p4/mixing-first-look/).

Key ideas: mixing time, lazy chain, strong stationary time, separation distance, riffle shuffle, spectral gap, relaxation time, conductance of a chain and 1 more.

- [Markov Chains and Mixing Times](https://pages.uoregon.edu/dlevin/MARKOV/) - David A. Levin, Yuval Peres and others, 2017, book (free), American Mathematical Society. The standard text on how fast a chain converges, with total variation distance and coupling as the main tools.
- [Bounds on the L^2 spectrum for Markov chains and Markov processes: a generalization of Cheeger's inequality](https://doi.org/10.1090/S0002-9947-1988-0930082-9) - Gregory F. Lawler and Alan D. Sokal, 1988, article (free), Transactions of the American Mathematical Society. A version of Cheeger's inequality for reversible and nonreversible Markov chains on general state spaces.
- [Trailing the Dovetail Shuffle to its Lair](https://doi.org/10.1214/aoap/1177005705) - Dave Bayer and Persi Diaconis, 1992, article (free), The Annals of Applied Probability. The chance of each order of a deck after any number of riffle shuffles, and sharp bounds on the distance to the uniform law.
- [Equation of state calculations by fast computing machines](https://doi.org/10.1063/1.1699114) - Nicholas Metropolis, Arianna W. Rosenbluth and others, 1953, article, The Journal of Chemical Physics. The Metropolis algorithm, a Markov chain whose stationary law is a given Boltzmann law, used to compute the properties of a system of hard disks.
- [A lower bound for the smallest eigenvalue of the Laplacian](https://doi.org/10.1515/9781400869312-013) - Jeff Cheeger, 1970, chapter, Problems in Analysis: A Symposium in Honor of Salomon Bochner. Bounds the first nonzero eigenvalue of the Laplacian of a compact Riemannian manifold from below by h^2/4, where h is the least ratio of the area of a hypersurface to the volume of the smaller part that it cuts off.
- [Monte Carlo sampling methods using Markov chains and their applications](https://doi.org/10.1093/biomet/57.1.97) - W. Keith Hastings, 1970, article, Biometrika. The extension of the Metropolis algorithm to proposals that are not symmetric.
- [Shuffling Cards and Stopping Times](https://doi.org/10.1080/00029890.1986.11971821) - David Aldous and Persi Diaconis, 1986, article, The American Mathematical Monthly. The paper on card shuffles and strong uniform times, among them the shuffle that puts the top card into the deck at random.
- [Approximate counting, uniform generation and rapidly mixing Markov chains](https://doi.org/10.1016/0890-5401(89)90067-9) - Alistair Sinclair and Mark Jerrum, 1989, article, Information and Computation. Defines the conductance of a reversible Markov chain and bounds its second eigenvalue by the conductance, so that a chain with large conductance mixes fast.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 5. Poisson processes

[Read the chapter online](https://math3.tamnd.com/read/p4/poisson-processes/).

Key ideas: point process, intensity measure, Poisson point process, mapping theorem for Poisson processes, marking theorem, Campbell's theorem, nonhomogeneous Poisson process, compound Poisson process and 1 more.

- **Das Gesetz der kleinen Zahlen** - Ladislaus von Bortkiewicz, 1898, book (free), B. G. Teubner. In German. Shows that counts of rare events in large populations follow the Poisson law. Pages 23 to 25 give the soldiers of the Prussian army killed by the kick of a horse, by army corps and year, from 1875 to 1894.
- **Théorie de l'addition des variables aléatoires** - Paul Lévy, 1937, book, Gauthier-Villars. Studies sums of dependent variables whose conditional mean, given the past terms, is zero, the condition that defines a martingale.
- **Poisson Processes** - J. F. C. Kingman, 1993, book, Clarendon Press, Oxford. A short book on Poisson processes in general spaces, with the superposition, mapping, colouring and marking theorems.
- [Lévy Processes and Stochastic Calculus](https://doi.org/10.1017/CBO9780511809781) - David Applebaum, 2009, book, Cambridge University Press. Chapter 1 (pages 1 to 81) is an account of Lévy processes, and Chapter 2 (pages 82 to 142) of martingales, stopping times and random measures. The chapter titles, the pages and the edition are those of the record at Crossref.
- [Lectures on the Poisson Process](https://doi.org/10.1017/9781316104477) - Günter Last and Mathew Penrose, 2017, book, Cambridge University Press. Chapter 2 is on point processes, Chapter 3 on Poisson processes, Chapter 5 on mappings, markings and thinnings, Chapter 6 on characterisations of the Poisson process and Chapter 7 on Poisson processes on the real line. The chapter titles are those of the records at Crossref.
- **Sandsynlighedsregning og telefonsamtaler** - A. K. Erlang, 1909, article (free), Nyt Tidsskrift for Matematik B. In Danish. Shows that the calls at a telephone exchange arrive as a Poisson stream, the first use of the Poisson process for traffic.
- [An application of the Poisson distribution](https://doi.org/10.1017/S0020268100035435) - R. D. Clarke, 1946, article, Journal of the Institute of Actuaries. Divides 144 square kilometres of south London into 576 squares of a quarter square kilometre and counts the flying bombs that hit each. The 537 hits give 229, 211, 93, 35, 7 and 1 squares with 0, 1, 2, 3, 4 and 5 or more hits, against 226.74, 211.39, 98.54, 30.62, 7.14 and 1.57 under the Poisson law, with a chi-square of 1.17 on 4 degrees of freedom.
- [A note on the intervals between coal-mining disasters](https://doi.org/10.1093/biomet/66.1.191) - R. G. Jarrett, 1979, article, Biometrika. Corrects and extends the list of explosions in British coal mines that killed 10 or more men, from 15 March 1851 to 22 March 1962, to 191 disasters. The R package boot holds the dates as the data set coal.
- **I. Approximerad framställning af sannolikhetsfunktionen. II. Återförsäkring af kollektivrisker** - Filip Lundberg, 1903, thesis, Uppsala University. In Swedish. Models the surplus of an insurance company by a compound Poisson process, the start of the theory of ruin; the exponential bound on the ruin probability carries his name.
- [boot: Bootstrap Functions](https://cran.r-project.org/package=boot) - Angelo Canty and Brian Ripley, 2025, software (free). [doi](https://doi.org/10.32614/CRAN.package.boot). The R package of functions and data sets for the book of Davison and Hinkley on bootstrap methods. The authors and the title are those of citation("boot") for version 1.3-32. Its data set coal gives the dates of 191 British coal-mining disasters as decimal years. The licence of the package is Unlimited.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).
- [ANSS Comprehensive Earthquake Catalog (ComCat), event count service](https://earthquake.usgs.gov/fdsnws/event/1/) - U.S. Geological Survey, 2026, web page (free), U.S. Geological Survey, Earthquake Hazards Program. Counts of earthquakes in the 30 years 1990 to 2019, from the query count with eventtype=earthquake: 45 664 of magnitude 5 to 5.99, 4151 of 6 to 6.99, 427 of 7 to 7.99 and 30 of 8 or more, so about 1500, 140, 14 and 1 each year. The catalogue gives the magnitude 7.0 for the earthquake in Haiti of 12 January 2010 and 9.1 for the earthquake off Tohoku, Japan, of 11 March 2011.

### 6. Continuous-time Markov chains and queues

[Read the chapter online](https://math3.tamnd.com/read/p4/chains-queues/).

Key ideas: explosion time, minimal chain, Yule process, Kolmogorov backward equation, Kolmogorov forward equation, uniformized chain, M/M/c queue, time reversal of a chain and 2 more.

- **Markov Chains** - J. R. Norris, 1997, book, Cambridge University Press. A short and careful first text on discrete and continuous time chains, with first step analysis, recurrence and the ergodic theorem.
- **Sandsynlighedsregning og telefonsamtaler** - A. K. Erlang, 1909, article (free), Nyt Tidsskrift for Matematik B. In Danish. Shows that the calls at a telephone exchange arrive as a Poisson stream, the first use of the Poisson process for traffic.
- [On the integro-differential equations of purely discontinuous Markoff processes](https://doi.org/10.1090/S0002-9947-1940-0002697-3) - Willy Feller, 1940, article (free), Transactions of the American Mathematical Society. On the forward and backward equations of Markov processes that change only by jumps.
- [Stochastic processes occurring in the theory of queues and their analysis by the method of the imbedded Markov chain](https://doi.org/10.1214/aoms/1177728975) - David G. Kendall, 1953, article (free), The Annals of Mathematical Statistics. Studies queues through a Markov chain in discrete time that is embedded in the process.
- [Über die analytischen Methoden in der Wahrscheinlichkeitsrechnung](https://doi.org/10.1007/BF01457949) - Andrey Kolmogorov, 1931, article, Mathematische Annalen. In German. Sets up Markov processes in continuous time by their transition functions, and derives the forward and backward differential equations for them.
- [The output of a queuing system](https://doi.org/10.1287/opre.4.6.699) - Paul J. Burke, 1956, article, Operations Research. Shows that in equilibrium the departures from a queue with Poisson arrivals, exponential service times and any number of servers have the same law as the arrivals.
- [Networks of waiting lines](https://doi.org/10.1287/opre.5.4.518) - James R. Jackson, 1957, article, Operations Research. Derives equilibrium quantities for a network of queues.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 7. Renewal theory

[Read the chapter online](https://math3.tamnd.com/read/p4/renewal-theory/).

Key ideas: renewal process, renewal function, elementary renewal theorem, renewal equation, Blackwell's renewal theorem, directly Riemann integrable, key renewal theorem, renewal reward theorem and 4 more.

- **An Introduction to Probability Theory and Its Applications, Volume II** - William Feller, 1971, book, Wiley. The second volume, on laws with densities, characteristic functions, Bochner's theorem, stable and infinitely divisible laws, and limit theorems.
- **Markov Chains and Stochastic Stability** - Sean Meyn and Richard L. Tweedie, 2009, book, Cambridge University Press. A research text on chains with general state spaces. Chapter 17 proves the central limit theorem for functions of a chain, with the variance that includes the correlations at all lags.
- **Probability: Theory and Examples** - Rick Durrett, 2019, book, Cambridge University Press. A graduate text on measure-theoretic probability with many examples, from the laws of large numbers through martingales and Markov chains to Brownian motion. Its order of topics is close to that of P3.
- [Fluctuation theory of recurrent events](https://doi.org/10.1090/s0002-9947-1949-0032114-7) - William Feller, 1949, article (free), Transactions of the American Mathematical Society. Recurrent events with whole waiting times, with applications to Markov chains.
- [On the Stochastic Matrices Associated with Certain Queuing Processes](https://doi.org/10.1214/aoms/1177728976) - F. G. Foster, 1953, article (free), The Annals of Mathematical Statistics. The paper on the transition matrices of queues for which Foster's criterion for positive recurrence is named.
- [Stochastic processes occurring in the theory of queues and their analysis by the method of the imbedded Markov chain](https://doi.org/10.1214/aoms/1177728975) - David G. Kendall, 1953, article (free), The Annals of Mathematical Statistics. Studies queues through a Markov chain in discrete time that is embedded in the process.
- [A renewal theorem](https://doi.org/10.1215/s0012-7094-48-01517-8) - David Blackwell, 1948, article, Duke Mathematical Journal. The theorem on the mean number of renewals in a window far from the start, for non-arithmetic laws of the gaps.
- [Some Problems in the Theory of Queues](https://doi.org/10.1111/j.2517-6161.1951.tb00080.x) - David G. Kendall, 1951, article, Journal of the Royal Statistical Society, Series B. A queue with one server is studied at the times when a customer leaves, which gives a Markov chain.
- [Renewal Theory and its Ramifications](https://doi.org/10.1111/j.2517-6161.1958.tb00294.x) - Walter L. Smith, 1958, article, Journal of the Royal Statistical Society, Series B. A survey of renewal theory and its uses.
- [A Proof for the Queuing Formula: L = λW](https://doi.org/10.1287/opre.9.3.383) - John D. C. Little, 1961, article, Operations Research. The paper with the proof of the relation between the mean number, the arrival rate and the mean time in a system.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).
- [Global Historical Climatology Network - Daily (GHCN-Daily), Version 3](https://www.ncei.noaa.gov/pub/data/ghcn/daily/) - Matthew J. Menne, Imke Durre and others, 2026, web page (free), NOAA National Centers for Environmental Information. [doi](https://doi.org/10.7289/V5D21VHZ). The subset used is the station file all/USW00093134.dly, Los Angeles Downtown/USC, 34.0236 N, 118.2911 W, elevation 54.6 m, in version 3.35-upd-2026122018. The daily precipitation is in tenths of a mm. Data of United States stations are works of the United States government.
- [ANSS Comprehensive Earthquake Catalog (ComCat), event count service](https://earthquake.usgs.gov/fdsnws/event/1/) - U.S. Geological Survey, 2026, web page (free), U.S. Geological Survey, Earthquake Hazards Program. Counts of earthquakes in the 30 years 1990 to 2019, from the query count with eventtype=earthquake: 45 664 of magnitude 5 to 5.99, 4151 of 6 to 6.99, 427 of 7 to 7.99 and 30 of 8 or more, so about 1500, 140, 14 and 1 each year. The catalogue gives the magnitude 7.0 for the earthquake in Haiti of 12 January 2010 and 9.1 for the earthquake off Tohoku, Japan, of 11 March 2011.

### 8. Branching processes

[Read the chapter online](https://math3.tamnd.com/read/p4/branching-processes/).

Key ideas: offspring distribution, subcritical branching process, critical branching process, supercritical branching process, size-biased law, Kesten-Stigum theorem, total progeny, multitype branching process and 2 more.

- [The Theory of Branching Processes](https://doi.org/10.1007/978-3-642-51866-9) - Theodore E. Harris, 1963, book, Springer. A monograph on branching processes, with chapters on neutron branching processes, on Markov branching processes in continuous time and on age-dependent processes.
- [Branching Processes](https://doi.org/10.1007/978-3-642-65371-1) - Krishna B. Athreya and Peter E. Ney, 1972, book, Springer. A monograph on branching processes. Chapter 5 treats processes with several types.
- [Stochastic Epidemic Models and Their Statistical Analysis](https://doi.org/10.1007/978-1-4612-1158-7) - Håkan Andersson and Tom Britton, 2000, book, Springer. Lecture notes on random models of epidemics. Chapter 2 is on the standard SIR epidemic model, and Chapter 12 is on vaccination.
- [Non-negative Matrices and Markov Chains](https://doi.org/10.1007/0-387-32792-4) - Eugene Seneta, 2006, book, Springer. The revised printing of the second edition of 1981. Chapter 1 proves the theorems of Perron and Frobenius, and the later chapters apply them to Markov chains.
- [On the probability of the extinction of families](https://doi.org/10.2307/2841222) - Henry William Watson and Francis Galton, 1875, article (free), The Journal of the Anthropological Institute of Great Britain and Ireland. Galton states the problem of the extinction of family names, and Watson solves it by iterating the generating function of the number of sons. Watson's conclusion that every name dies out was wrong; the smallest fixed point gives the answer.
- [A contribution to the mathematical theory of epidemics](https://doi.org/10.1098/rspa.1927.0118) - W. O. Kermack and A. G. McKendrick, 1927, article (free), Proceedings of the Royal Society of London. Series A. Introduces the model of susceptible, infected and removed people, with rates that may depend on the time since infection. For constant rates it proves the threshold theorem and the final size of an epidemic, and it compares the model with the deaths in the plague of Bombay in 1905-06.
- [The extinction of families, I](https://archive.org/details/sim_washington-academy-of-sciences-journal_1931-10-04_21_16) - Alfred J. Lotka, 1931, article (free), Journal of the Washington Academy of Sciences. Computes, from the rates of survival and of births in the United States in 1920, the chance that a newborn white male will have 0 to 10 sons, per 10 000 in the last column of Table 1. It finds 0.8797 for the chance that his male line dies out.
- [A limit theorem for multidimensional Galton-Watson processes](https://doi.org/10.1214/aoms/1177699266) - Harry Kesten and Bernt P. Stigum, 1966, article (free), The Annals of Mathematical Statistics. On the limit of the scaled generation sizes of a branching process with several types.
- [Conceptual proofs of L log L criteria for mean behavior of branching processes](https://doi.org/10.1214/aop/1176988176) - Russell Lyons, Robin Pemantle and others, 1995, article (free), The Annals of Probability. Proves the theorem of Kesten and Stigum and related criteria by size-biased trees.
- [Branching processes since 1873](https://doi.org/10.1112/jlms/s1-41.1.385) - David G. Kendall, 1966, article, Journal of the London Mathematical Society. A history of branching processes from the question of Galton in 1873, with the error in the first solution and its correction.
- [The total progeny in a branching process and a related random walk](https://doi.org/10.2307/3212112) - Meyer Dwass, 1969, article, Journal of Applied Probability. Proves that the total progeny of a branching process started by k individuals is n with the probability (k/n) P(S_n = n - k), where S_n is a sum of n offspring numbers.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 9. Gaussian processes

[Read the chapter online](https://math3.tamnd.com/read/p4/gaussian-processes/).

Key ideas: covariance function, stationary process, weakly stationary process, spectral measure of a stationary process, Ornstein-Uhlenbeck process, Brownian bridge, fractional Brownian motion, Karhunen-Loève expansion and 1 more.

- [Gaussian Processes for Machine Learning](http://gaussianprocess.org/gpml/) - Carl Edward Rasmussen and Christopher K. I. Williams, 2006, book (free), MIT Press. [doi](https://doi.org/10.7551/mitpress/3206.001.0001). Regression and classification with Gaussian processes, covariance functions and the choice of their parameters by the marginal likelihood. Section 5.4.3 fits a covariance function with eleven parameters to the carbon dioxide record of Mauna Loa up to 2003.
- **Stochastic Processes** - Joseph L. Doob, 1953, book, Wiley. Builds the theory of stochastic processes and martingales on the conditional expectation given a σ-algebra. The ISBN is that of the Wiley Classics reprint of 1990.
- [Functions of positive and negative type, and their connection with the theory of integral equations](https://doi.org/10.1098/rsta.1909.0016) - James Mercer, 1909, article (free), Philosophical Transactions of the Royal Society of London, Series A. Proves that a continuous symmetric kernel of positive type on an interval expands in the eigenfunctions of its integral operator, with nonnegative eigenvalues, and that the series converges absolutely and uniformly.
- [Differential-space](https://doi.org/10.1002/sapm192321131) - Norbert Wiener, 1923, article, Journal of Mathematics and Physics. Builds a measure on the space of continuous functions under which the increments are independent and Gaussian, the first rigorous construction of Brownian motion, and shows that almost every path is continuous.
- [On the theory of the Brownian motion](https://doi.org/10.1103/PhysRev.36.823) - G. E. Uhlenbeck and L. S. Ornstein, 1930, article, Physical Review. Calculates the mean values of the powers of the velocity and of the displacement of a free particle in Brownian motion with friction, and shows that both follow normal laws. It also treats a harmonically bound particle.
- [Fractional Brownian motions, fractional noises and applications](https://doi.org/10.1137/1010093) - Benoit B. Mandelbrot and John W. Van Ness, 1968, article, SIAM Review. Studies a family of Gaussian processes with one parameter H between 0 and 1 under the name fractional Brownian motion.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).
- [Trends in atmospheric carbon dioxide: monthly mean CO2 at Mauna Loa](https://gml.noaa.gov/ccgg/trends/data.html) - Xin Lan and Ralph Keeling, 2026, web page (free), NOAA Global Monitoring Laboratory. The file co2_mm_mlo.txt, created 16 December 2026, with the monthly mean CO2 in ppm from March 1958. The months to April 1974 come from C. David Keeling of the Scripps Institution of Oceanography. The file states that the data are made freely available to the public and the scientific community. The page asks users to credit Xin Lan, NOAA/GML, and Ralph Keeling, Scripps Institution of Oceanography.

### 10. The construction of Brownian motion

[Read the chapter online](https://math3.tamnd.com/read/p4/brownian-construction/).

Key ideas: modification of a process, indistinguishable processes, Kolmogorov-Chentsov theorem, Wiener series, d-dimensional Brownian motion.

- **Processus stochastiques et mouvement brownien** - Paul Lévy, 1948, book, Gauthier-Villars. In French. Studies Brownian motion through its paths, with the midpoint construction, the law of the maximum, local behaviour and the arcsine laws.
- **Convergence of Probability Measures** - Patrick Billingsley, 1999, book, Wiley. The second edition of the standard text on weak convergence in metric spaces. Section 6 has Prokhorov's theorem, Skorokhod's representation and the Lévy-Prokhorov metric.
- **Brownian Motion** - Peter Mörters and Yuval Peres, 2010, book, Cambridge University Press. A graduate text on Brownian motion through its paths, with Lévy's construction, nowhere differentiability, the reflection principle, Donsker's theorem and the fractal properties of the paths.
- **Probability: Theory and Examples** - Rick Durrett, 2019, book, Cambridge University Press. A graduate text on measure-theoretic probability with many examples, from the laws of large numbers through martingales and Markov chains to Brownian motion. Its order of topics is close to that of P3.
- [Théorie de la spéculation](https://doi.org/10.24033/asens.476) - Louis Bachelier, 1900, article (free), Annales scientifiques de l'École Normale Supérieure, 3e série. In French. Models the price of a bond on the Paris exchange as a limit of random walks, finds the Gaussian law with variance proportional to time and the law of the maximum by reflection.
- [Über die von der molekularkinetischen Theorie der Wärme geforderte Bewegung von in ruhenden Flüssigkeiten suspendierten Teilchen](https://doi.org/10.1002/andp.19053220806) - Albert Einstein, 1905, article, Annalen der Physik. In German. Shows that the displacement of a small particle in a liquid has a Gaussian law whose variance grows linearly in time, and links the rate to the number of molecules in a mole.
- [Differential-space](https://doi.org/10.1002/sapm192321131) - Norbert Wiener, 1923, article, Journal of Mathematics and Physics. Builds a measure on the space of continuous functions under which the increments are independent and Gaussian, the first rigorous construction of Brownian motion, and shows that almost every path is continuous.
- [Notes on random functions](https://doi.org/10.1007/BF01474606) - R. E. A. C. Paley, Norbert Wiener and others, 1933, article, Mathematische Zeitschrift. Proves that almost every path of Brownian motion is nowhere differentiable, and studies random Fourier series.
- [Weak Convergence of Stochastic Processes Whose Trajectories Have No Discontinuities of the Second Kind and the “Heuristic” Approach to the Kolmogorov-Smirnov Tests](https://doi.org/10.1137/1101013) - N. N. Chentsov, 1956, article, Theory of Probability & Its Applications. Cited for the moment condition on increments that bears the name of Chentsov.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 11. Path properties of Brownian motion

[Read the chapter online](https://math3.tamnd.com/read/p4/brownian-paths/).

Key ideas: Blumenthal's 0-1 law, Lévy's modulus of continuity theorem, point of increase, zero set of Brownian motion.

- **Théorie de l'addition des variables aléatoires** - Paul Lévy, 1937, book, Gauthier-Villars. Studies sums of dependent variables whose conditional mean, given the past terms, is zero, the condition that defines a martingale.
- **Processus stochastiques et mouvement brownien** - Paul Lévy, 1948, book, Gauthier-Villars. In French. Studies Brownian motion through its paths, with the midpoint construction, the law of the maximum, local behaviour and the arcsine laws.
- **Brownian Motion** - Peter Mörters and Yuval Peres, 2010, book, Cambridge University Press. A graduate text on Brownian motion through its paths, with Lévy's construction, nowhere differentiability, the reflection principle, Donsker's theorem and the fractal properties of the paths.
- **Probability: Theory and Examples** - Rick Durrett, 2019, book, Cambridge University Press. A graduate text on measure-theoretic probability with many examples, from the laws of large numbers through martingales and Markov chains to Brownian motion. Its order of topics is close to that of P3.
- [Über einen Satz der Wahrscheinlichkeitsrechnung](https://doi.org/10.4064/fm-6-1-9-20) - Aleksandr Khinchin, 1924, article (free), Fundamenta Mathematicae. In German, under the name A. Khintchine. Proves the law of the iterated logarithm for the number of successes in Bernoulli trials, the first exact rate of the strong law.
- [An extended Markov property](https://doi.org/10.1090/S0002-9947-1957-0088102-2) - Robert M. Blumenthal, 1957, article (free), Transactions of the American Mathematical Society. A paper on the Markov property at random times. Cited also for the 0-1 law that bears the name of Blumenthal.
- **Nonincrease everywhere of the Brownian motion process** - Aryeh Dvoretzky, Paul Erdős and others, 1961, paper (free), Proceedings of the Fourth Berkeley Symposium on Mathematical Statistics and Probability, Volume 2. Proves that almost every Brownian path has no point of increase. The method, which bounds the chance of a few small consecutive increments, gives a short proof of nowhere differentiability.
- [Notes on random functions](https://doi.org/10.1007/BF01474606) - R. E. A. C. Paley, Norbert Wiener and others, 1933, article, Mathematische Zeitschrift. Proves that almost every path of Brownian motion is nowhere differentiable, and studies random Fourier series.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 12. Continuous-time martingales, the strong Markov property and the reflection principle

[Read the chapter online](https://math3.tamnd.com/read/p4/continuous-martingales/).

Key ideas: martingale in continuous time, right-continuous filtration, usual conditions, càdlàg path, reflection principle for Brownian motion, arcsine law, Dynkin's formula.

- **Processus stochastiques et mouvement brownien** - Paul Lévy, 1948, book, Gauthier-Villars. In French. Studies Brownian motion through its paths, with the midpoint construction, the law of the maximum, local behaviour and the arcsine laws.
- **Stochastic Processes** - Joseph L. Doob, 1953, book, Wiley. Builds the theory of stochastic processes and martingales on the conditional expectation given a σ-algebra. The ISBN is that of the Wiley Classics reprint of 1990.
- **Theory of Markov Processes** - Eugene B. Dynkin, 1961, book, Pergamon Press. Translated from the Russian book of 1959. Dynkin uses the classes now called π-systems and Dynkin systems, and the theorem that joins them, to prove that measures agree.
- **Brownian Motion** - Peter Mörters and Yuval Peres, 2010, book, Cambridge University Press. A graduate text on Brownian motion through its paths, with Lévy's construction, nowhere differentiability, the reflection principle, Donsker's theorem and the fractal properties of the paths.
- **Probability: Theory and Examples** - Rick Durrett, 2019, book, Cambridge University Press. A graduate text on measure-theoretic probability with many examples, from the laws of large numbers through martingales and Markov chains to Brownian motion. Its order of topics is close to that of P3.
- [Two-dimensional Brownian motion and harmonic functions](https://doi.org/10.3792/pia/1195572706) - Shizuo Kakutani, 1944, article (free), Proceedings of the Imperial Academy (Tokyo). Connects the Dirichlet problem in the plane with the point at which a Brownian motion leaves the region.
- [Some theorems concerning Brownian motion](https://doi.org/10.1090/s0002-9947-1956-0079377-3) - Gilbert A. Hunt, 1956, article (free), Transactions of the American Mathematical Society. A paper on Brownian motion in the Transactions, cited for the strong Markov property.
- [An extended Markov property](https://doi.org/10.1090/S0002-9947-1957-0088102-2) - Robert M. Blumenthal, 1957, article (free), Transactions of the American Mathematical Society. A paper on the Markov property at random times. Cited also for the 0-1 law that bears the name of Blumenthal.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 13. Donsker's invariance principle

[Read the chapter online](https://math3.tamnd.com/read/p4/donsker/).

Key ideas: Donsker's invariance principle, Skorokhod embedding.

- **Processus stochastiques et mouvement brownien** - Paul Lévy, 1948, book, Gauthier-Villars. In French. Studies Brownian motion through its paths, with the midpoint construction, the law of the maximum, local behaviour and the arcsine laws.
- **An invariance principle for certain probability limit theorems** - Monroe D. Donsker, 1951, book, American Mathematical Society. Proves that the rescaled partial sums of independent variables with mean zero and finite variance converge in law to Brownian motion, so that limits of functionals of the walk can be found from any one walk.
- **Convergence of Probability Measures** - Patrick Billingsley, 1999, book, Wiley. The second edition of the standard text on weak convergence in metric spaces. Section 6 has Prokhorov's theorem, Skorokhod's representation and the Lévy-Prokhorov metric.
- **Brownian Motion** - Peter Mörters and Yuval Peres, 2010, book, Cambridge University Press. A graduate text on Brownian motion through its paths, with Lévy's construction, nowhere differentiability, the reflection principle, Donsker's theorem and the fractal properties of the paths.
- [On certain limit theorems of the theory of probability](https://doi.org/10.1090/S0002-9904-1946-08560-2) - Paul Erdős and Mark Kac, 1946, article (free), Bulletin of the American Mathematical Society. A paper on limit laws of functionals of the partial sums of independent variables.
- [On the law of the iterated logarithm](https://doi.org/10.2307/2371287) - Philip Hartman and Aurel Wintner, 1941, article, American Journal of Mathematics. Proves the law of the iterated logarithm for independent identically distributed variables with a finite variance.
- [Convergence of random processes and limit theorems in probability theory](https://doi.org/10.1137/1101016) - Yu. V. Prokhorov, 1956, article, Theory of Probability and Its Applications. Proves that a family of laws on a complete separable metric space is relatively compact if and only if it is tight, defines the metric on laws that now has his name, and applies both to random processes.
- [Limit theorems for stochastic processes](https://doi.org/10.1137/1101022) - A. V. Skorokhod, 1956, article, Theory of Probability and Its Applications. Introduces the topologies on paths with jumps, and shows that weak convergence on a complete separable metric space can be realized by almost sure convergence on one probability space.
- [An invariance principle for the law of the iterated logarithm](https://doi.org/10.1007/BF00534910) - Volker Strassen, 1964, article, Zeitschrift für Wahrscheinlichkeitstheorie und Verwandte Gebiete. The paper that connects the law of the iterated logarithm for partial sums with that for the paths of Brownian motion.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).
- [ANSS Comprehensive Earthquake Catalog (ComCat), event count service](https://earthquake.usgs.gov/fdsnws/event/1/) - U.S. Geological Survey, 2026, web page (free), U.S. Geological Survey, Earthquake Hazards Program. Counts of earthquakes in the 30 years 1990 to 2019, from the query count with eventtype=earthquake: 45 664 of magnitude 5 to 5.99, 4151 of 6 to 6.99, 427 of 7 to 7.99 and 30 of 8 or more, so about 1500, 140, 14 and 1 each year. The catalogue gives the magnitude 7.0 for the earthquake in Haiti of 12 January 2010 and 9.1 for the earthquake off Tohoku, Japan, of 11 March 2011.

## People

The people whose works this volume cites most, and the people chosen for it.

- **David G. Kendall** - Volumes: [P1](../volumes/P1-probability.md), [P4](../volumes/P4-stochastic-processes.md). Cited works: 3.
- **Yuval Peres** - Volumes: [A2](../volumes/A2-advanced-linear-algebra.md), [N8](../volumes/N8-fourier-analysis.md), [N9](../volumes/N9-partial-differential-equations.md), [N20](../volumes/N20-geometric-measure-theory.md), [P1](../volumes/P1-probability.md), [P3](../volumes/P3-probability-theory.md), [P4](../volumes/P4-stochastic-processes.md), [P6](../volumes/P6-stochastic-calculus.md) and 1 more. Cited works: 5.
- **Andrey N. Kolmogorov** - Volumes: [S21](../volumes/S21-counting-and-probability.md), [F5](../volumes/F5-computability.md), [N6](../volumes/N6-measure.md), [N8](../volumes/N8-fourier-analysis.md), [N10](../volumes/N10-dynamical-systems.md), [N13](../volumes/N13-harmonic-analysis.md), [N16](../volumes/N16-ergodic-theory.md), [G13](../volumes/G13-schemes.md) and 6 more. Cited works: 15.
- **Mark Kac** - Volumes: [N9](../volumes/N9-partial-differential-equations.md), [N10](../volumes/N10-dynamical-systems.md), [N12](../volumes/N12-spectral-theory.md), [N16](../volumes/N16-ergodic-theory.md), [D4](../volumes/D4-probabilistic-method.md), [P1](../volumes/P1-probability.md), [P4](../volumes/P4-stochastic-processes.md), [P5](../volumes/P5-information-theory.md). Cited works: 4.
- **Norbert Wiener** - Volumes: [N6](../volumes/N6-measure.md), [N7](../volumes/N7-functional-analysis.md), [N8](../volumes/N8-fourier-analysis.md), [N9](../volumes/N9-partial-differential-equations.md), [N12](../volumes/N12-spectral-theory.md), [N13](../volumes/N13-harmonic-analysis.md), [N16](../volumes/N16-ergodic-theory.md), [N24](../volumes/N24-integral-equations.md) and 4 more. Cited works: 12.
- **Patrick Billingsley** - Volumes: [N6](../volumes/N6-measure.md), [P1](../volumes/P1-probability.md), [P2](../volumes/P2-statistics.md), [P3](../volumes/P3-probability-theory.md), [P4](../volumes/P4-stochastic-processes.md). Cited works: 3.
- **Paul Erdős** - Volumes: [F2](../volumes/F2-logic.md), [F9](../volumes/F9-forcing.md), [N16](../volumes/N16-ergodic-theory.md), [G1](../volumes/G1-topology.md), [T1](../volumes/T1-elementary-number-theory.md), [T8](../volumes/T8-diophantine-approximation.md), [D1](../volumes/D1-discrete-mathematics.md), [D2](../volumes/D2-combinatorics.md) and 6 more. Cited works: 52.
- **Paul Lévy** - Volumes: [N1](../volumes/N1-calculus.md), [N16](../volumes/N16-ergodic-theory.md), [P3](../volumes/P3-probability-theory.md), [P4](../volumes/P4-stochastic-processes.md), [P6](../volumes/P6-stochastic-calculus.md), [P8](../volumes/P8-high-dimensional-probability.md). Cited works: 7.
- **Percy John Daniell** - Volumes: [N3](../volumes/N3-real-analysis.md), [N6](../volumes/N6-measure.md), [P4](../volumes/P4-stochastic-processes.md). Cited works: 2.
- **Persi Diaconis** - Volumes: [G12](../volumes/G12-lie-groups.md), [D1](../volumes/D1-discrete-mathematics.md), [D4](../volumes/D4-probabilistic-method.md), [D7](../volumes/D7-extremal-combinatorics.md), [P4](../volumes/P4-stochastic-processes.md), [P8](../volumes/P8-high-dimensional-probability.md). Cited works: 9.
- **Shizuo Kakutani** - Volumes: [N6](../volumes/N6-measure.md), [N9](../volumes/N9-partial-differential-equations.md), [N16](../volumes/N16-ergodic-theory.md), [P3](../volumes/P3-probability-theory.md), [P4](../volumes/P4-stochastic-processes.md). Cited works: 6.
- **William Feller** - Volumes: [S21](../volumes/S21-counting-and-probability.md), [D1](../volumes/D1-discrete-mathematics.md), [P1](../volumes/P1-probability.md), [P3](../volumes/P3-probability-theory.md), [P4](../volumes/P4-stochastic-processes.md). Cited works: 5.

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).
- [Global Historical Climatology Network - Daily (GHCN-Daily), Version 3](https://www.ncei.noaa.gov/pub/data/ghcn/daily/) - Matthew J. Menne, Imke Durre and others, 2026, web page (free), NOAA National Centers for Environmental Information. [doi](https://doi.org/10.7289/V5D21VHZ). The subset used is the station file all/USW00093134.dly, Los Angeles Downtown/USC, 34.0236 N, 118.2911 W, elevation 54.6 m, in version 3.35-upd-2026122018. The daily precipitation is in tenths of a mm. Data of United States stations are works of the United States government.
- [Trends in atmospheric carbon dioxide: monthly mean CO2 at Mauna Loa](https://gml.noaa.gov/ccgg/trends/data.html) - Xin Lan and Ralph Keeling, 2026, web page (free), NOAA Global Monitoring Laboratory. The file co2_mm_mlo.txt, created 16 December 2026, with the monthly mean CO2 in ppm from March 1958. The months to April 1974 come from C. David Keeling of the Scripps Institution of Oceanography. The file states that the data are made freely available to the public and the scientific community. The page asks users to credit Xin Lan, NOAA/GML, and Ralph Keeling, Scripps Institution of Oceanography.
- [ANSS Comprehensive Earthquake Catalog (ComCat), event count service](https://earthquake.usgs.gov/fdsnws/event/1/) - U.S. Geological Survey, 2026, web page (free), U.S. Geological Survey, Earthquake Hazards Program. Counts of earthquakes in the 30 years 1990 to 2019, from the query count with eventtype=earthquake: 45 664 of magnitude 5 to 5.99, 4151 of 6 to 6.99, 427 of 7 to 7.99 and 30 of 8 or more, so about 1500, 140, 14 and 1 each year. The catalogue gives the magnitude 7.0 for the earthquake in Haiti of 12 January 2010 and 9.1 for the earthquake off Tohoku, Japan, of 11 March 2011.
- [boot: Bootstrap Functions](https://cran.r-project.org/package=boot) - Angelo Canty and Brian Ripley, 2025, software (free). [doi](https://doi.org/10.32614/CRAN.package.boot). The R package of functions and data sets for the book of Davison and Hinkley on bootstrap methods. The authors and the title are those of citation("boot") for version 1.3-32. Its data set coal gives the dates of 191 British coal-mining disasters as decimal years. The licence of the package is Unlimited.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Probability/Kernel/IonescuTulcea`, `Mathlib/Probability/Process` (`Kolmogorov.lean`, `Filtration.lean`, `Stopping.lean`, `HittingTime.lean`), `Mathlib/Probability/BrownianMotion`, `Mathlib/Probability/Distributions/Gaussian/IsGaussianProcess`, `Mathlib/Probability/Distributions/Poisson`; Markov chains, renewal theory and Donsker's theorem have little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
