# P5 Information Theory

This page in Vietnamese: [Tiếng Việt](../vi/volumes/P5-information-theory.md).

[Awesome Math 3.0](../README.md) / [Probability and statistics](../shelves/P-probability-and-statistics.md) / P5

Graduate. Status: being written. Size: 475 pages. 7 of 12 chapters written.

## Read it

- [Read online](https://math3.tamnd.com/read/p5/) - The handbook volume on the website, chapter by chapter.
- [PDF](https://github.com/tamnd/math3-handbook/releases/latest/download/P5-information-theory.pdf) - The handbook volume as one PDF, from the latest release.
- [EPUB](https://github.com/tamnd/math3-handbook/releases/latest/download/P5-information-theory.epub) - The handbook volume as an e-book, from the latest release.

## Before and after

Read first: [P1 Probability](../volumes/P1-probability.md), [N3 Real Analysis](../volumes/N3-real-analysis.md).

Read next: [D8 Additive Combinatorics](../volumes/D8-additive-combinatorics.md), [P19 Modern Coding Theory](../volumes/P19-modern-coding-theory.md).

## Why read it

Entropy measures how much a message can be compressed, and capacity measures how fast it can be sent through noise. Shannon proved in 1948 that both limits can be reached, and the proof (random codes, typical sets, Fano's inequality) is a method that statistics, combinatorics and learning theory now use. This volume is also the home of entropy for the rest of the library.

**Milestone.** Shannon's channel coding theorem: every rate below capacity is achievable with error probability tending to 0 (by random coding and joint typicality), and no rate above it is (by Fano's inequality), with the source-channel separation theorem as a corollary.

## Start here

The books that most chapters of this volume cite.

- [Elements of Information Theory](https://doi.org/10.1002/047174882X) - Thomas M. Cover and Joy A. Thomas, 2006, book, Wiley. The standard textbook of information theory, with entropy, typical sequences, data compression and channel capacity.
- [Information Theory: From Coding to Learning](https://doi.org/10.1017/9781108966351) - Yury Polyanskiy and Yihong Wu, 2025, book, Cambridge University Press. A graduate textbook that develops data compression, channel coding and rate-distortion theory with bounds for each block length, and applies information measures to statistics and learning.
- [Information Theory: Coding Theorems for Discrete Memoryless Systems](https://doi.org/10.1017/CBO9780511921889) - Imre Csiszár and János Körner, 2011, book, Cambridge University Press. The standard work on coding theorems for finite alphabets, with sharp exponents and the method of types.
- [The Ergodic Theory of Discrete Sample Paths](https://doi.org/10.1090/gsm/013) - Paul C. Shields, 1996, book, American Mathematical Society. A book on stationary sources from the point of view of one sequence, with entropy, return times, data compression and Bernoulli processes.

## Chapters

### 1. Entropy and its chain rule

[Read the chapter online](https://math3.tamnd.com/read/p5/entropy-chain-rule/).

Key ideas: Shannon entropy, bit of information, Gibbs' inequality, joint entropy, conditional entropy of a random variable, chain rule for entropy, grouping rule for entropy.

- [Elements of Information Theory](https://doi.org/10.1002/047174882X) - Thomas M. Cover and Joy A. Thomas, 2006, book, Wiley. The standard textbook of information theory, with entropy, typical sequences, data compression and channel capacity.
- [Information Theory: From Coding to Learning](https://doi.org/10.1017/9781108966351) - Yury Polyanskiy and Yihong Wu, 2025, book, Cambridge University Press. A graduate textbook that develops data compression, channel coding and rate-distortion theory with bounds for each block length, and applies information measures to statistics and learning.
- [The efficient construction of an unbiased random sequence](https://doi.org/10.1214/aoms/1177692552) - Peter Elias, 1972, article (free), Annals of Mathematical Statistics. Turns blocks of independent tosses of a biased coin into an unbiased random sequence.
- [Transmission of information](https://doi.org/10.1002/j.1538-7305.1928.tb01236.x) - R. V. L. Hartley, 1928, article, Bell System Technical Journal. Measures the information of a message by a logarithm of the number of possible messages. Shannon names this paper as a basis of his theory.
- [A mathematical theory of communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) - Claude E. Shannon, 1948, article, Bell System Technical Journal. Defines the entropy of a source and proves that its messages can be coded with a mean length close to the entropy and no shorter. Part II is in the same volume, pages 623 to 656.
- **Various techniques used in connection with random digits** - John von Neumann, 1951, chapter, Monte Carlo Method. The middle-square generator, the rejection method, and the remark that arithmetic methods of producing random digits are a state of sin.
- [On the concept of entropy of a finite probabilistic scheme](https://zbmath.org/3118807) - D. K. Faddeev, 1956, article, Uspekhi Matematicheskikh Nauk. In Russian. Characterizes the entropy of finite laws by a short list of conditions.
- [The complexity of nonuniform random number generation](https://zbmath.org/3614066) - Donald E. Knuth and Andrew C. Yao, 1976, chapter, Algorithms and Complexity: New Directions and Recent Results. Studies trees of fair coin flips that produce a given law, and the least mean number of flips. The book has the papers of a symposium at Carnegie Mellon University in April 1976.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 2. Relative entropy, mutual information and data processing

[Read the chapter online](https://math3.tamnd.com/read/p5/divergence-information/).

Key ideas: divergence of two laws, log sum inequality, mutual information, conditional mutual information, Markov triple of random variables, data processing inequality, strong data processing inequality, Stein's lemma for tests and 2 more.

- [Elements of Information Theory](https://doi.org/10.1002/047174882X) - Thomas M. Cover and Joy A. Thomas, 2006, book, Wiley. The standard textbook of information theory, with entropy, typical sequences, data compression and channel capacity.
- [Information Theory: Coding Theorems for Discrete Memoryless Systems](https://doi.org/10.1017/CBO9780511921889) - Imre Csiszár and János Körner, 2011, book, Cambridge University Press. The standard work on coding theorems for finite alphabets, with sharp exponents and the method of types.
- [Information Theory: From Coding to Learning](https://doi.org/10.1017/9781108966351) - Yury Polyanskiy and Yihong Wu, 2025, book, Cambridge University Press. A graduate textbook that develops data compression, channel coding and rate-distortion theory with bounds for each block length, and applies information measures to statistics and learning.
- [On information and sufficiency](https://doi.org/10.1214/aoms/1177729694) - S. Kullback and R. A. Leibler, 1951, article (free), The Annals of Mathematical Statistics. The paper that studies the mean information for discrimination, now the Kullback-Leibler divergence.
- [A measure of asymptotic efficiency for tests of a hypothesis based on the sum of observations](https://doi.org/10.1214/aoms/1177729330) - Herman Chernoff, 1952, article (free), Annals of Mathematical Statistics. Bounds the tails of a sum of independent variables with the moment generating function, and finds their exact exponential rate.
- [I-divergence geometry of probability distributions and minimization problems](https://doi.org/10.1214/aop/1176996454) - Imre Csiszár, 1975, article (free), The Annals of Probability. Studies the law nearest to a given law in a convex set of laws, with the inequality for three laws.
- [Spreading of sets in product spaces and hypercontraction of the Markov operator](https://doi.org/10.1214/aop/1176995937) - Rudolf Ahlswede and Peter Gács, 1976, article (free), The Annals of Probability. An early study of the factor by which a channel contracts the divergence, and of its link with hypercontraction.
- [Information theory and statistical mechanics](https://doi.org/10.1103/PhysRev.106.620) - Edwin T. Jaynes, 1957, article, Physical Review. Proposes to choose, among the distributions with given means, the one of largest entropy, and derives the Gibbs distributions of statistical mechanics in this way.
- [Signal propagation and noisy circuits](https://doi.org/10.1109/18.796377) - William S. Evans and Leonard J. Schulman, 1999, article, IEEE Transactions on Information Theory. Bounds the information that passes through a network of noisy parts, and applies this to circuits with noise.
- [Which Boolean functions maximize mutual information on noisy inputs?](https://doi.org/10.1109/TIT.2014.2326877) - Thomas A. Courtade and Gowtham R. Kumar, 2014, article, IEEE Transactions on Information Theory. States the conjecture that one coordinate keeps the most information among all Boolean functions of fair bits seen with noise.
- [A proof of the most informative Boolean function conjecture](https://arxiv.org/abs/2609.24931) - Zijie Chen, Amin Gohari and others, 2026, preprint (free). Preprint of September 21, 2026. Claims a proof of the Courtade-Kumar conjecture with the help of a computer, and says that Lean has checked the entire proof. We know of no refereed version.
- [A proof of the asymmetric half-order noise stability conjecture on the Boolean cube](https://arxiv.org/abs/2612.22557) - Vu Khac Ky, 2026, preprint (free). Preprint of December 14, 2026. Claims two inequalities for noisy Boolean functions, and says that the Courtade-Kumar bound follows for every Boolean function. We know of no refereed version.
- [Dictators are most informative](https://arxiv.org/abs/2609.24184) - Vu Khac Ky and Tuan Tran, 2026, preprint (free). Preprint of September 21, 2026. Claims a proof of the Courtade-Kumar conjecture. We know of no refereed version.
- [The most informative bit and beyond: a proof of the Courtade-Kumar conjecture and multibit extensions](https://arxiv.org/abs/2609.26444) - Hessam Mahdavifar and Ahmad Beirami, 2026, preprint (free). Preprint of September 22, 2026. Claims a proof of the Courtade-Kumar conjecture, and studies functions with several bits. We know of no refereed version.
- [Sharp binary-information contraction on the discrete cube](https://github.com/openai/math/blob/main/preprints/Sharp-binary-information-contraction-on-the-discrete-cube-September-24-2026/main.pdf) - OpenAI, 2026, report (free), OpenAI. Claims a bound for the information that a binary channel keeps after noise, which would prove the Courtade-Kumar conjecture. We know of no refereed version.
- [Hellinger contraction with arbitrary Boolean output bias](https://github.com/openai/math/blob/main/preprints/Hellinger-contraction-with-arbitrary-Boolean-output-bias-September-24-2026/main.pdf) - OpenAI, 2026, report (free), OpenAI. Claims the Hellinger conjecture for Boolean functions with noise, which would also give the Courtade-Kumar bound. We know of no refereed version.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 3. Information inequalities: Han, Shearer and entropy in combinatorics

[Read the chapter online](https://math3.tamnd.com/read/p5/entropy-inequalities/).

Key ideas: submodularity of entropy, Han's inequality, Shearer's inequality, fractional edge cover, Kahn's bound for independent sets, Brègman's theorem, entropic Ruzsa distance, non-Shannon inequality.

- [Elements of Information Theory](https://doi.org/10.1002/047174882X) - Thomas M. Cover and Joy A. Thomas, 2006, book, Wiley. The standard textbook of information theory, with entropy, typical sequences, data compression and channel capacity.
- **The Probabilistic Method** - Noga Alon and Joel H. Spencer, 2016, book, Wiley. The standard book on the probabilistic method in combinatorics, from linearity of expectation and the large cut to the deletion method and the local lemma.
- [Information Theory: From Coding to Learning](https://doi.org/10.1017/9781108966351) - Yury Polyanskiy and Yihong Wu, 2025, book, Cambridge University Press. A graduate textbook that develops data compression, channel coding and rate-distortion theory with bounds for each block length, and applies information measures to statistics and learning.
- [An inequality related to the isoperimetric inequality](https://doi.org/10.1090/s0002-9904-1949-09320-5) - Lynn H. Loomis and Hassler Whitney, 1949, article (free), Bulletin of the American Mathematical Society. Bounds the volume of a set by the areas of its projections on the coordinate planes. Two pages.
- [On a conjecture of Marton](https://arxiv.org/abs/2311.05762) - W. T. Gowers, Ben Green and others, 2025, article (free), Annals of Mathematics. [doi](https://doi.org/10.4007/annals.2025.201.2.5). Proves the polynomial Freiman-Ruzsa conjecture in characteristic 2. The preprint appeared on 9 November 2023, and its second version thanks the Lean project that checked the proof in three weeks.
- [Nonnegative entropy measures of multivariate symmetric correlations](https://doi.org/10.1016/S0019-9958(78)90275-9) - Te Sun Han, 1978, article, Information and Control. The inequalities for averages of entropies over all subsets of one size.
- [Some intersection theorems for ordered sets and graphs](https://doi.org/10.1016/0097-3165(86)90019-1) - Fan R. K. Chung, Ronald L. Graham and others, 1986, article, Journal of Combinatorial Theory, Series A. The first paper with Shearer's inequality, and the bound for families of graphs whose intersections contain a triangle.
- [An entropy proof of Bregman's theorem](https://doi.org/10.1006/jcta.1996.2727) - Jaikumar Radhakrishnan, 1997, article, Journal of Combinatorial Theory, Series A. The proof with a random order of the rows.
- [On the number of copies of one hypergraph in another](https://doi.org/10.1007/BF02780332) - Ehud Friedgut and Jeff Kahn, 1998, article, Israel Journal of Mathematics. The largest number of copies up to a constant factor, with the fractional cover number as the exponent.
- [On characterization of entropy function via information inequalities](https://doi.org/10.1109/18.681320) - Zhen Zhang and Raymond W. Yeung, 1998, article, IEEE Transactions on Information Theory. The first inequality for four variables that does not follow from Shannon's inequalities.
- [An entropy approach to the hard-core model on bipartite graphs](https://doi.org/10.1017/S0963548301004631) - Jeff Kahn, 2001, article, Combinatorics, Probability and Computing. The bound for the number of independent sets of a regular bipartite graph.
- [Sumsets and entropy](https://doi.org/10.1002/rsa.20248) - Imre Z. Ruzsa, 2009, article, Random Structures & Algorithms. Compares inequalities for sizes of sumsets with inequalities for entropies of sums.
- [A superadditivity and submultiplicativity property for cardinalities of sumsets](https://doi.org/10.1007/s00493-010-2413-6) - Katalin Gyarmati, Máté Matolcsi and others, 2010, article, Combinatorica. Bounds for the size of a sum of several sets by the sizes of sums with fewer terms.
- [Sumset and inverse sumset theory for Shannon entropy](https://doi.org/10.1017/S0963548309990642) - Terence Tao, 2010, article, Combinatorics, Probability and Computing. Sumset estimates for entropy in place of the logarithm of the size.
- [The number of independent sets in a regular graph](https://doi.org/10.1017/S0963548309990538) - Yufei Zhao, 2010, article, Combinatorics, Probability and Computing. The bound of Kahn for all regular graphs, by a bipartite double cover. Preprint arXiv:0909.3354.
- [Non-Shannon information inequalities in four random variables](https://arxiv.org/abs/1104.3602) - Randall Dougherty, Chris Freiling and others, 2011, preprint (free). Lists many inequalities for four variables that do not follow from Shannon's inequalities, and proves that of Zhang and Yeung.
- [Three tutorial lectures on entropy and counting](https://arxiv.org/abs/1406.7872) - David Galvin, 2014, preprint (free). Shearer's inequality, the bounds of Friedgut and Kahn, Kahn and Brègman, with full proofs.
- [A constant lower bound for the union-closed sets conjecture](https://arxiv.org/abs/2211.09055) - Justin Gilmer, 2022, preprint (free). Preprint of 16 November 2022. The first constant lower bound, 0.01, by entropy.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 4. The asymptotic equipartition property

[Read the chapter online](https://math3.tamnd.com/read/p5/equipartition/).

Key ideas: asymptotic equipartition property, varentropy, typical set, type class of a word, entropy rate, ergodic source.

- [The Ergodic Theory of Discrete Sample Paths](https://doi.org/10.1090/gsm/013) - Paul C. Shields, 1996, book, American Mathematical Society. A book on stationary sources from the point of view of one sequence, with entropy, return times, data compression and Bernoulli processes.
- [Elements of Information Theory](https://doi.org/10.1002/047174882X) - Thomas M. Cover and Joy A. Thomas, 2006, book, Wiley. The standard textbook of information theory, with entropy, typical sequences, data compression and channel capacity.
- [Information Theory: Coding Theorems for Discrete Memoryless Systems](https://doi.org/10.1017/CBO9780511921889) - Imre Csiszár and János Körner, 2011, book, Cambridge University Press. The standard work on coding theorems for finite alphabets, with sharp exponents and the method of types.
- [The basic theorems of information theory](https://doi.org/10.1214/aoms/1177729028) - Brockway McMillan, 1953, article (free), The Annals of Mathematical Statistics. Gives the theorems of Shannon in the language of probability, and proves the convergence in mean of the information per symbol.
- [The individual ergodic theorem of information theory](https://doi.org/10.1214/aoms/1177706899) - Leo Breiman, 1957, article (free), The Annals of Mathematical Statistics. Proves that the information per symbol converges almost everywhere for an ergodic source with a finite alphabet. A correction is in volume 31 (1960), pages 809 to 810.
- [Approximations for the entropy for functions of Markov chains](https://doi.org/10.1214/aoms/1177704462) - John J. Birch, 1962, article (free), The Annals of Mathematical Statistics. Bounds the entropy rate of a function of a finite Markov chain from both sides, and shows that the bounds meet at an exponential speed if all transition probabilities are positive.
- [Optimal Lossless Data Compression: Non-Asymptotics and Asymptotics](https://doi.org/10.1109/tit.2013.2291007) - Ioannis Kontoyiannis and Sergio Verdú, 2014, article (free), IEEE Transactions on Information Theory. Studies the best lossless codes for a given length, with a correction of the order of the square root of the length, and proves again an approximation of Strassen.
- [A mathematical theory of communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) - Claude E. Shannon, 1948, article, Bell System Technical Journal. Defines the entropy of a source and proves that its messages can be coded with a mean length close to the entropy and no shorter. Part II is in the same volume, pages 623 to 656.
- [Prediction and entropy of printed English](https://doi.org/10.1002/j.1538-7305.1951.tb01366.x) - Claude E. Shannon, 1951, article, Bell System Technical Journal. Estimates the entropy of one letter of English text from tables of the frequencies of letters, short blocks and words and from people who guess the next letter, and finds a value of the order of one bit for long contexts.
- [Channel coding rate in the finite blocklength regime](https://doi.org/10.1109/tit.2010.2043769) - Yury Polyanskiy, H. Vincent Poor and others, 2010, article, IEEE Transactions on Information Theory. Studies the best rate of a channel code for a given length and error, with bounds for each length and a second term of the order of the square root of the length.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 5. Lossless source coding: Kraft's inequality, Huffman and arithmetic codes

[Read the chapter online](https://math3.tamnd.com/read/p5/source-coding/).

Key ideas: uniquely decodable code, Sardinas-Patterson test, McMillan's inequality, Shannon code, Shannon-Fano-Elias code, arithmetic code.

- [Elements of Information Theory](https://doi.org/10.1002/047174882X) - Thomas M. Cover and Joy A. Thomas, 2006, book, Wiley. The standard textbook of information theory, with entropy, typical sequences, data compression and channel capacity.
- [Information Theory: From Coding to Learning](https://doi.org/10.1017/9781108966351) - Yury Polyanskiy and Yihong Wu, 2025, book, Cambridge University Press. A graduate textbook that develops data compression, channel coding and rate-distortion theory with bounds for each block length, and applies information measures to statistics and learning.
- [A mathematical theory of communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) - Claude E. Shannon, 1948, article, Bell System Technical Journal. Defines the entropy of a source and proves that its messages can be coded with a mean length close to the entropy and no shorter. Part II is in the same volume, pages 623 to 656.
- [A method for the construction of minimum-redundancy codes](https://doi.org/10.1109/JRPROC.1952.273898) - David A. Huffman, 1952, article, Proceedings of the IRE. Builds a prefix code of least mean length by merging the two least probable messages again and again, and proves that the code is optimal.
- **A necessary and sufficient condition for the unique decomposition of coded messages** - August A. Sardinas and George W. Patterson, 1953, paper, Convention Record of the I.R.E., 1953 National Convention, Part 8: Information Theory. Gives the test with rests that decides if a finite code is uniquely decodable.
- [Two inequalities implied by unique decipherability](https://doi.org/10.1109/TIT.1956.1056818) - Brockway McMillan, 1956, article, IRE Transactions on Information Theory. Proves the inequality of Kraft for all uniquely decodable codes, not only for prefix codes.
- [Generalized Kraft inequality and arithmetic coding](https://doi.org/10.1147/rd.203.0198) - Jorma J. Rissanen, 1976, article, IBM Journal of Research and Development. Encodes and decodes strings by arithmetic with rational numbers, without blocks, at a length per symbol close to the entropy.
- [Variations on a theme by Huffman](https://doi.org/10.1109/TIT.1978.1055959) - Robert G. Gallager, 1978, article, IEEE Transactions on Information Theory. Bounds the redundancy of the Huffman code by p_1 + 0.086, where p_1 is the probability of the most likely letter.
- [Arithmetic coding](https://doi.org/10.1147/rd.232.0149) - Jorma J. Rissanen and Glen G. Langdon, 1979, article, IBM Journal of Research and Development. Gives a general form of arithmetic coding that has many known lossless codes as special cases, with an analysis of the decoding.
- [Arithmetic coding for data compression](https://doi.org/10.1145/214762.214771) - Ian H. Witten, Radford M. Neal and others, 1987, article, Communications of the ACM. Presents arithmetic coding as a method that separates the model of the text from the encoder, and compares it with Huffman coding.
- [Arithmetic coding revisited](https://doi.org/10.1145/290159.290162) - Alistair Moffat, Radford M. Neal and others, 1998, article, ACM Transactions on Information Systems. Describes an implementation of arithmetic coding with several improvements over the widely used coder of Witten, Neal and Cleary.
- [Fifty years of Shannon theory](https://doi.org/10.1109/18.720531) - Sergio Verdú, 1998, article, IEEE Transactions on Information Theory. A survey of the theorems of information theory from 1948 to 1998, with the history of source codes and channel codes.
- **A device for quantizing, grouping, and coding amplitude-modulated pulses** - Leon G. Kraft, 1949, thesis, Massachusetts Institute of Technology. Master's thesis. Proves that a prefix code with word lengths l_1, ..., l_n over an alphabet of r letters exists exactly when the sum of r to the power -l_i is at most 1.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 6. Universal coding and the Lempel-Ziv algorithms

[Read the chapter online](https://math3.tamnd.com/read/p5/universal-coding/).

Key ideas: universal code, regret of a code, Krichevsky-Trofimov estimator, Lempel-Ziv parsing.

- [The Ergodic Theory of Discrete Sample Paths](https://doi.org/10.1090/gsm/013) - Paul C. Shields, 1996, book, American Mathematical Society. A book on stationary sources from the point of view of one sequence, with entropy, return times, data compression and Bernoulli processes.
- [Elements of Information Theory](https://doi.org/10.1002/047174882X) - Thomas M. Cover and Joy A. Thomas, 2006, book, Wiley. The standard textbook of information theory, with entropy, typical sequences, data compression and channel capacity.
- [Information Theory: From Coding to Learning](https://doi.org/10.1017/9781108966351) - Yury Polyanskiy and Yihong Wu, 2025, book, Cambridge University Press. A graduate textbook that develops data compression, channel coding and rate-distortion theory with bounds for each block length, and applies information measures to statistics and learning.
- [On the notion of recurrence in discrete stochastic processes](https://doi.org/10.1090/S0002-9904-1947-08927-8) - Mark Kac, 1947, article (free), Bulletin of the American Mathematical Society. Cited for the formula for the mean return time to a set of a stationary sequence, which makes the mean return time to a state of a chain the reciprocal of its stationary probability.
- [Universal codeword sets and representations of the integers](https://doi.org/10.1109/TIT.1975.1055349) - Peter Elias, 1975, article, IEEE Transactions on Information Theory. Gives prefix codes for the integers whose lengths are close to the logarithm.
- [A universal algorithm for sequential data compression](https://doi.org/10.1109/TIT.1977.1055714) - Jacob Ziv and Abraham Lempel, 1977, article, IEEE Transactions on Information Theory. Introduces the compression method that points to earlier places in a window of the text.
- [Compression of individual sequences via variable-rate coding](https://doi.org/10.1109/TIT.1978.1055934) - Jacob Ziv and Abraham Lempel, 1978, article, IEEE Transactions on Information Theory. Introduces the parsing of a sequence into new phrases and the compression method that uses it.
- [The performance of universal encoding](https://doi.org/10.1109/TIT.1981.1056331) - R. Krichevsky and V. Trofimov, 1981, article, IEEE Transactions on Information Theory. Studies the estimator with the start value one half and the redundancy of universal codes for independent letters.
- [Universal coding, information, prediction, and estimation](https://doi.org/10.1109/TIT.1984.1056936) - Jorma Rissanen, 1984, article, IEEE Transactions on Information Theory. Proves a lower bound of half a logarithm for each parameter of a class of models.
- [A technique for high-performance data compression](https://doi.org/10.1109/MC.1984.1659158) - Terry A. Welch, 1984, article, Computer. Changes the parsing method of Ziv and Lempel so that the code contains pointers only.
- [Some asymptotic properties of the entropy of a stationary ergodic data source with applications to data compression](https://doi.org/10.1109/18.45281) - Aaron D. Wyner and Jacob Ziv, 1989, article, IEEE Transactions on Information Theory. Links the return time of a word to the entropy of the source, with convergence in probability, and uses it for data compression.
- [Entropy and data compression schemes](https://doi.org/10.1109/18.179344) - Donald S. Ornstein and Benjamin Weiss, 1993, article, IEEE Transactions on Information Theory. Reads the entropy of an ergodic source from the return times of the words in one sequence, with convergence almost everywhere.
- [The context-tree weighting method: basic properties](https://doi.org/10.1109/18.382012) - Frans M. J. Willems, Yuri M. Shtarkov and others, 1995, article, IEEE Transactions on Information Theory. Gives a code that mixes estimators with contexts of many lengths.
- [Asymptotic minimax regret for data compression, gambling, and prediction](https://doi.org/10.1109/18.825803) - Qun Xie and Andrew R. Barron, 2000, article, IEEE Transactions on Information Theory. Finds the asymptotic value of the least worst regret for independent letters.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 7. Channel capacity

[Read the chapter online](https://math3.tamnd.com/read/p5/channel-capacity/).

Key ideas: discrete memoryless channel, channel capacity, Z-channel, symmetric channel, Blahut-Arimoto algorithm, zero-error capacity, redundancy-capacity theorem.

- [Elements of Information Theory](https://doi.org/10.1002/047174882X) - Thomas M. Cover and Joy A. Thomas, 2006, book, Wiley. The standard textbook of information theory, with entropy, typical sequences, data compression and channel capacity.
- [Information Theory: Coding Theorems for Discrete Memoryless Systems](https://doi.org/10.1017/CBO9780511921889) - Imre Csiszár and János Körner, 2011, book, Cambridge University Press. The standard work on coding theorems for finite alphabets, with sharp exponents and the method of types.
- [Information Theory: From Coding to Learning](https://doi.org/10.1017/9781108966351) - Yury Polyanskiy and Yihong Wu, 2025, book, Cambridge University Press. A graduate textbook that develops data compression, channel coding and rate-distortion theory with bounds for each block length, and applies information measures to statistics and learning.
- [A mathematical theory of communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) - Claude E. Shannon, 1948, article, Bell System Technical Journal. Defines the entropy of a source and proves that its messages can be coded with a mean length close to the entropy and no shorter. Part II is in the same volume, pages 623 to 656.
- [The zero error capacity of a noisy channel](https://doi.org/10.1109/TIT.1956.1056798) - Claude E. Shannon, 1956, article, IRE Transactions on Information Theory. Defines the capacity of a channel if no error is allowed, and gives the code of five words of length 2 for the pentagon.
- [An algorithm for computing the capacity of arbitrary discrete memoryless channels](https://doi.org/10.1109/TIT.1972.1054753) - Suguru Arimoto, 1972, article, IEEE Transactions on Information Theory. Gives the algorithm for the capacity of a channel with finite alphabets.
- [Computation of channel capacity and rate-distortion functions](https://doi.org/10.1109/TIT.1972.1054855) - Richard E. Blahut, 1972, article, IEEE Transactions on Information Theory. Gives the algorithm for the capacity and a similar one for the rate distortion function.
- [On the Shannon capacity of a graph](https://doi.org/10.1109/TIT.1979.1055985) - László Lovász, 1979, article, IEEE Transactions on Information Theory. Defines the theta number of a graph, the value of a semidefinite program, and proves that it bounds the Shannon capacity; it gives the capacity of the pentagon.
- [Universal prediction](https://doi.org/10.1109/18.720534) - Neri Merhav and Meir Feder, 1998, article, IEEE Transactions on Information Theory. A survey of prediction and coding for unknown sources, with the redundancy-capacity theorem and its strong form for most sources.
- [Lean-verified lower bounds for the Shannon capacity of odd cycles](https://arxiv.org/abs/2607.29681) - Pjotr Buys, Sven Polak and others, 2026, preprint (free). Gives the lower bound 3.258805 for the Shannon capacity of the cycle of length 7, with a proof in Lean. Preprint of 31 July 2026.
- [Strengthening Recursive Constructions for Zero-Error Shannon Capacity](https://arxiv.org/abs/2608.30273) - Ravi Tandon, 2026, preprint (free). Gives the lower bound 3.25883262 for the Shannon capacity of the cycle of length 7. Preprint of 31 August 2026.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

## Courses

- [6.441 Information Theory](https://ocw.mit.edu/courses/6-441-information-theory-spring-2016/) - MIT OpenCourseWare, Yury Polyanskiy, Spring 2016, notes, problems (free). Lecture notes and problem sets on entropy, lossless compression, binary hypothesis testing, channel coding and lossy compression.
- [EE 376A Information Theory](https://web.stanford.edu/class/ee376a/material.html) - Stanford University, Tsachy Weissman, Winter Quarter 2015-16, notes (free). Combined lecture notes on entropy and mutual information, lossless compression, channel capacity, the Gaussian channel and rate distortion theory.
- [Information Theory, Pattern Recognition, and Neural Networks](https://www.inference.org.uk/itprnn_lectures/) - University of Cambridge, David MacKay, 2012, video (free). Sixteen recorded lectures with slides on entropy, data compression, the source coding theorem and noisy channel coding, which follow the free book of the lecturer.

## People

The people whose works this volume cites most, and the people chosen for it.

- [Claude E. Shannon](https://mathshistory.st-andrews.ac.uk/Biographies/Shannon/) - 1916 to 2001, Information theory and switching circuits. Founded information theory in 1948; D5 starts from his noisy channel, D3 proves his bound of 3d/2 colours for the edges of a multigraph, and D14 uses his count that most Boolean functions need large circuits. Volumes: [F1](../volumes/F1-proofs.md), [F2](../volumes/F2-logic.md), [N8](../volumes/N8-fourier-analysis.md), [N16](../volumes/N16-ergodic-theory.md), [D3](../volumes/D3-graph-theory.md), [D5](../volumes/D5-coding-theory.md), [D12](../volumes/D12-algorithms.md), [D14](../volumes/D14-computational-complexity.md) and 4 more. Cited works: 9.
- **Jacob Ziv** - Volumes: [N16](../volumes/N16-ergodic-theory.md), [P5](../volumes/P5-information-theory.md). Cited works: 3.
- **Jorma J. Rissanen** - Volumes: [P5](../volumes/P5-information-theory.md). Cited works: 3.
- **Sergio Verdú** - Volumes: [P5](../volumes/P5-information-theory.md). Cited works: 3.
- **Abraham Lempel** - Volumes: [N16](../volumes/N16-ergodic-theory.md), [P5](../volumes/P5-information-theory.md). Cited works: 2.
- **Brockway McMillan** - Volumes: [N16](../volumes/N16-ergodic-theory.md), [P5](../volumes/P5-information-theory.md). Cited works: 2.
- **Ian H. Witten** - Volumes: [P5](../volumes/P5-information-theory.md). Cited works: 2.
- **Imre Csiszár** - Volumes: [P5](../volumes/P5-information-theory.md). Cited works: 2.
- **Imre Z. Ruzsa** - Volumes: [P5](../volumes/P5-information-theory.md). Cited works: 2.
- **Jeff Kahn** - Volumes: [D4](../volumes/D4-probabilistic-method.md), [D7](../volumes/D7-extremal-combinatorics.md), [P5](../volumes/P5-information-theory.md). Cited works: 7.
- **Peter Elias** - Volumes: [D5](../volumes/D5-coding-theory.md), [D12](../volumes/D12-algorithms.md), [P5](../volumes/P5-information-theory.md). Cited works: 4.
- **Radford M. Neal** - Volumes: [P5](../volumes/P5-information-theory.md), [C5](../volumes/C5-data-analysis.md). Cited works: 3.

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [Lean-verified lower bounds for the Shannon capacity of odd cycles](https://arxiv.org/abs/2607.29681) - Pjotr Buys, Sven Polak and others, 2026, preprint (free). Gives the lower bound 3.258805 for the Shannon capacity of the cycle of length 7, with a proof in Lean. Preprint of 31 July 2026.
- [A proof of the most informative Boolean function conjecture](https://arxiv.org/abs/2609.24931) - Zijie Chen, Amin Gohari and others, 2026, preprint (free). Preprint of September 21, 2026. Claims a proof of the Courtade-Kumar conjecture with the help of a computer, and says that Lean has checked the entire proof. We know of no refereed version.
- [A proof of the asymmetric half-order noise stability conjecture on the Boolean cube](https://arxiv.org/abs/2612.22557) - Vu Khac Ky, 2026, preprint (free). Preprint of December 14, 2026. Claims two inequalities for noisy Boolean functions, and says that the Courtade-Kumar bound follows for every Boolean function. We know of no refereed version.
- [Dictators are most informative](https://arxiv.org/abs/2609.24184) - Vu Khac Ky and Tuan Tran, 2026, preprint (free). Preprint of September 21, 2026. Claims a proof of the Courtade-Kumar conjecture. We know of no refereed version.
- [The most informative bit and beyond: a proof of the Courtade-Kumar conjecture and multibit extensions](https://arxiv.org/abs/2609.26444) - Hessam Mahdavifar and Ahmad Beirami, 2026, preprint (free). Preprint of September 22, 2026. Claims a proof of the Courtade-Kumar conjecture, and studies functions with several bits. We know of no refereed version.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).
- [Sharp binary-information contraction on the discrete cube](https://github.com/openai/math/blob/main/preprints/Sharp-binary-information-contraction-on-the-discrete-cube-September-24-2026/main.pdf) - OpenAI, 2026, report (free), OpenAI. Claims a bound for the information that a binary channel keeps after noise, which would prove the Courtade-Kumar conjecture. We know of no refereed version.
- [Hellinger contraction with arbitrary Boolean output bias](https://github.com/openai/math/blob/main/preprints/Hellinger-contraction-with-arbitrary-Boolean-output-bias-September-24-2026/main.pdf) - OpenAI, 2026, report (free), OpenAI. Claims the Hellinger conjecture for Boolean functions with noise, which would also give the Courtade-Kumar bound. We know of no refereed version.
- [Strengthening Recursive Constructions for Zero-Error Shannon Capacity](https://arxiv.org/abs/2608.30273) - Ravi Tandon, 2026, preprint (free). Gives the lower bound 3.25883262 for the Shannon capacity of the cycle of length 7. Preprint of 31 August 2026.
- [On a conjecture of Marton](https://arxiv.org/abs/2311.05762) - W. T. Gowers, Ben Green and others, 2025, article (free), Annals of Mathematics. [doi](https://doi.org/10.4007/annals.2025.201.2.5). Proves the polynomial Freiman-Ruzsa conjecture in characteristic 2. The preprint appeared on 9 November 2023, and its second version thanks the Lean project that checked the proof in three weeks.
- [A constant lower bound for the union-closed sets conjecture](https://arxiv.org/abs/2211.09055) - Justin Gilmer, 2022, preprint (free). Preprint of 16 November 2022. The first constant lower bound, 0.01, by entropy.

### Recent research in the plan

Arıkan (2009) built polar codes, the first explicit codes with efficient decoding proved to reach capacity on binary symmetric memoryless channels, and they were chosen for 5G control channels in 2016. Polyanskiy, Poor and Verdú (2010) found the exact second-order rate at finite blocklength. Reed-Muller codes were shown to reach capacity on the erasure channel (Kudekar and others, 2017) and on all binary symmetric memoryless channels (Abbe and Sandon, 2023). Entropy gave short proofs in combinatorics: Gilmer's union-closed bound (2022) and the polynomial Freiman-Ruzsa theorem (2023, D8). As of December 2026 no refereed proof is known of the Courtade-Kumar conjecture on the most informative Boolean function; a preprint of OpenAI of September 2026 claims one.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/InformationTheory/KullbackLeibler` (`Basic.lean`, `ChainRule.lean`, `DataProcessing.lean`), `Mathlib/InformationTheory/Coding` (`Kraft.lean`, `KraftMcMillan.lean`), `Mathlib/Analysis/SpecialFunctions/BinaryEntropy.lean`; Shannon entropy of a general random variable and channel coding have little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
