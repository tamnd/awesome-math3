# P5 Lý thuyết thông tin

Trang này bằng tiếng Anh: [English](../../volumes/P5-information-theory.md).

[Awesome Math 3.0](../README.md) / [Xác suất và thống kê](../shelves/P-probability-and-statistics.md) / P5

Sau đại học. Trạng thái: đang viết. Độ dài: 475 trang. Đã viết 12 trong số 12 chương.

## Đọc tập này

- [Đọc trực tuyến](https://math3.tamnd.com/vi/read/p5/) - Tập sách trên trang web, theo từng chương.
- [PDF tiếng Anh](https://github.com/tamnd/math3-handbook/releases/latest/download/P5-information-theory.pdf) - Bản tiếng Anh trong một tệp PDF.
- [EPUB tiếng Anh](https://github.com/tamnd/math3-handbook/releases/latest/download/P5-information-theory.epub) - Bản tiếng Anh dưới dạng sách điện tử.

## Trước và sau

Đọc trước: [P1 Xác suất](../volumes/P1-probability.md), [N3 Giải tích thực](../volumes/N3-real-analysis.md).

Đọc tiếp: [D8 Additive Combinatorics](../volumes/D8-additive-combinatorics.md), [P19 Modern Coding Theory](../volumes/P19-modern-coding-theory.md).

## Vì sao nên đọc

Entropy measures how much a message can be compressed, and capacity measures how fast it can be sent through noise. Shannon proved in 1948 that both limits can be reached, and the proof (random codes, typical sets, Fano's inequality) is a method that statistics, combinatorics and learning theory now use. This volume is also the home of entropy for the rest of the library.

**Cột mốc.** Shannon's channel coding theorem: every rate below capacity is achievable with error probability tending to 0 (by random coding and joint typicality), and no rate above it is (by Fano's inequality), with the source-channel separation theorem as a corollary.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Elements of Information Theory](https://doi.org/10.1002/047174882X) - Thomas M. Cover và Joy A. Thomas, 2006, sách, Wiley. The standard textbook of information theory, with entropy, typical sequences, data compression and channel capacity.
- [Information Theory: From Coding to Learning](https://doi.org/10.1017/9781108966351) - Yury Polyanskiy và Yihong Wu, 2025, sách, Cambridge University Press. A graduate textbook that develops data compression, channel coding and rate-distortion theory with bounds for each block length, and applies information measures to statistics and learning.
- [Information Theory: Coding Theorems for Discrete Memoryless Systems](https://doi.org/10.1017/CBO9780511921889) - Imre Csiszár và János Körner, 2011, sách, Cambridge University Press. The standard work on coding theorems for finite alphabets, with sharp exponents and the method of types.
- [The Ergodic Theory of Discrete Sample Paths](https://doi.org/10.1090/gsm/013) - Paul C. Shields, 1996, sách, American Mathematical Society. A book on stationary sources from the point of view of one sequence, with entropy, return times, data compression and Bernoulli processes.

## Các chương

### Chương 1. Entropy và quy tắc dây chuyền

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/p5/entropy-chain-rule/).

Khái niệm chính: entropy Shannon, bit thông tin, bất đẳng thức Gibbs, entropy đồng thời, entropy có điều kiện của biến ngẫu nhiên, quy tắc dây chuyền cho entropy, quy tắc nhóm cho entropy.

- [Elements of Information Theory](https://doi.org/10.1002/047174882X) - Thomas M. Cover và Joy A. Thomas, 2006, sách, Wiley. The standard textbook of information theory, with entropy, typical sequences, data compression and channel capacity.
- [Information Theory: From Coding to Learning](https://doi.org/10.1017/9781108966351) - Yury Polyanskiy và Yihong Wu, 2025, sách, Cambridge University Press. A graduate textbook that develops data compression, channel coding and rate-distortion theory with bounds for each block length, and applies information measures to statistics and learning.
- [The efficient construction of an unbiased random sequence](https://doi.org/10.1214/aoms/1177692552) - Peter Elias, 1972, bài báo (miễn phí), Annals of Mathematical Statistics. Turns blocks of independent tosses of a biased coin into an unbiased random sequence.
- [Transmission of information](https://doi.org/10.1002/j.1538-7305.1928.tb01236.x) - R. V. L. Hartley, 1928, bài báo, Bell System Technical Journal. Measures the information of a message by a logarithm of the number of possible messages. Shannon names this paper as a basis of his theory.
- [A mathematical theory of communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) - Claude E. Shannon, 1948, bài báo, Bell System Technical Journal. Defines the entropy of a source and proves that its messages can be coded with a mean length close to the entropy and no shorter. Part II is in the same volume, pages 623 to 656.
- **Various techniques used in connection with random digits** - John von Neumann, 1951, chương sách, Monte Carlo Method. The middle-square generator, the rejection method, and the remark that arithmetic methods of producing random digits are a state of sin.
- [On the concept of entropy of a finite probabilistic scheme](https://zbmath.org/3118807) - D. K. Faddeev, 1956, bài báo, Uspekhi Matematicheskikh Nauk. In Russian. Characterizes the entropy of finite laws by a short list of conditions.
- [The complexity of nonuniform random number generation](https://zbmath.org/3614066) - Donald E. Knuth và Andrew C. Yao, 1976, chương sách, Algorithms and Complexity: New Directions and Recent Results. Studies trees of fair coin flips that produce a given law, and the least mean number of flips. The book has the papers of a symposium at Carnegie Mellon University in April 1976.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 2. Entropy tương đối, thông tin tương hỗ và xử lý dữ liệu

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/p5/divergence-information/).

Khái niệm chính: độ phân kỳ của hai phân phối, bất đẳng thức tổng lôgarit, thông tin tương hỗ, thông tin tương hỗ có điều kiện, bộ ba Markov của các biến ngẫu nhiên, bất đẳng thức xử lý dữ liệu, bất đẳng thức xử lý dữ liệu mạnh, bổ đề Stein cho kiểm định và 2 khái niệm khác.

- [Elements of Information Theory](https://doi.org/10.1002/047174882X) - Thomas M. Cover và Joy A. Thomas, 2006, sách, Wiley. The standard textbook of information theory, with entropy, typical sequences, data compression and channel capacity.
- [Information Theory: Coding Theorems for Discrete Memoryless Systems](https://doi.org/10.1017/CBO9780511921889) - Imre Csiszár và János Körner, 2011, sách, Cambridge University Press. The standard work on coding theorems for finite alphabets, with sharp exponents and the method of types.
- [Information Theory: From Coding to Learning](https://doi.org/10.1017/9781108966351) - Yury Polyanskiy và Yihong Wu, 2025, sách, Cambridge University Press. A graduate textbook that develops data compression, channel coding and rate-distortion theory with bounds for each block length, and applies information measures to statistics and learning.
- [On information and sufficiency](https://doi.org/10.1214/aoms/1177729694) - S. Kullback và R. A. Leibler, 1951, bài báo (miễn phí), The Annals of Mathematical Statistics. The paper that studies the mean information for discrimination, now the Kullback-Leibler divergence.
- [A measure of asymptotic efficiency for tests of a hypothesis based on the sum of observations](https://doi.org/10.1214/aoms/1177729330) - Herman Chernoff, 1952, bài báo (miễn phí), Annals of Mathematical Statistics. Bounds the tails of a sum of independent variables with the moment generating function, and finds their exact exponential rate.
- [I-divergence geometry of probability distributions and minimization problems](https://doi.org/10.1214/aop/1176996454) - Imre Csiszár, 1975, bài báo (miễn phí), The Annals of Probability. Studies the law nearest to a given law in a convex set of laws, with the inequality for three laws.
- [Spreading of sets in product spaces and hypercontraction of the Markov operator](https://doi.org/10.1214/aop/1176995937) - Rudolf Ahlswede và Peter Gács, 1976, bài báo (miễn phí), The Annals of Probability. An early study of the factor by which a channel contracts the divergence, and of its link with hypercontraction.
- [Information theory and statistical mechanics](https://doi.org/10.1103/PhysRev.106.620) - Edwin T. Jaynes, 1957, bài báo, Physical Review. Proposes to choose, among the distributions with given means, the one of largest entropy, and derives the Gibbs distributions of statistical mechanics in this way.
- [Signal propagation and noisy circuits](https://doi.org/10.1109/18.796377) - William S. Evans và Leonard J. Schulman, 1999, bài báo, IEEE Transactions on Information Theory. Bounds the information that passes through a network of noisy parts, and applies this to circuits with noise.
- [Which Boolean functions maximize mutual information on noisy inputs?](https://doi.org/10.1109/TIT.2014.2326877) - Thomas A. Courtade và Gowtham R. Kumar, 2014, bài báo, IEEE Transactions on Information Theory. States the conjecture that one coordinate keeps the most information among all Boolean functions of fair bits seen with noise.
- [A proof of the most informative Boolean function conjecture](https://arxiv.org/abs/2609.24931) - Zijie Chen, Amin Gohari và cs., 2026, bản thảo (miễn phí). Preprint of September 21, 2026. Claims a proof of the Courtade-Kumar conjecture with the help of a computer, and says that Lean has checked the entire proof. We know of no refereed version.
- [A proof of the asymmetric half-order noise stability conjecture on the Boolean cube](https://arxiv.org/abs/2612.22557) - Vu Khac Ky, 2026, bản thảo (miễn phí). Preprint of December 14, 2026. Claims two inequalities for noisy Boolean functions, and says that the Courtade-Kumar bound follows for every Boolean function. We know of no refereed version.
- [Dictators are most informative](https://arxiv.org/abs/2609.24184) - Vu Khac Ky và Tuan Tran, 2026, bản thảo (miễn phí). Preprint of September 21, 2026. Claims a proof of the Courtade-Kumar conjecture. We know of no refereed version.
- [The most informative bit and beyond: a proof of the Courtade-Kumar conjecture and multibit extensions](https://arxiv.org/abs/2609.26444) - Hessam Mahdavifar và Ahmad Beirami, 2026, bản thảo (miễn phí). Preprint of September 22, 2026. Claims a proof of the Courtade-Kumar conjecture, and studies functions with several bits. We know of no refereed version.
- [Sharp binary-information contraction on the discrete cube](https://github.com/openai/math/blob/main/preprints/Sharp-binary-information-contraction-on-the-discrete-cube-September-24-2026/main.pdf) - OpenAI, 2026, báo cáo (miễn phí), OpenAI. Claims a bound for the information that a binary channel keeps after noise, which would prove the Courtade-Kumar conjecture. We know of no refereed version.
- [Hellinger contraction with arbitrary Boolean output bias](https://github.com/openai/math/blob/main/preprints/Hellinger-contraction-with-arbitrary-Boolean-output-bias-September-24-2026/main.pdf) - OpenAI, 2026, báo cáo (miễn phí), OpenAI. Claims the Hellinger conjecture for Boolean functions with noise, which would also give the Courtade-Kumar bound. We know of no refereed version.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 3. Các bất đẳng thức thông tin: Han, Shearer và entropy trong tổ hợp

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/p5/entropy-inequalities/).

Khái niệm chính: tính dưới môđun của entropy, bất đẳng thức Han, bất đẳng thức Shearer, phủ cạnh phân số, cận Kahn cho tập độc lập, định lý Brègman, khoảng cách Ruzsa theo entropy, bất đẳng thức không thuộc kiểu Shannon.

- [Elements of Information Theory](https://doi.org/10.1002/047174882X) - Thomas M. Cover và Joy A. Thomas, 2006, sách, Wiley. The standard textbook of information theory, with entropy, typical sequences, data compression and channel capacity.
- **The Probabilistic Method** - Noga Alon và Joel H. Spencer, 2016, sách, Wiley. The standard book on the probabilistic method in combinatorics, from linearity of expectation and the large cut to the deletion method and the local lemma.
- [Information Theory: From Coding to Learning](https://doi.org/10.1017/9781108966351) - Yury Polyanskiy và Yihong Wu, 2025, sách, Cambridge University Press. A graduate textbook that develops data compression, channel coding and rate-distortion theory with bounds for each block length, and applies information measures to statistics and learning.
- [An inequality related to the isoperimetric inequality](https://doi.org/10.1090/s0002-9904-1949-09320-5) - Lynn H. Loomis và Hassler Whitney, 1949, bài báo (miễn phí), Bulletin of the American Mathematical Society. Bounds the volume of a set by the areas of its projections on the coordinate planes. Two pages.
- [On a conjecture of Marton](https://arxiv.org/abs/2311.05762) - W. T. Gowers, Ben Green và cs., 2025, bài báo (miễn phí), Annals of Mathematics. [doi](https://doi.org/10.4007/annals.2025.201.2.5). Proves the polynomial Freiman-Ruzsa conjecture in characteristic 2. The preprint appeared on 9 November 2023, and its second version thanks the Lean project that checked the proof in three weeks.
- [Nonnegative entropy measures of multivariate symmetric correlations](https://doi.org/10.1016/S0019-9958(78)90275-9) - Te Sun Han, 1978, bài báo, Information and Control. The inequalities for averages of entropies over all subsets of one size.
- [Some intersection theorems for ordered sets and graphs](https://doi.org/10.1016/0097-3165(86)90019-1) - Fan R. K. Chung, Ronald L. Graham và cs., 1986, bài báo, Journal of Combinatorial Theory, Series A. The first paper with Shearer's inequality, and the bound for families of graphs whose intersections contain a triangle.
- [An entropy proof of Bregman's theorem](https://doi.org/10.1006/jcta.1996.2727) - Jaikumar Radhakrishnan, 1997, bài báo, Journal of Combinatorial Theory, Series A. The proof with a random order of the rows.
- [On the number of copies of one hypergraph in another](https://doi.org/10.1007/BF02780332) - Ehud Friedgut và Jeff Kahn, 1998, bài báo, Israel Journal of Mathematics. The largest number of copies up to a constant factor, with the fractional cover number as the exponent.
- [On characterization of entropy function via information inequalities](https://doi.org/10.1109/18.681320) - Zhen Zhang và Raymond W. Yeung, 1998, bài báo, IEEE Transactions on Information Theory. The first inequality for four variables that does not follow from Shannon's inequalities.
- [An entropy approach to the hard-core model on bipartite graphs](https://doi.org/10.1017/S0963548301004631) - Jeff Kahn, 2001, bài báo, Combinatorics, Probability and Computing. The bound for the number of independent sets of a regular bipartite graph.
- [Sumsets and entropy](https://doi.org/10.1002/rsa.20248) - Imre Z. Ruzsa, 2009, bài báo, Random Structures & Algorithms. Compares inequalities for sizes of sumsets with inequalities for entropies of sums.
- [A superadditivity and submultiplicativity property for cardinalities of sumsets](https://doi.org/10.1007/s00493-010-2413-6) - Katalin Gyarmati, Máté Matolcsi và cs., 2010, bài báo, Combinatorica. Bounds for the size of a sum of several sets by the sizes of sums with fewer terms.
- [Sumset and inverse sumset theory for Shannon entropy](https://doi.org/10.1017/S0963548309990642) - Terence Tao, 2010, bài báo, Combinatorics, Probability and Computing. Sumset estimates for entropy in place of the logarithm of the size.
- [The number of independent sets in a regular graph](https://doi.org/10.1017/S0963548309990538) - Yufei Zhao, 2010, bài báo, Combinatorics, Probability and Computing. The bound of Kahn for all regular graphs, by a bipartite double cover. Preprint arXiv:0909.3354.
- [Non-Shannon information inequalities in four random variables](https://arxiv.org/abs/1104.3602) - Randall Dougherty, Chris Freiling và cs., 2011, bản thảo (miễn phí). Lists many inequalities for four variables that do not follow from Shannon's inequalities, and proves that of Zhang and Yeung.
- [Three tutorial lectures on entropy and counting](https://arxiv.org/abs/1406.7872) - David Galvin, 2014, bản thảo (miễn phí). Shearer's inequality, the bounds of Friedgut and Kahn, Kahn and Brègman, with full proofs.
- [A constant lower bound for the union-closed sets conjecture](https://arxiv.org/abs/2211.09055) - Justin Gilmer, 2022, bản thảo (miễn phí). Preprint of 16 November 2022. The first constant lower bound, 0.01, by entropy.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 4. Tính chất phân hoạch đều tiệm cận

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/p5/equipartition/).

Khái niệm chính: tính chất phân hoạch đều tiệm cận, phương sai thông tin, tập điển hình, lớp kiểu của một từ, tốc độ entropy, nguồn ergodic.

- [The Ergodic Theory of Discrete Sample Paths](https://doi.org/10.1090/gsm/013) - Paul C. Shields, 1996, sách, American Mathematical Society. A book on stationary sources from the point of view of one sequence, with entropy, return times, data compression and Bernoulli processes.
- [Elements of Information Theory](https://doi.org/10.1002/047174882X) - Thomas M. Cover và Joy A. Thomas, 2006, sách, Wiley. The standard textbook of information theory, with entropy, typical sequences, data compression and channel capacity.
- [Information Theory: Coding Theorems for Discrete Memoryless Systems](https://doi.org/10.1017/CBO9780511921889) - Imre Csiszár và János Körner, 2011, sách, Cambridge University Press. The standard work on coding theorems for finite alphabets, with sharp exponents and the method of types.
- [The basic theorems of information theory](https://doi.org/10.1214/aoms/1177729028) - Brockway McMillan, 1953, bài báo (miễn phí), The Annals of Mathematical Statistics. Gives the theorems of Shannon in the language of probability, and proves the convergence in mean of the information per symbol.
- [The individual ergodic theorem of information theory](https://doi.org/10.1214/aoms/1177706899) - Leo Breiman, 1957, bài báo (miễn phí), The Annals of Mathematical Statistics. Proves that the information per symbol converges almost everywhere for an ergodic source with a finite alphabet. A correction is in volume 31 (1960), pages 809 to 810.
- [Approximations for the entropy for functions of Markov chains](https://doi.org/10.1214/aoms/1177704462) - John J. Birch, 1962, bài báo (miễn phí), The Annals of Mathematical Statistics. Bounds the entropy rate of a function of a finite Markov chain from both sides, and shows that the bounds meet at an exponential speed if all transition probabilities are positive.
- [Optimal Lossless Data Compression: Non-Asymptotics and Asymptotics](https://doi.org/10.1109/tit.2013.2291007) - Ioannis Kontoyiannis và Sergio Verdú, 2014, bài báo (miễn phí), IEEE Transactions on Information Theory. Studies the best lossless codes for a given length, with a correction of the order of the square root of the length, and proves again an approximation of Strassen.
- [A mathematical theory of communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) - Claude E. Shannon, 1948, bài báo, Bell System Technical Journal. Defines the entropy of a source and proves that its messages can be coded with a mean length close to the entropy and no shorter. Part II is in the same volume, pages 623 to 656.
- [Prediction and entropy of printed English](https://doi.org/10.1002/j.1538-7305.1951.tb01366.x) - Claude E. Shannon, 1951, bài báo, Bell System Technical Journal. Estimates the entropy of one letter of English text from tables of the frequencies of letters, short blocks and words and from people who guess the next letter, and finds a value of the order of one bit for long contexts.
- [Channel coding rate in the finite blocklength regime](https://doi.org/10.1109/tit.2010.2043769) - Yury Polyanskiy, H. Vincent Poor và cs., 2010, bài báo, IEEE Transactions on Information Theory. Studies the best rate of a channel code for a given length and error, with bounds for each length and a second term of the order of the square root of the length.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 5. Mã hóa nguồn không mất mát: bất đẳng thức Kraft, mã Huffman và mã số học

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/p5/source-coding/).

Khái niệm chính: mã giải mã được duy nhất, phép thử Sardinas-Patterson, bất đẳng thức McMillan, mã Shannon, mã Shannon-Fano-Elias, mã số học.

- [Elements of Information Theory](https://doi.org/10.1002/047174882X) - Thomas M. Cover và Joy A. Thomas, 2006, sách, Wiley. The standard textbook of information theory, with entropy, typical sequences, data compression and channel capacity.
- [Information Theory: From Coding to Learning](https://doi.org/10.1017/9781108966351) - Yury Polyanskiy và Yihong Wu, 2025, sách, Cambridge University Press. A graduate textbook that develops data compression, channel coding and rate-distortion theory with bounds for each block length, and applies information measures to statistics and learning.
- [A mathematical theory of communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) - Claude E. Shannon, 1948, bài báo, Bell System Technical Journal. Defines the entropy of a source and proves that its messages can be coded with a mean length close to the entropy and no shorter. Part II is in the same volume, pages 623 to 656.
- [A method for the construction of minimum-redundancy codes](https://doi.org/10.1109/JRPROC.1952.273898) - David A. Huffman, 1952, bài báo, Proceedings of the IRE. Builds a prefix code of least mean length by merging the two least probable messages again and again, and proves that the code is optimal.
- **A necessary and sufficient condition for the unique decomposition of coded messages** - August A. Sardinas và George W. Patterson, 1953, bài báo hội nghị, Convention Record of the I.R.E., 1953 National Convention, Part 8: Information Theory. Gives the test with rests that decides if a finite code is uniquely decodable.
- [Two inequalities implied by unique decipherability](https://doi.org/10.1109/TIT.1956.1056818) - Brockway McMillan, 1956, bài báo, IRE Transactions on Information Theory. Proves the inequality of Kraft for all uniquely decodable codes, not only for prefix codes.
- [Generalized Kraft inequality and arithmetic coding](https://doi.org/10.1147/rd.203.0198) - Jorma J. Rissanen, 1976, bài báo, IBM Journal of Research and Development. Encodes and decodes strings by arithmetic with rational numbers, without blocks, at a length per symbol close to the entropy.
- [Variations on a theme by Huffman](https://doi.org/10.1109/TIT.1978.1055959) - Robert G. Gallager, 1978, bài báo, IEEE Transactions on Information Theory. Bounds the redundancy of the Huffman code by p_1 + 0.086, where p_1 is the probability of the most likely letter.
- [Arithmetic coding](https://doi.org/10.1147/rd.232.0149) - Jorma J. Rissanen và Glen G. Langdon, 1979, bài báo, IBM Journal of Research and Development. Gives a general form of arithmetic coding that has many known lossless codes as special cases, with an analysis of the decoding.
- [Arithmetic coding for data compression](https://doi.org/10.1145/214762.214771) - Ian H. Witten, Radford M. Neal và cs., 1987, bài báo, Communications of the ACM. Presents arithmetic coding as a method that separates the model of the text from the encoder, and compares it with Huffman coding.
- [Arithmetic coding revisited](https://doi.org/10.1145/290159.290162) - Alistair Moffat, Radford M. Neal và cs., 1998, bài báo, ACM Transactions on Information Systems. Describes an implementation of arithmetic coding with several improvements over the widely used coder of Witten, Neal and Cleary.
- [Fifty years of Shannon theory](https://doi.org/10.1109/18.720531) - Sergio Verdú, 1998, bài báo, IEEE Transactions on Information Theory. A survey of the theorems of information theory from 1948 to 1998, with the history of source codes and channel codes.
- **A device for quantizing, grouping, and coding amplitude-modulated pulses** - Leon G. Kraft, 1949, luận án, Massachusetts Institute of Technology. Master's thesis. Proves that a prefix code with word lengths l_1, ..., l_n over an alphabet of r letters exists exactly when the sum of r to the power -l_i is at most 1.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 6. Mã hóa phổ dụng và các thuật toán Lempel-Ziv

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/p5/universal-coding/).

Khái niệm chính: mã phổ dụng, độ hối tiếc của một mã, ước lượng Krichevsky-Trofimov, phép tách Lempel-Ziv.

- [The Ergodic Theory of Discrete Sample Paths](https://doi.org/10.1090/gsm/013) - Paul C. Shields, 1996, sách, American Mathematical Society. A book on stationary sources from the point of view of one sequence, with entropy, return times, data compression and Bernoulli processes.
- [Elements of Information Theory](https://doi.org/10.1002/047174882X) - Thomas M. Cover và Joy A. Thomas, 2006, sách, Wiley. The standard textbook of information theory, with entropy, typical sequences, data compression and channel capacity.
- [Information Theory: From Coding to Learning](https://doi.org/10.1017/9781108966351) - Yury Polyanskiy và Yihong Wu, 2025, sách, Cambridge University Press. A graduate textbook that develops data compression, channel coding and rate-distortion theory with bounds for each block length, and applies information measures to statistics and learning.
- [On the notion of recurrence in discrete stochastic processes](https://doi.org/10.1090/S0002-9904-1947-08927-8) - Mark Kac, 1947, bài báo (miễn phí), Bulletin of the American Mathematical Society. Cited for the formula for the mean return time to a set of a stationary sequence, which makes the mean return time to a state of a chain the reciprocal of its stationary probability.
- [Universal codeword sets and representations of the integers](https://doi.org/10.1109/TIT.1975.1055349) - Peter Elias, 1975, bài báo, IEEE Transactions on Information Theory. Gives prefix codes for the integers whose lengths are close to the logarithm.
- [A universal algorithm for sequential data compression](https://doi.org/10.1109/TIT.1977.1055714) - Jacob Ziv và Abraham Lempel, 1977, bài báo, IEEE Transactions on Information Theory. Introduces the compression method that points to earlier places in a window of the text.
- [Compression of individual sequences via variable-rate coding](https://doi.org/10.1109/TIT.1978.1055934) - Jacob Ziv và Abraham Lempel, 1978, bài báo, IEEE Transactions on Information Theory. Introduces the parsing of a sequence into new phrases and the compression method that uses it.
- [The performance of universal encoding](https://doi.org/10.1109/TIT.1981.1056331) - R. Krichevsky và V. Trofimov, 1981, bài báo, IEEE Transactions on Information Theory. Studies the estimator with the start value one half and the redundancy of universal codes for independent letters.
- [Universal coding, information, prediction, and estimation](https://doi.org/10.1109/TIT.1984.1056936) - Jorma Rissanen, 1984, bài báo, IEEE Transactions on Information Theory. Proves a lower bound of half a logarithm for each parameter of a class of models.
- [A technique for high-performance data compression](https://doi.org/10.1109/MC.1984.1659158) - Terry A. Welch, 1984, bài báo, Computer. Changes the parsing method of Ziv and Lempel so that the code contains pointers only.
- [Some asymptotic properties of the entropy of a stationary ergodic data source with applications to data compression](https://doi.org/10.1109/18.45281) - Aaron D. Wyner và Jacob Ziv, 1989, bài báo, IEEE Transactions on Information Theory. Links the return time of a word to the entropy of the source, with convergence in probability, and uses it for data compression.
- [Entropy and data compression schemes](https://doi.org/10.1109/18.179344) - Donald S. Ornstein và Benjamin Weiss, 1993, bài báo, IEEE Transactions on Information Theory. Reads the entropy of an ergodic source from the return times of the words in one sequence, with convergence almost everywhere.
- [The context-tree weighting method: basic properties](https://doi.org/10.1109/18.382012) - Frans M. J. Willems, Yuri M. Shtarkov và cs., 1995, bài báo, IEEE Transactions on Information Theory. Gives a code that mixes estimators with contexts of many lengths.
- [Asymptotic minimax regret for data compression, gambling, and prediction](https://doi.org/10.1109/18.825803) - Qun Xie và Andrew R. Barron, 2000, bài báo, IEEE Transactions on Information Theory. Finds the asymptotic value of the least worst regret for independent letters.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 7. Dung lượng của kênh

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/p5/channel-capacity/).

Khái niệm chính: kênh rời rạc không nhớ, dung lượng của kênh, kênh Z, kênh đối xứng, thuật toán Blahut-Arimoto, dung lượng không sai số, định lý độ dư thừa và dung lượng.

- [Elements of Information Theory](https://doi.org/10.1002/047174882X) - Thomas M. Cover và Joy A. Thomas, 2006, sách, Wiley. The standard textbook of information theory, with entropy, typical sequences, data compression and channel capacity.
- [Information Theory: Coding Theorems for Discrete Memoryless Systems](https://doi.org/10.1017/CBO9780511921889) - Imre Csiszár và János Körner, 2011, sách, Cambridge University Press. The standard work on coding theorems for finite alphabets, with sharp exponents and the method of types.
- [Information Theory: From Coding to Learning](https://doi.org/10.1017/9781108966351) - Yury Polyanskiy và Yihong Wu, 2025, sách, Cambridge University Press. A graduate textbook that develops data compression, channel coding and rate-distortion theory with bounds for each block length, and applies information measures to statistics and learning.
- [A mathematical theory of communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) - Claude E. Shannon, 1948, bài báo, Bell System Technical Journal. Defines the entropy of a source and proves that its messages can be coded with a mean length close to the entropy and no shorter. Part II is in the same volume, pages 623 to 656.
- [The zero error capacity of a noisy channel](https://doi.org/10.1109/TIT.1956.1056798) - Claude E. Shannon, 1956, bài báo, IRE Transactions on Information Theory. Defines the capacity of a channel if no error is allowed, and gives the code of five words of length 2 for the pentagon.
- [An algorithm for computing the capacity of arbitrary discrete memoryless channels](https://doi.org/10.1109/TIT.1972.1054753) - Suguru Arimoto, 1972, bài báo, IEEE Transactions on Information Theory. Gives the algorithm for the capacity of a channel with finite alphabets.
- [Computation of channel capacity and rate-distortion functions](https://doi.org/10.1109/TIT.1972.1054855) - Richard E. Blahut, 1972, bài báo, IEEE Transactions on Information Theory. Gives the algorithm for the capacity and a similar one for the rate distortion function.
- [On the Shannon capacity of a graph](https://doi.org/10.1109/TIT.1979.1055985) - László Lovász, 1979, bài báo, IEEE Transactions on Information Theory. Defines the theta number of a graph, the value of a semidefinite program, and proves that it bounds the Shannon capacity; it gives the capacity of the pentagon.
- [Universal prediction](https://doi.org/10.1109/18.720534) - Neri Merhav và Meir Feder, 1998, bài báo, IEEE Transactions on Information Theory. A survey of prediction and coding for unknown sources, with the redundancy-capacity theorem and its strong form for most sources.
- [Lean-verified lower bounds for the Shannon capacity of odd cycles](https://arxiv.org/abs/2607.29681) - Pjotr Buys, Sven Polak và cs., 2026, bản thảo (miễn phí). Gives the lower bound 3.258805 for the Shannon capacity of the cycle of length 7, with a proof in Lean. Preprint of 31 July 2026.
- [Strengthening Recursive Constructions for Zero-Error Shannon Capacity](https://arxiv.org/abs/2608.30273) - Ravi Tandon, 2026, bản thảo (miễn phí). Gives the lower bound 3.25883262 for the Shannon capacity of the cycle of length 7. Preprint of 31 August 2026.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 8. Bất đẳng thức Fano và phần đảo

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/p5/fano-converse/).

Khái niệm chính: bất đẳng thức Fano, mã cho kênh, sai số lớn nhất của một mã, tốc độ đạt được, phần đảo yếu, mã có phản hồi, phần đảo mạnh, phương pháp Fano.

- [Elements of Information Theory](https://doi.org/10.1002/047174882X) - Thomas M. Cover và Joy A. Thomas, 2006, sách, Wiley. The standard textbook of information theory, with entropy, typical sequences, data compression and channel capacity.
- [Information Theory: Coding Theorems for Discrete Memoryless Systems](https://doi.org/10.1017/CBO9780511921889) - Imre Csiszár và János Körner, 2011, sách, Cambridge University Press. The standard work on coding theorems for finite alphabets, with sharp exponents and the method of types.
- [Information Theory: From Coding to Learning](https://doi.org/10.1017/9781108966351) - Yury Polyanskiy và Yihong Wu, 2025, sách, Cambridge University Press. A graduate textbook that develops data compression, channel coding and rate-distortion theory with bounds for each block length, and applies information measures to statistics and learning.
- [The coding of messages subject to chance errors](https://doi.org/10.1215/ijm/1255380682) - Jacob Wolfowitz, 1957, bài báo (miễn phí), Illinois Journal of Mathematics. Proves the strong converse of the channel coding theorem, by which the error of long codes above capacity tends to 1.
- [Information-theoretic determination of minimax rates of convergence](https://doi.org/10.1214/aos/1017939142) - Yuhong Yang và Andrew Barron, 1999, bài báo (miễn phí), Annals of Statistics. Finds minimax rates for the estimation of densities from the metric entropy of the class, with lower bounds by Fano's inequality.
- [Fano inequality](https://doi.org/10.4249/scholarpedia.6648) - Robert M. Fano, 2008, bài báo (miễn phí), Scholarpedia. A short article of Fano on his inequality, with its proof and its first appearance in the lecture notes of 1953.
- [The zero error capacity of a noisy channel](https://doi.org/10.1109/TIT.1956.1056798) - Claude E. Shannon, 1956, bài báo, IRE Transactions on Information Theory. Defines the capacity of a channel if no error is allowed, and gives the code of five words of length 2 for the pentagon.
- [On the converse to the coding theorem for discrete memoryless channels](https://doi.org/10.1109/TIT.1973.1055007) - Suguru Arimoto, 1973, bài báo, IEEE Transactions on Information Theory. Gives an exponential bound for the chance of success of codes with a rate above capacity.
- [Assouad, Fano, and Le Cam](https://doi.org/10.1007/978-1-4612-1880-7_29) - Bin Yu, 1997, chương sách, Festschrift for Lucien Le Cam: Research Papers in Probability and Statistics. Three methods for lower bounds in statistics, one of them by Fano's inequality.
- [Fifty years of Shannon theory](https://doi.org/10.1109/18.720531) - Sergio Verdú, 1998, bài báo, IEEE Transactions on Information Theory. A survey of the theorems of information theory from 1948 to 1998, with the history of source codes and channel codes.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 9. Định lý mã hóa kênh của Shannon và sự tách mã nguồn và mã kênh

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/p5/channel-coding/).

Khái niệm chính: các dãy điển hình đồng thời, mã hóa ngẫu nhiên, phép loại bỏ từ mã xấu, mật độ thông tin, độ phân tán của kênh, số mũ của mã hóa ngẫu nhiên, sự phân cực kênh, sự tách mã nguồn và mã kênh.

- [Elements of Information Theory](https://doi.org/10.1002/047174882X) - Thomas M. Cover và Joy A. Thomas, 2006, sách, Wiley. The standard textbook of information theory, with entropy, typical sequences, data compression and channel capacity.
- [Information Theory: From Coding to Learning](https://doi.org/10.1017/9781108966351) - Yury Polyanskiy và Yihong Wu, 2025, sách, Cambridge University Press. A graduate textbook that develops data compression, channel coding and rate-distortion theory with bounds for each block length, and applies information measures to statistics and learning.
- [Distance distribution of binary codes and the error probability of decoding](https://doi.org/10.1109/tit.2005.858977) - Alexander Barg và Andrew McGregor, 2005, bài báo (miễn phí), IEEE Transactions on Information Theory. Finds the exact error exponent of the binary symmetric channel in a range of rates below the critical rate, for the noise from 0.046 up to one half.
- [Channel polarization: A method for constructing capacity-achieving codes for symmetric binary-input memoryless channels](https://doi.org/10.1109/tit.2009.2021379) - Erdal Arıkan, 2009, bài báo (miễn phí), IEEE Transactions on Information Theory. Introduces polar codes and proves that they achieve the symmetric capacity of every binary-input discrete memoryless channel, with encoding and decoding in O(N log N) steps.
- [On the rate of channel polarization](https://doi.org/10.1109/isit.2009.5205856) - Erdal Arıkan và Emre Telatar, 2009, bài báo (miễn phí), 2009 IEEE International Symposium on Information Theory. Shows that the block error of a polar code of length N below capacity is smaller than 2^(-N^b) for each b below one half and N large.
- [Information spectrum approach to second-order coding rate in channel coding](https://doi.org/10.1109/tit.2009.2030478) - Masahito Hayashi, 2009, bài báo (miễn phí), IEEE Transactions on Information Theory. Gives the term of the order of the square root of the length, with Strassen's result for finite alphabets, and extends it to channels with a cost and to Gaussian noise.
- [A proof that Reed-Muller codes achieve Shannon capacity on symmetric channels](https://doi.org/10.1109/focs57990.2023.00020) - Emmanuel Abbe và Colin Sandon, 2023, bài báo (miễn phí), 2023 IEEE 64th Annual Symposium on Foundations of Computer Science (FOCS). Proves that Reed-Muller codes reach the capacity of symmetric channels with binary input, with a small block error.
- [A mathematical theory of communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) - Claude E. Shannon, 1948, bài báo, Bell System Technical Journal. Defines the entropy of a source and proves that its messages can be coded with a mean length close to the entropy and no shorter. Part II is in the same volume, pages 623 to 656.
- [A new basic theorem of information theory](https://doi.org/10.1109/tit.1954.1057459) - A. Feinstein, 1954, bài báo, Transactions of the IRE Professional Group on Information Theory. The source of the greedy choice of codewords, one after the other, with a small error for each word.
- [Certain results in coding theory for noisy channels](https://doi.org/10.1016/s0019-9958(57)90039-6) - Claude E. Shannon, 1957, bài báo, Information and Control. Returns to the coding theorem for channels with noise, with a bound for the average error of a random code in terms of the information density.
- [A simple derivation of the coding theorem and some applications](https://doi.org/10.1109/tit.1965.1053730) - Robert G. Gallager, 1965, bài báo, IEEE Transactions on Information Theory. The bound for the mean error of a random code with a free parameter between 0 and 1, and the random coding exponent.
- [Lower bounds to error probability for coding on discrete memoryless channels](https://doi.org/10.1016/s0019-9958(67)90052-6) - Claude E. Shannon, Robert G. Gallager và cs., 1967, bài báo, Information and Control. Two papers in numbers 1 and 5 of the volume. The second one has the DOI 10.1016/s0019-9958(67)91200-4.
- [Multiple access channels with arbitrarily correlated sources](https://doi.org/10.1109/tit.1980.1056273) - Thomas M. Cover, Abbas El Gamal và cs., 1980, bài báo, IEEE Transactions on Information Theory. Shows with an example that for two senders with dependent sources compression and protection cannot be planned apart without a loss.
- [Channel coding rate in the finite blocklength regime](https://doi.org/10.1109/tit.2010.2043769) - Yury Polyanskiy, H. Vincent Poor và cs., 2010, bài báo, IEEE Transactions on Information Theory. Studies the best rate of a channel code for a given length and error, with bounds for each length and a second term of the order of the square root of the length.
- **List decoding for noisy channels** - Peter Elias, 1957, báo cáo (miễn phí), Research Laboratory of Electronics, Massachusetts Institute of Technology. One of the two reports that introduced list decoding, where the decoder returns a short list of codewords.
- [5G; NR; Multiplexing and channel coding (3GPP TS 38.212 version 15.2.0 Release 15)](https://www.etsi.org/deliver/etsi_ts/138200_138299/138212/15.02.00_60/ts_138212v150200p.pdf) - ETSI, 2018, báo cáo (miễn phí), ETSI. The rules for the channel codes of the mobile networks of the fifth generation. Section 5.3.1 describes the polar codes.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 10. Entropy vi phân và kênh Gauss

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/p5/gaussian-channel/).

Khái niệm chính: entropy vi phân, kênh Gauss, ràng buộc công suất, tỉ số tín hiệu trên nhiễu, bất đẳng thức công suất entropy.

- [Elements of Information Theory](https://doi.org/10.1002/047174882X) - Thomas M. Cover và Joy A. Thomas, 2006, sách, Wiley. The standard textbook of information theory, with entropy, typical sequences, data compression and channel capacity.
- [Information Theory: From Coding to Learning](https://doi.org/10.1017/9781108966351) - Yury Polyanskiy và Yihong Wu, 2025, sách, Cambridge University Press. A graduate textbook that develops data compression, channel coding and rate-distortion theory with bounds for each block length, and applies information measures to statistics and learning.
- [Information theoretic proofs of entropy power inequalities](https://doi.org/10.1109/tit.2010.2090193) - Olivier Rioul, 2011, bài báo (miễn phí), IEEE Transactions on Information Theory. Compares the proofs of the entropy power inequality, names its equality case and its relation to the Brunn-Minkowski inequality, and gives a new proof.
- [Transmission of information](https://doi.org/10.1002/j.1538-7305.1928.tb01236.x) - R. V. L. Hartley, 1928, bài báo, Bell System Technical Journal. Measures the information of a message by a logarithm of the number of possible messages. Shannon names this paper as a basis of his theory.
- [A mathematical theory of communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) - Claude E. Shannon, 1948, bài báo, Bell System Technical Journal. Defines the entropy of a source and proves that its messages can be coded with a mean length close to the entropy and no shorter. Part II is in the same volume, pages 623 to 656.
- [Communication in the presence of noise](https://doi.org/10.1109/JRPROC.1949.232969) - Claude E. Shannon, 1949, bài báo, Proceedings of the IRE. Theorem 1 is the sampling theorem, which Shannon calls common knowledge in the communication art. The paper names the Nyquist interval and derives the capacity of a channel with white noise.
- [Some inequalities satisfied by the quantities of information of Fisher and Shannon](https://doi.org/10.1016/s0019-9958(59)90348-1) - A. J. Stam, 1959, bài báo, Information and Control. The first complete proof of the entropy power inequality, by way of an inequality for Fisher information.
- [The convolution inequality for entropy powers](https://doi.org/10.1109/tit.1965.1053768) - N. M. Blachman, 1965, bài báo, IEEE Transactions on Information Theory. A version of Stam's proof of the entropy power inequality, for one variable.
- [Channel coding rate in the finite blocklength regime](https://doi.org/10.1109/tit.2010.2043769) - Yury Polyanskiy, H. Vincent Poor và cs., 2010, bài báo, IEEE Transactions on Information Theory. Studies the best rate of a channel code for a given length and error, with bounds for each length and a second term of the order of the square root of the length.
- [Channel coding: non-asymptotic fundamental limits](https://people.lids.mit.edu/yp/homepage/data/thesis.pdf) - Yury Polyanskiy, 2010, luận án (miễn phí), Princeton University. Treats channel codes of finite length. Theorem 77 finds the best rate of the Gaussian channel if only the mean power over the messages is limited.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 11. Rate distortion theory

[Đọc chương này trực tuyến bằng tiếng Anh](https://math3.tamnd.com/read/p5/rate-distortion/).

Khái niệm chính: hàm độ méo, hàm tốc độ theo độ méo, kênh thử, cặp điển hình theo độ méo, bộ lượng tử hóa vô hướng.

- [Elements of Information Theory](https://doi.org/10.1002/047174882X) - Thomas M. Cover và Joy A. Thomas, 2006, sách, Wiley. The standard textbook of information theory, with entropy, typical sequences, data compression and channel capacity.
- [Information Theory: From Coding to Learning](https://doi.org/10.1017/9781108966351) - Yury Polyanskiy và Yihong Wu, 2025, sách, Cambridge University Press. A graduate textbook that develops data compression, channel coding and rate-distortion theory with bounds for each block length, and applies information measures to statistics and learning.
- [A mathematical theory of communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) - Claude E. Shannon, 1948, bài báo, Bell System Technical Journal. Defines the entropy of a source and proves that its messages can be coded with a mean length close to the entropy and no shorter. Part II is in the same volume, pages 623 to 656.
- [Coding theorems for a discrete source with a fidelity criterion](https://doi.org/10.1109/9780470544242.ch21) - Claude E. Shannon, 1959, bài báo, Institute of Radio Engineers, International Convention Record. The paper that began rate distortion theory, with the coding theorem for a discrete source. The DOI is that of the reprint in his Collected Papers of 1993 (IEEE Press).
- [Asymptotically efficient quantizing](https://doi.org/10.1109/TIT.1968.1054193) - Herbert Gish và John Pierce, 1968, bài báo, IEEE Transactions on Information Theory. On quantizers that are asymptotically efficient.
- [Computation of channel capacity and rate-distortion functions](https://doi.org/10.1109/TIT.1972.1054855) - Richard E. Blahut, 1972, bài báo, IEEE Transactions on Information Theory. Gives the algorithm for the capacity and a similar one for the rate distortion function.
- [On the computation of rate-distortion functions (Corresp.)](https://doi.org/10.1109/TIT.1974.1055146) - Imre Csiszár, 1974, bài báo, IEEE Transactions on Information Theory. A short paper on the computation of rate distortion functions, two years after the paper of Blahut.
- [Least squares quantization in PCM](https://doi.org/10.1109/TIT.1982.1056489) - Stuart P. Lloyd, 1982, bài báo, IEEE Transactions on Information Theory. The Bell Laboratories memorandum of 1957, published 25 years later. It finds the levels of a quantizer with the least mean squared error by alternating the nearest-level partition and the conditional means, the algorithm of Section 7.3.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 12. Multiple access and broadcast channels

[Đọc chương này trực tuyến bằng tiếng Anh](https://math3.tamnd.com/read/p5/multiuser-channels/).

Khái niệm chính: kênh đa truy nhập, miền dung lượng, chia sẻ thời gian, giải mã lần lượt, kênh quảng bá, kênh quảng bá suy giảm, mã chồng chất, bổ đề bà Gerber.

- [Elements of Information Theory](https://doi.org/10.1002/047174882X) - Thomas M. Cover và Joy A. Thomas, 2006, sách, Wiley. The standard textbook of information theory, with entropy, typical sequences, data compression and channel capacity.
- [Network Information Theory](https://doi.org/10.1017/cbo9781139030687) - Abbas El Gamal và Young-Han Kim, 2011, sách, Cambridge University Press. A book on channels and sources with many partners.
- [Information Theory: From Coding to Learning](https://doi.org/10.1017/9781108966351) - Yury Polyanskiy và Yihong Wu, 2025, sách, Cambridge University Press. A graduate textbook that develops data compression, channel coding and rate-distortion theory with bounds for each block length, and applies information measures to statistics and learning.
- [Sub-optimality of Han-Kobayashi achievable region for interference channels](https://doi.org/10.1109/isit.2015.7282889) - Chandra Nair, Lingxiao Xia và cs., 2015, bài báo hội nghị (miễn phí), 2015 IEEE International Symposium on Information Theory (ISIT). Shows that for some channels the capacity region is strictly larger than the region of Han and Kobayashi.
- [Three-terminal communication channels](https://doi.org/10.2307/1426331) - Edward C. van der Meulen, 1971, bài báo, Advances in Applied Probability. Introduces channels with three partners, the relay channel among them.
- [Broadcast channels](https://doi.org/10.1109/tit.1972.1054727) - Thomas M. Cover, 1972, bài báo, IEEE Transactions on Information Theory. Introduces the broadcast channel and codes with clouds of words.
- [Random coding theorem for broadcast channels with degraded components](https://doi.org/10.1109/tit.1973.1054980) - Patrick P. Bergmans, 1973, bài báo, IEEE Transactions on Information Theory. Proves that superposition codes work for each degraded broadcast channel.
- [Multiple access channels (Ph.D. Thesis abstr.)](https://doi.org/10.1109/tit.1973.1054960) - Henry Liao, 1973, bài báo, IEEE Transactions on Information Theory. One page on the thesis of 1972 with the capacity region for two senders.
- [Noiseless coding of correlated information sources](https://doi.org/10.1109/tit.1973.1055037) - David Slepian và Jack K. Wolf, 1973, bài báo, IEEE Transactions on Information Theory. Finds the rates for two dependent sources that are compressed apart and decompressed together.
- [A theorem on the entropy of certain binary sequences and applications: Part I](https://doi.org/10.1109/tit.1973.1055107) - Aaron D. Wyner và Jacob Ziv, 1973, bài báo, IEEE Transactions on Information Theory. The source of Mrs. Gerber's lemma.
- [The Capacity Region of a Channel with Two Senders and Two Receivers](https://doi.org/10.1214/aop/1176996549) - Rudolf Ahlswede, 1974, bài báo, The Annals of Probability. The capacity region for two senders with two receivers.
- [A simple converse for broadcast channels with additive white Gaussian noise (Corresp.)](https://doi.org/10.1109/tit.1974.1055184) - Patrick P. Bergmans, 1974, bài báo, IEEE Transactions on Information Theory. Proves the converse for receivers with normal noise.
- [The capacity region of a multiple-access discrete memoryless channel can increase with feedback (Corresp.)](https://doi.org/10.1109/tit.1975.1055312) - N. Thomas Gaarder và Jack K. Wolf, 1975, bài báo, IEEE Transactions on Information Theory. Shows with an example that feedback can enlarge the region of two senders.
- **Maximal error capacity regions are smaller than average error capacity regions for multi-user channels** - Gunter Dueck, 1978, bài báo, Problems of Control and Information Theory. Shows that for two senders the region for the largest error can be smaller than the one for the average error. The lecture notes elgamalkim2010 cite it for this.
- [Capacity theorems for the relay channel](https://doi.org/10.1109/tit.1979.1056084) - Thomas M. Cover và Abbas El Gamal, 1979, bài báo, IEEE Transactions on Information Theory. Finds the capacity of the degraded relay channel and bounds for the general one.
- [A coding theorem for the discrete memoryless broadcast channel](https://doi.org/10.1109/tit.1979.1056046) - Katalin Marton, 1979, bài báo, IEEE Transactions on Information Theory. Gives an achievable region for a general broadcast channel with two receivers.
- [Multiple access channels with arbitrarily correlated sources](https://doi.org/10.1109/tit.1980.1056273) - Thomas M. Cover, Abbas El Gamal và cs., 1980, bài báo, IEEE Transactions on Information Theory. Shows with an example that for two senders with dependent sources compression and protection cannot be planned apart without a loss.
- [A new achievable rate region for the interference channel](https://doi.org/10.1109/tit.1981.1056307) - Te Sun Han và Kingo Kobayashi, 1981, bài báo, IEEE Transactions on Information Theory. Gives an achievable region for two senders and two receivers, where each receiver wants one message.
- [Lecture Notes on Network Information Theory](https://arxiv.org/abs/1001.3404) - Abbas El Gamal và Young-Han Kim, 2010, bản thảo (miễn phí). The free lecture notes that came before the book of 2011. The chapter uses version 4.
- [On the Optimality of Gaussian Code-books for Signaling over a Two-Users Weak Gaussian Interference Channel](https://arxiv.org/abs/2501.14941) - Amir K. Khandani, 2025, bản thảo (miễn phí). Preprint of 24 January 2025, last version of 2 November 2026. Not refereed when this chapter was written.
- [Sub-optimality of Marton's Inner Bound for the Two-Receiver Broadcast Channel](https://arxiv.org/abs/2608.19869) - Mian Huang, Yanxiao Liu và cs., 2026, bản thảo (miễn phí). Preprint of 20 August 2026. Claims a channel whose region is larger than Marton's. Not refereed when this chapter was written.
- [A Single-Letter Characterization of the Broadcast Channel Capacity Region](https://arxiv.org/abs/2612.20853) - Farzin Salek và Graeme Smith, 2026, bản thảo (miễn phí). Preprint of 13 December 2026. Claims the capacity region of the general broadcast channel. Not refereed when this chapter was written.
- [Counterexample to a Proposed Capacity Characterization of the Relay Channel](https://arxiv.org/abs/2609.18727) - Chun Hei Michael Shiu, 2026, bản thảo (miễn phí). Preprint of 16 September 2026. Not refereed when this chapter was written.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

## Khóa học

- [6.441 Information Theory](https://ocw.mit.edu/courses/6-441-information-theory-spring-2016/) - MIT OpenCourseWare, Yury Polyanskiy, Spring 2016, bài giảng, bài tập (miễn phí). Lecture notes and problem sets on entropy, lossless compression, binary hypothesis testing, channel coding and lossy compression.
- [EE 376A Information Theory](https://web.stanford.edu/class/ee376a/material.html) - Stanford University, Tsachy Weissman, Winter Quarter 2015-16, bài giảng (miễn phí). Combined lecture notes on entropy and mutual information, lossless compression, channel capacity, the Gaussian channel and rate distortion theory.
- [Information Theory, Pattern Recognition, and Neural Networks](https://www.inference.org.uk/itprnn_lectures/) - University of Cambridge, David MacKay, 2012, video (miễn phí). Sixteen recorded lectures with slides on entropy, data compression, the source coding theorem and noisy channel coding, which follow the free book of the lecturer.

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- [Claude E. Shannon](https://mathshistory.st-andrews.ac.uk/Biographies/Shannon/) - 1916 đến 2001, Information theory and switching circuits. Founded information theory in 1948; D5 starts from his noisy channel, D3 proves his bound of 3d/2 colours for the edges of a multigraph, and D14 uses his count that most Boolean functions need large circuits. Các tập: [F1](../volumes/F1-proofs.md), [F2](../volumes/F2-logic.md), [N8](../volumes/N8-fourier-analysis.md), [N16](../volumes/N16-ergodic-theory.md), [D3](../volumes/D3-graph-theory.md), [D5](../volumes/D5-coding-theory.md), [D12](../volumes/D12-algorithms.md), [D14](../volumes/D14-computational-complexity.md) và 4 tập khác. Số công trình được trích dẫn: 12.
- **Abbas El Gamal** - Các tập: [P5](../volumes/P5-information-theory.md). Số công trình được trích dẫn: 4.
- **Jacob Ziv** - Các tập: [N16](../volumes/N16-ergodic-theory.md), [P5](../volumes/P5-information-theory.md). Số công trình được trích dẫn: 4.
- [Thomas M. Cover](https://en.wikipedia.org/wiki/Thomas_M._Cover) - 1938 đến 2012, Information theory and statistics. Wrote Elements of Information Theory with Joy Thomas, and worked on universal portfolios, nearest neighbour rules and the capacity of broadcast channels. Các tập: [N16](../volumes/N16-ergodic-theory.md), [D7](../volumes/D7-extremal-combinatorics.md), [P5](../volumes/P5-information-theory.md), [P8](../volumes/P8-high-dimensional-probability.md), [C5](../volumes/C5-data-analysis.md). Số công trình được trích dẫn: 6.
- **Imre Csiszár** - Các tập: [P5](../volumes/P5-information-theory.md). Số công trình được trích dẫn: 3.
- **Jorma J. Rissanen** - Các tập: [P5](../volumes/P5-information-theory.md). Số công trình được trích dẫn: 3.
- **Peter Elias** - Các tập: [D5](../volumes/D5-coding-theory.md), [D12](../volumes/D12-algorithms.md), [P5](../volumes/P5-information-theory.md). Số công trình được trích dẫn: 4.
- **Robert G. Gallager** - Các tập: [D5](../volumes/D5-coding-theory.md), [P5](../volumes/P5-information-theory.md). Số công trình được trích dẫn: 4.
- **Sergio Verdú** - Các tập: [P5](../volumes/P5-information-theory.md). Số công trình được trích dẫn: 3.
- **Yury Polyanskiy** - Các tập: [P5](../volumes/P5-information-theory.md). Số công trình được trích dẫn: 3.
- **Aaron D. Wyner** - Các tập: [N16](../volumes/N16-ergodic-theory.md), [P5](../volumes/P5-information-theory.md). Số công trình được trích dẫn: 2.
- **Abraham Lempel** - Các tập: [N16](../volumes/N16-ergodic-theory.md), [P5](../volumes/P5-information-theory.md). Số công trình được trích dẫn: 2.

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [Lean-verified lower bounds for the Shannon capacity of odd cycles](https://arxiv.org/abs/2607.29681) - Pjotr Buys, Sven Polak và cs., 2026, bản thảo (miễn phí). Gives the lower bound 3.258805 for the Shannon capacity of the cycle of length 7, with a proof in Lean. Preprint of 31 July 2026.
- [A proof of the most informative Boolean function conjecture](https://arxiv.org/abs/2609.24931) - Zijie Chen, Amin Gohari và cs., 2026, bản thảo (miễn phí). Preprint of September 21, 2026. Claims a proof of the Courtade-Kumar conjecture with the help of a computer, and says that Lean has checked the entire proof. We know of no refereed version.
- [Sub-optimality of Marton's Inner Bound for the Two-Receiver Broadcast Channel](https://arxiv.org/abs/2608.19869) - Mian Huang, Yanxiao Liu và cs., 2026, bản thảo (miễn phí). Preprint of 20 August 2026. Claims a channel whose region is larger than Marton's. Not refereed when this chapter was written.
- [A proof of the asymmetric half-order noise stability conjecture on the Boolean cube](https://arxiv.org/abs/2612.22557) - Vu Khac Ky, 2026, bản thảo (miễn phí). Preprint of December 14, 2026. Claims two inequalities for noisy Boolean functions, and says that the Courtade-Kumar bound follows for every Boolean function. We know of no refereed version.
- [Dictators are most informative](https://arxiv.org/abs/2609.24184) - Vu Khac Ky và Tuan Tran, 2026, bản thảo (miễn phí). Preprint of September 21, 2026. Claims a proof of the Courtade-Kumar conjecture. We know of no refereed version.
- [The most informative bit and beyond: a proof of the Courtade-Kumar conjecture and multibit extensions](https://arxiv.org/abs/2609.26444) - Hessam Mahdavifar và Ahmad Beirami, 2026, bản thảo (miễn phí). Preprint of September 22, 2026. Claims a proof of the Courtade-Kumar conjecture, and studies functions with several bits. We know of no refereed version.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).
- [Sharp binary-information contraction on the discrete cube](https://github.com/openai/math/blob/main/preprints/Sharp-binary-information-contraction-on-the-discrete-cube-September-24-2026/main.pdf) - OpenAI, 2026, báo cáo (miễn phí), OpenAI. Claims a bound for the information that a binary channel keeps after noise, which would prove the Courtade-Kumar conjecture. We know of no refereed version.
- [Hellinger contraction with arbitrary Boolean output bias](https://github.com/openai/math/blob/main/preprints/Hellinger-contraction-with-arbitrary-Boolean-output-bias-September-24-2026/main.pdf) - OpenAI, 2026, báo cáo (miễn phí), OpenAI. Claims the Hellinger conjecture for Boolean functions with noise, which would also give the Courtade-Kumar bound. We know of no refereed version.
- [A Single-Letter Characterization of the Broadcast Channel Capacity Region](https://arxiv.org/abs/2612.20853) - Farzin Salek và Graeme Smith, 2026, bản thảo (miễn phí). Preprint of 13 December 2026. Claims the capacity region of the general broadcast channel. Not refereed when this chapter was written.
- [Counterexample to a Proposed Capacity Characterization of the Relay Channel](https://arxiv.org/abs/2609.18727) - Chun Hei Michael Shiu, 2026, bản thảo (miễn phí). Preprint of 16 September 2026. Not refereed when this chapter was written.
- [Strengthening Recursive Constructions for Zero-Error Shannon Capacity](https://arxiv.org/abs/2608.30273) - Ravi Tandon, 2026, bản thảo (miễn phí). Gives the lower bound 3.25883262 for the Shannon capacity of the cycle of length 7. Preprint of 31 August 2026.
- [On a conjecture of Marton](https://arxiv.org/abs/2311.05762) - W. T. Gowers, Ben Green và cs., 2025, bài báo (miễn phí), Annals of Mathematics. [doi](https://doi.org/10.4007/annals.2025.201.2.5). Proves the polynomial Freiman-Ruzsa conjecture in characteristic 2. The preprint appeared on 9 November 2023, and its second version thanks the Lean project that checked the proof in three weeks.
- [On the Optimality of Gaussian Code-books for Signaling over a Two-Users Weak Gaussian Interference Channel](https://arxiv.org/abs/2501.14941) - Amir K. Khandani, 2025, bản thảo (miễn phí). Preprint of 24 January 2025, last version of 2 November 2026. Not refereed when this chapter was written.
- [A proof that Reed-Muller codes achieve Shannon capacity on symmetric channels](https://doi.org/10.1109/focs57990.2023.00020) - Emmanuel Abbe và Colin Sandon, 2023, bài báo (miễn phí), 2023 IEEE 64th Annual Symposium on Foundations of Computer Science (FOCS). Proves that Reed-Muller codes reach the capacity of symmetric channels with binary input, with a small block error.
- [A constant lower bound for the union-closed sets conjecture](https://arxiv.org/abs/2211.09055) - Justin Gilmer, 2022, bản thảo (miễn phí). Preprint of 16 November 2022. The first constant lower bound, 0.01, by entropy.

## Nghiên cứu gần đây trong kế hoạch

Arıkan (2009) built polar codes, the first explicit codes with efficient decoding proved to reach capacity on binary symmetric memoryless channels, and they were chosen for 5G control channels in 2016. Polyanskiy, Poor and Verdú (2010) found the exact second-order rate at finite blocklength. Reed-Muller codes were shown to reach capacity on the erasure channel (Kudekar and others, 2017) and on all binary symmetric memoryless channels (Abbe and Sandon, 2023). Entropy gave short proofs in combinatorics: Gilmer's union-closed bound (2022) and the polynomial Freiman-Ruzsa theorem (2023, D8). As of December 2026 no refereed proof is known of the Courtade-Kumar conjecture on the most informative Boolean function; a preprint of OpenAI of September 2026 claims one.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/InformationTheory/KullbackLeibler` (`Basic.lean`, `ChainRule.lean`, `DataProcessing.lean`), `Mathlib/InformationTheory/Coding` (`Kraft.lean`, `KraftMcMillan.lean`), `Mathlib/Analysis/SpecialFunctions/BinaryEntropy.lean`; Shannon entropy of a general random variable and channel coding have little support.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `185b47e`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.62. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
