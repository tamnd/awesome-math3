# D5 Coding Theory

This page in Vietnamese: [Tiếng Việt](../vi/volumes/D5-coding-theory.md).

[Awesome Math 3.0](../README.md) / [Discrete mathematics](../shelves/D-discrete-mathematics.md) / D5

Undergraduate, year 4. Status: released. Size: 350 pages.

## Read it

- [Read online](https://math3.tamnd.com/read/d5/) - The handbook volume on the website, chapter by chapter.
- [PDF](https://github.com/tamnd/math3-handbook/releases/latest/download/D5-coding-theory.pdf) - The handbook volume as one PDF, from the latest release.
- [EPUB](https://github.com/tamnd/math3-handbook/releases/latest/download/D5-coding-theory.epub) - The handbook volume as an e-book, from the latest release.
- [PDF in Vietnamese](https://github.com/tamnd/math3-handbook/releases/latest/download/D5-coding-theory-vi.pdf) - The Vietnamese edition as one PDF.
- [EPUB in Vietnamese](https://github.com/tamnd/math3-handbook/releases/latest/download/D5-coding-theory-vi.epub) - The Vietnamese edition as an e-book.

## Before and after

Read first: [D2 Combinatorics](../volumes/D2-combinatorics.md), [A5 Galois Theory](../volumes/A5-galois-theory.md).

Read next: [D16 Pseudorandomness](../volumes/D16-pseudorandomness.md), [D19 Designs and Decompositions](../volumes/D19-designs-and-decompositions.md), [P19 Modern Coding Theory](../volumes/P19-modern-coding-theory.md), [C38 Quantum Computation](../volumes/C38-quantum-computation.md).

## Why read it

Every phone call, disk and QR code corrects errors with the codes of this volume. You learn how to build codes from finite fields and polynomials, how far they can be pushed (the bounds), and how to decode them fast, up to list decoding beyond half the minimum distance.

**Milestone.** The Guruswami-Sudan algorithm: a Reed-Solomon code of rate R can be list decoded in polynomial time from a fraction 1 - sqrt(R) of errors.

## Start here

The books that most chapters of this volume cite.

- [The Theory of Error-Correcting Codes](https://doi.org/10.1016/s0924-6509(08)x7030-8) - F. J. MacWilliams and N. J. A. Sloane, 1977, book, North-Holland. The standard reference on algebraic codes, with weight enumerators, designs from codes, Reed-Muller codes and tables of the best codes.
- [Introduction to Coding Theory](https://doi.org/10.1017/cbo9780511808968) - Ron M. Roth, 2006, book, Cambridge University Press. A graduate textbook of coding theory with Reed-Solomon codes, their decoders, list decoding, concatenated codes and codes on graphs.
- [Fundamentals of Error-Correcting Codes](https://doi.org/10.1017/cbo9780511807077) - W. Cary Huffman and Vera Pless, 2003, book, Cambridge University Press. A textbook of coding theory from linear codes to self-dual codes, weight enumerators, designs and the bounds.
- [Introduction to Coding Theory](https://doi.org/10.1007/978-3-642-58575-3) - Jacobus H. van Lint, 1999, book, Springer. A short textbook of coding theory with the main families of codes, the bounds and the nonexistence of perfect codes.

## Chapters

### 1. Codes, distance and the noisy channel

[Read the chapter online](https://math3.tamnd.com/read/d5/codes-channel/).

Key ideas: block code, codeword, Hamming weight, Hamming ball, minimum distance, rate of a code, relative distance, nearest codeword decoding and 4 more.

- [The Theory of Error-Correcting Codes](https://doi.org/10.1016/s0924-6509(08)x7030-8) - F. J. MacWilliams and N. J. A. Sloane, 1977, book, North-Holland. The standard reference on algebraic codes, with weight enumerators, designs from codes, Reed-Muller codes and tables of the best codes.
- [Introduction to Coding Theory](https://doi.org/10.1007/978-3-642-58575-3) - Jacobus H. van Lint, 1999, book, Springer. A short textbook of coding theory with the main families of codes, the bounds and the nonexistence of perfect codes.
- [Introduction to Coding Theory](https://doi.org/10.1017/cbo9780511808968) - Ron M. Roth, 2006, book, Cambridge University Press. A graduate textbook of coding theory with Reed-Solomon codes, their decoders, list decoding, concatenated codes and codes on graphs.
- [A mathematical theory of communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) - Claude E. Shannon, 1948, article, Bell System Technical Journal. Defines the entropy of a source and proves that its messages can be coded with a mean length close to the entropy and no shorter. Part II is in the same volume, pages 623 to 656.
- [Notes on digital coding](https://doi.org/10.1109/jrproc.1949.233620) - Marcel J. E. Golay, 1949, article, Proceedings of the IRE. A one-page note that gives the binary code of length 23 that corrects three errors and the ternary code of length 11 that corrects two.
- [Error detecting and error correcting codes](https://doi.org/10.1002/j.1538-7305.1950.tb00463.x) - Richard W. Hamming, 1950, article, Bell System Technical Journal. Introduces the code of length 7 with 4 data bits that corrects one error, with the check bits at the places 1, 2 and 4.

### 2. Linear codes and syndrome decoding

[Read the chapter online](https://math3.tamnd.com/read/d5/linear-codes/).

Key ideas: linear code, generator matrix, information set, equivalent codes, automorphism group of a code, parity check matrix, dual code, self-orthogonal code and 4 more.

- [The Theory of Error-Correcting Codes](https://doi.org/10.1016/s0924-6509(08)x7030-8) - F. J. MacWilliams and N. J. A. Sloane, 1977, book, North-Holland. The standard reference on algebraic codes, with weight enumerators, designs from codes, Reed-Muller codes and tables of the best codes.
- **Computers and Intractability: A Guide to the Theory of NP-Completeness** - Michael R. Garey and David S. Johnson, 1979, book, W. H. Freeman. The standard catalogue of NP-complete problems, with the methods of proof and a list of several hundred problems by area.
- [Introduction to Coding Theory](https://doi.org/10.1007/978-3-642-58575-3) - Jacobus H. van Lint, 1999, book, Springer. A short textbook of coding theory with the main families of codes, the bounds and the nonexistence of perfect codes.
- [Fundamentals of Error-Correcting Codes](https://doi.org/10.1017/cbo9780511807077) - W. Cary Huffman and Vera Pless, 2003, book, Cambridge University Press. A textbook of coding theory from linear codes to self-dual codes, weight enumerators, designs and the bounds.
- [Introduction to Coding Theory](https://doi.org/10.1017/cbo9780511808968) - Ron M. Roth, 2006, book, Cambridge University Press. A graduate textbook of coding theory with Reed-Solomon codes, their decoders, list decoding, concatenated codes and codes on graphs.
- [Error detecting and error correcting codes](https://doi.org/10.1002/j.1538-7305.1950.tb00463.x) - Richard W. Hamming, 1950, article, Bell System Technical Journal. Introduces the code of length 7 with 4 data bits that corrects one error, with the check bits at the places 1, 2 and 4.
- [A class of binary signaling alphabets](https://doi.org/10.1002/j.1538-7305.1956.tb02379.x) - David Slepian, 1956, article, Bell System Technical Journal. Studies the binary codes that are subgroups, with the standard array, coset leaders and decoding by parity checks.
- [Reducibility among combinatorial problems](https://doi.org/10.1007/978-1-4684-2001-2_9) - Richard M. Karp, 1972, paper, Complexity of Computer Computations. Shows that 21 combinatorial problems, among them the chromatic number, the Hamiltonian cycle and the clique, are NP-complete, by reductions from satisfiability.
- [On the inherent intractability of certain coding problems (Corresp.)](https://doi.org/10.1109/tit.1978.1055873) - Elwyn R. Berlekamp, Robert J. McEliece and others, 1978, article, IEEE Transactions on Information Theory. Proves that maximum likelihood decoding of a general linear code, and the computation of its weight distribution, are NP-hard problems.
- [A public-key cryptosystem based on algebraic coding theory](https://ipnpr.jpl.nasa.gov/progress_report2/42-44/44N.PDF) - Robert J. McEliece, 1978, report, Jet Propulsion Laboratory, DSN Progress Report 42-44. Hides a Goppa code with a fast decoder behind a mixed generator matrix. The example has length 1024, dimension about 524 and 50 errors.

### 3. Hamming and Golay codes

[Read the chapter online](https://math3.tamnd.com/read/d5/hamming-golay/).

Key ideas: perfect code, Hamming code, extended code, punctured code, shortened code, simplex code, binary Golay code, ternary Golay code.

- [The Theory of Error-Correcting Codes](https://doi.org/10.1016/s0924-6509(08)x7030-8) - F. J. MacWilliams and N. J. A. Sloane, 1977, book, North-Holland. The standard reference on algebraic codes, with weight enumerators, designs from codes, Reed-Muller codes and tables of the best codes.
- [Introduction to Coding Theory](https://doi.org/10.1007/978-3-642-58575-3) - Jacobus H. van Lint, 1999, book, Springer. A short textbook of coding theory with the main families of codes, the bounds and the nonexistence of perfect codes.
- [Fundamentals of Error-Correcting Codes](https://doi.org/10.1017/cbo9780511807077) - W. Cary Huffman and Vera Pless, 2003, book, Cambridge University Press. A textbook of coding theory from linear codes to self-dual codes, weight enumerators, designs and the bounds.
- [Introduction to Coding Theory](https://doi.org/10.1017/cbo9780511808968) - Ron M. Roth, 2006, book, Cambridge University Press. A graduate textbook of coding theory with Reed-Solomon codes, their decoders, list decoding, concatenated codes and codes on graphs.
- [Notes on digital coding](https://doi.org/10.1109/jrproc.1949.233620) - Marcel J. E. Golay, 1949, article, Proceedings of the IRE. A one-page note that gives the binary code of length 23 that corrects three errors and the ternary code of length 11 that corrects two.
- [Error detecting and error correcting codes](https://doi.org/10.1002/j.1538-7305.1950.tb00463.x) - Richard W. Hamming, 1950, article, Bell System Technical Journal. Introduces the code of length 7 with 4 data bits that corrects one error, with the check bits at the places 1, 2 and 4.
- [On the uniqueness of the Golay codes](https://doi.org/10.1016/s0021-9800(68)80067-5) - Vera Pless, 1968, article, Journal of Combinatorial Theory. Proves that the binary and ternary Golay codes are unique up to equivalence.
- [On the Nonexistence of Perfect Codes over Finite Fields](https://doi.org/10.1137/0124010) - Aimo Tietäväinen, 1973, article, SIAM Journal on Applied Mathematics. Proves that the only nontrivial perfect codes over finite fields have the parameters of the Hamming and Golay codes.

### 4. Bounds: Singleton, Hamming, Plotkin and Gilbert-Varshamov

[Read the chapter online](https://math3.tamnd.com/read/d5/bounds/).

Key ideas: Singleton bound, MDS code, Hamming bound, Plotkin bound, Gilbert-Varshamov bound, asymptotically good family of codes.

- [The Theory of Error-Correcting Codes](https://doi.org/10.1016/s0924-6509(08)x7030-8) - F. J. MacWilliams and N. J. A. Sloane, 1977, book, North-Holland. The standard reference on algebraic codes, with weight enumerators, designs from codes, Reed-Muller codes and tables of the best codes.
- [Introduction to Coding Theory](https://doi.org/10.1007/978-3-642-58575-3) - Jacobus H. van Lint, 1999, book, Springer. A short textbook of coding theory with the main families of codes, the bounds and the nonexistence of perfect codes.
- [Fundamentals of Error-Correcting Codes](https://doi.org/10.1017/cbo9780511807077) - W. Cary Huffman and Vera Pless, 2003, book, Cambridge University Press. A textbook of coding theory from linear codes to self-dual codes, weight enumerators, designs and the bounds.
- [Introduction to Coding Theory](https://doi.org/10.1017/cbo9780511808968) - Ron M. Roth, 2006, book, Cambridge University Press. A graduate textbook of coding theory with Reed-Solomon codes, their decoders, list decoding, concatenated codes and codes on graphs.
- [Asymptotic improvement of the Gilbert-Varshamov bound on the size of binary codes](https://arxiv.org/abs/math/0404325) - Tao Jiang and Alexander Vardy, 2004, article (free), IEEE Transactions on Information Theory. [doi](https://doi.org/10.1109/TIT.2004.831751). Improves the Gilbert-Varshamov bound for binary codes by a factor proportional to the logarithm of the volume of a ball, and recalls the conjecture that the bound is exact for the rate of long binary codes.
- [A Comparison of Signalling Alphabets](https://doi.org/10.1002/j.1538-7305.1952.tb01393.x) - E. N. Gilbert, 1952, article, Bell System Technical Journal. Proves that a binary code of length n with minimum distance d and at least 2^n/V(n, d-1) words exists, by a greedy choice of words. This is the Gilbert part of the Gilbert-Varshamov bound.
- [Estimate of the number of signals in error correcting codes](https://www.mathnet.ru/eng/dan22571) - R. R. Varshamov, 1957, article, Doklady Akademii Nauk SSSR. In Russian. The source of the bound for linear codes that chooses the columns of a check matrix one after the other, the Varshamov part of the Gilbert-Varshamov bound.
- [Binary codes with specified minimum distance](https://doi.org/10.1109/tit.1960.1057584) - Morris Plotkin, 1960, article, IEEE Transactions on Information Theory. Proves an upper bound on the size of a binary code whose minimum distance is more than half its length.
- [Maximum distance q-nary codes](https://doi.org/10.1109/tit.1964.1053661) - Richard C. Singleton, 1964, article, IEEE Transactions on Information Theory. Proves that a code of length n with q^k words has minimum distance at most n - k + 1, and studies the codes that meet this bound.
- [Class of constructive asymptotically good algebraic codes](https://doi.org/10.1109/tit.1972.1054893) - Jørn Justesen, 1972, article, IEEE Transactions on Information Theory. Constructs a family of binary codes whose rate and relative distance both stay above zero as the length grows, among the first explicit families of this kind.
- [New upper bounds on the rate of a code via the Delsarte-MacWilliams inequalities](https://doi.org/10.1109/tit.1977.1055688) - Robert J. McEliece, Eugene R. Rodemich and others, 1977, article, IEEE Transactions on Information Theory. Uses the linear programming inequalities of Delsarte and MacWilliams to get the best asymptotic upper bounds on the rate of a binary code that were known in 1977.
- [Bounds for binary codes of length less than 25](https://doi.org/10.1109/TIT.1978.1055827) - M. R. Best, A. E. Brouwer and others, 1978, article, IEEE Transactions on Information Theory. Tables of bounds for the largest binary codes of length at most 24 and of the largest constant weight codes. It proves that a binary code of length 9 and minimum distance 4 has at most 20 words.
- [Modular curves, Shimura curves, and Goppa codes, better than Varshamov-Gilbert bound](https://doi.org/10.1002/mana.19821090103) - M. A. Tsfasman, S. G. Vlăduţ and others, 1982, article, Mathematische Nachrichten. Builds codes from algebraic curves with many points that beat the Gilbert-Varshamov bound for large square alphabets, from 49 letters on.
- [On sets of vectors of a finite vector space in which every subset of basis size is a basis](https://doi.org/10.4171/jems/316) - Simeon Ball, 2012, article, Journal of the European Mathematical Society. Proves the MDS conjecture for codes over a prime field: a linear MDS code of dimension k over F_p with k at most p has length at most p + 1.
- [Comments on the recent improvements of the MRRW bounds](https://arxiv.org/abs/2609.01860) - Alexander Barg, 2026, preprint (free). A preprint that explains the improvements of August 2026 of the asymptotic upper bounds of McEliece, Rodemich, Rumsey and Welch for binary codes, and gives their history.

### 5. Finite fields for coding

[Read the chapter online](https://math3.tamnd.com/read/d5/finite-fields-coding/).

Key ideas: primitive polynomial over a finite field, Zech logarithm, cyclotomic coset, trace dual basis, Fourier transform over a finite field, Chien search.

- [The Theory of Error-Correcting Codes](https://doi.org/10.1016/s0924-6509(08)x7030-8) - F. J. MacWilliams and N. J. A. Sloane, 1977, book, North-Holland. The standard reference on algebraic codes, with weight enumerators, designs from codes, Reed-Muller codes and tables of the best codes.
- [Finite Fields](https://doi.org/10.1017/CBO9780511525926) - Rudolf Lidl and Harald Niederreiter, 1997, book, Cambridge University Press. The standard reference on finite fields; Chapter 2 builds the fields with p^n elements and proves that they are the only finite fields. Chapter 3 counts the irreducible polynomials of each degree, and Chapter 4 factors polynomials over finite fields.
- [Fundamentals of Error-Correcting Codes](https://doi.org/10.1017/cbo9780511807077) - W. Cary Huffman and Vera Pless, 2003, book, Cambridge University Press. A textbook of coding theory from linear codes to self-dual codes, weight enumerators, designs and the bounds.
- [Introduction to Coding Theory](https://doi.org/10.1017/cbo9780511808968) - Ron M. Roth, 2006, book, Cambridge University Press. A graduate textbook of coding theory with Reed-Solomon codes, their decoders, list decoding, concatenated codes and codes on graphs.
- **Sur la théorie des nombres** - Évariste Galois, 1830, article, Bulletin des sciences mathématiques, astronomiques, physiques et chimiques. In French, printed in the Bulletin of Férussac in June 1830. Galois adjoins an "imaginary" root i of a congruence F(x) = 0 modulo p with F irreducible, computes with the p\^n expressions a_0 + a_1 i + ... + a_(n-1) i\^(n-1), and shows that they satisfy x\^(p\^n) = x. These are the finite fields.
- [Factoring Polynomials Over Finite Fields](https://doi.org/10.1002/j.1538-7305.1967.tb03174.x) - Elwyn R. Berlekamp, 1967, article, Bell System Technical Journal. Factors a polynomial over a finite field by linear algebra. The polynomials g with g^p congruent to g modulo f form a vector space whose dimension is the number of irreducible factors of a squarefree f, and gcds with f of the elements of this space split f.

### 6. Cyclic codes

[Read the chapter online](https://math3.tamnd.com/read/d5/cyclic-codes/).

Key ideas: cyclic code, generator polynomial, check polynomial, burst of errors, defining set of a cyclic code, generating idempotent, quadratic residue code.

- [The Theory of Error-Correcting Codes](https://doi.org/10.1016/s0924-6509(08)x7030-8) - F. J. MacWilliams and N. J. A. Sloane, 1977, book, North-Holland. The standard reference on algebraic codes, with weight enumerators, designs from codes, Reed-Muller codes and tables of the best codes.
- [Introduction to Coding Theory](https://doi.org/10.1007/978-3-642-58575-3) - Jacobus H. van Lint, 1999, book, Springer. A short textbook of coding theory with the main families of codes, the bounds and the nonexistence of perfect codes.
- [Fundamentals of Error-Correcting Codes](https://doi.org/10.1017/cbo9780511807077) - W. Cary Huffman and Vera Pless, 2003, book, Cambridge University Press. A textbook of coding theory from linear codes to self-dual codes, weight enumerators, designs and the bounds.
- [Introduction to Coding Theory](https://doi.org/10.1017/cbo9780511808968) - Ron M. Roth, 2006, book, Cambridge University Press. A graduate textbook of coding theory with Reed-Solomon codes, their decoders, list decoding, concatenated codes and codes on graphs.
- [Encoding and error-correction procedures for the Bose-Chaudhuri codes](https://doi.org/10.1109/tit.1960.1057586) - W. Wesley Peterson, 1960, article, IEEE Transactions on Information Theory. Gives an encoder and the first algebraic decoder for the binary BCH codes, by a system of linear equations in the syndromes.
- [Cyclic Codes for Error Detection](https://doi.org/10.1109/jrproc.1961.287814) - W. Wesley Peterson and D. T. Brown, 1961, article, Proceedings of the IRE. Explains the detection of single errors and of bursts with cyclic codes, and the shift registers that do it.
- [On the uniqueness of the Golay codes](https://doi.org/10.1016/s0021-9800(68)80067-5) - Vera Pless, 1968, article, Journal of Combinatorial Theory. Proves that the binary and ternary Golay codes are unique up to equivalence.
- [Is the class of cyclic codes asymptotically good?](https://doi.org/10.1109/tit.2005.862123) - Conchita Martínez-Pérez and Wolfgang Willems, 2006, article, IEEE Transactions on Information Theory. Studies the open question whether there are asymptotically good families of cyclic codes.
- **Cyclic error-correcting codes in two symbols** - Eugene Prange, 1957, report, Air Force Cambridge Research Center. Technical note AFCRC-TN-57-103. Later books name it as the first study of cyclic codes.

### 7. Reed-Solomon and BCH codes

[Read the chapter online](https://math3.tamnd.com/read/d5/reed-solomon-bch/).

Key ideas: evaluation code, Reed-Solomon code, generalized Reed-Solomon code, BCH bound, BCH code, designed distance, subfield subcode, concatenated code and 1 more.

- **Concatenated Codes** - G. David Forney Jr., 1966, book, M.I.T. Press. Introduces concatenated codes and shows that they reach every rate below capacity with a decoder of polynomial cost.
- [The Theory of Error-Correcting Codes](https://doi.org/10.1016/s0924-6509(08)x7030-8) - F. J. MacWilliams and N. J. A. Sloane, 1977, book, North-Holland. The standard reference on algebraic codes, with weight enumerators, designs from codes, Reed-Muller codes and tables of the best codes.
- [Fundamentals of Error-Correcting Codes](https://doi.org/10.1017/cbo9780511807077) - W. Cary Huffman and Vera Pless, 2003, book, Cambridge University Press. A textbook of coding theory from linear codes to self-dual codes, weight enumerators, designs and the bounds.
- [Introduction to Coding Theory](https://doi.org/10.1017/cbo9780511808968) - Ron M. Roth, 2006, book, Cambridge University Press. A graduate textbook of coding theory with Reed-Solomon codes, their decoders, list decoding, concatenated codes and codes on graphs.
- **Codes correcteurs d'erreurs** - Alexis Hocquenghem, 1959, article, Chiffres. In French. Finds the binary codes now called BCH codes, one year before the paper of Bose and Ray-Chaudhuri.
- [On a class of error correcting binary group codes](https://doi.org/10.1016/s0019-9958(60)90287-4) - Raj Chandra Bose and Dwijendra K. Ray-Chaudhuri, 1960, article, Information and Control. Defines the binary BCH codes from consecutive powers of a primitive element and proves that they correct the designed number of errors.
- [Polynomial Codes Over Certain Finite Fields](https://doi.org/10.1137/0108018) - Irving S. Reed and Gustave Solomon, 1960, article, Journal of the Society for Industrial and Applied Mathematics. Defines codes over a finite field by the values of polynomials of low degree, the Reed-Solomon codes, in a paper of five pages.
- [A class of error-correcting codes in p^m symbols](https://doi.org/10.1137/0109020) - Daniel Gorenstein and Neal Zierler, 1961, article, Journal of the Society for Industrial and Applied Mathematics. Extends the BCH codes and their decoder by syndromes to alphabets of q = p^m symbols.
- **An estimate of the complexity of constructing binary linear cascade codes** - V. V. Zyablov, 1971, article, Problems of Information Transmission. English translation of Problemy Peredachi Informatsii 7(1), 5-13. Gives the trade-off between rate and distance of concatenated codes that is now called the Zyablov bound.
- [Class of constructive asymptotically good algebraic codes](https://doi.org/10.1109/tit.1972.1054893) - Jørn Justesen, 1972, article, IEEE Transactions on Information Theory. Constructs a family of binary codes whose rate and relative distance both stay above zero as the length grows, among the first explicit families of this kind.
- [On subfield subcodes of modified Reed-Solomon codes](https://doi.org/10.1109/tit.1975.1055435) - Philippe Delsarte, 1975, article, IEEE Transactions on Information Theory. Describes subfield subcodes of Reed-Solomon codes and their duals by the trace.
- [Data interchange on read-only 120 mm optical data disks (CD-ROM)](https://ecma-international.org/publications-and-standards/standards/ecma-130/) - Ecma International, 1996, report (free), Ecma International. The physical and logical format of the CD-ROM. Annex C describes the two interleaved Reed-Solomon codes.
- [TM Synchronization and Channel Coding](https://public.ccsds.org/Pubs/131x0b5.pdf) - Consultative Committee for Space Data Systems, 2023, report (free), CCSDS Secretariat, National Aeronautics and Space Administration. The channel codes for telemetry from spacecraft, with convolutional codes, Reed-Solomon codes of length 255 and their concatenation.
- [Error correction feature](https://www.qrcode.com/en/about/error_correction.html) - DENSO WAVE, 2026, web page (free), DENSO WAVE. The four levels of error correction of QR codes, with an example of 100 letters of data and 100 check letters. The year is that of access.

### 8. Decoding Reed-Solomon codes: the Berlekamp-Welch algorithm

[Read the chapter online](https://math3.tamnd.com/read/d5/berlekamp-welch/).

Key ideas: bounded distance decoding, Berlekamp-Welch algorithm, error locator polynomial, error evaluator polynomial, key equation, linear complexity, Berlekamp-Massey algorithm.

- **Algebraic Coding Theory** - Elwyn R. Berlekamp, 1968, book, McGraw-Hill. A book on codes over finite fields. It contains Berlekamp's iterative algorithm for the decoding of BCH codes.
- [The Theory of Error-Correcting Codes](https://doi.org/10.1016/s0924-6509(08)x7030-8) - F. J. MacWilliams and N. J. A. Sloane, 1977, book, North-Holland. The standard reference on algebraic codes, with weight enumerators, designs from codes, Reed-Muller codes and tables of the best codes.
- [Introduction to Coding Theory](https://doi.org/10.1017/cbo9780511808968) - Ron M. Roth, 2006, book, Cambridge University Press. A graduate textbook of coding theory with Reed-Solomon codes, their decoders, list decoding, concatenated codes and codes on graphs.
- [Encoding and error-correction procedures for the Bose-Chaudhuri codes](https://doi.org/10.1109/tit.1960.1057586) - W. Wesley Peterson, 1960, article, IEEE Transactions on Information Theory. Gives an encoder and the first algebraic decoder for the binary BCH codes, by a system of linear equations in the syndromes.
- [A class of error-correcting codes in p^m symbols](https://doi.org/10.1137/0109020) - Daniel Gorenstein and Neal Zierler, 1961, article, Journal of the Society for Industrial and Applied Mathematics. Extends the BCH codes and their decoder by syndromes to alphabets of q = p^m symbols.
- [On decoding BCH codes](https://doi.org/10.1109/tit.1965.1053825) - G. David Forney Jr., 1965, article, IEEE Transactions on Information Theory. Gives the formula for the error values of a BCH or Reed-Solomon code from the error locator and error evaluator polynomials.
- [Shift-register synthesis and BCH decoding](https://doi.org/10.1109/tit.1969.1054260) - James L. Massey, 1969, article, IEEE Transactions on Information Theory. Finds the shortest linear feedback shift register that generates a given sequence, and applies it to decode BCH codes.
- [A method for solving key equation for decoding Goppa codes](https://doi.org/10.1016/s0019-9958(75)90090-x) - Yasuo Sugiyama, Masao Kasahara and others, 1975, article, Information and Control. Solves the key equation of Goppa and BCH decoding with Euclid's algorithm for polynomials.
- [Highly resilient correctors for polynomials](https://doi.org/10.1016/0020-0190(92)90195-2) - Peter Gemmell and Madhu Sudan, 1992, article, Information Processing Letters. Gives the account of the Welch-Berlekamp decoder that finds a polynomial of low degree from values with errors by solving one linear system.

### 9. Reed-Muller codes

[Read the chapter online](https://math3.tamnd.com/read/d5/reed-muller/).

Key ideas: Reed-Muller code, (u | u + v) construction, majority logic decoding, Hadamard code.

- [The Theory of Error-Correcting Codes](https://doi.org/10.1016/s0924-6509(08)x7030-8) - F. J. MacWilliams and N. J. A. Sloane, 1977, book, North-Holland. The standard reference on algebraic codes, with weight enumerators, designs from codes, Reed-Muller codes and tables of the best codes.
- [Fundamentals of Error-Correcting Codes](https://doi.org/10.1017/cbo9780511807077) - W. Cary Huffman and Vera Pless, 2003, book, Cambridge University Press. A textbook of coding theory from linear codes to self-dual codes, weight enumerators, designs and the bounds.
- [Channel polarization: A method for constructing capacity-achieving codes for symmetric binary-input memoryless channels](https://doi.org/10.1109/tit.2009.2021379) - Erdal Arıkan, 2009, article (free), IEEE Transactions on Information Theory. Introduces polar codes and proves that they achieve the symmetric capacity of every binary-input discrete memoryless channel, with encoding and decoding in O(N log N) steps.
- [On the minimum distance, minimum weight codewords, and the dimension of projective Reed-Muller codes](https://arxiv.org/abs/2309.10196) - Sudhir R. Ghorpade and Rati Ludhani, 2024, article (free), Advances in Mathematics of Communications. [doi](https://doi.org/10.3934/amc.2023035). Section 2 states the dimension and the minimum distance of the generalized Reed-Muller codes with their history.
- [A History of Channel Coding in Aeronautical Mobile Telemetry and Deep-Space Telemetry](https://doi.org/10.3390/e26080694) - Michael Rice, 2024, article (free), Entropy. Section 3 describes the code of length 32 on the Mariner spacecraft, with its generator matrix and its decoder.
- [On orthogonal matrices](https://doi.org/10.1002/sapm1933121311) - R. E. A. C. Paley, 1933, article, Journal of Mathematics and Physics. Builds Hadamard matrices from the squares in a finite field. The Paley graphs come from the same construction.
- [Application of Boolean algebra to switching circuit design and to error detection](https://doi.org/10.1109/irepgelc.1954.6499441) - David E. Muller, 1954, article, Transactions of the I.R.E. Professional Group on Electronic Computers. Studies Boolean functions for switching circuits and gives the codes that later took the names of Reed and Muller.
- [A class of multiple-error-correcting codes and the decoding scheme](https://doi.org/10.1109/tit.1954.1057465) - Irving S. Reed, 1954, article, Transactions of the IRE Professional Group on Information Theory. Gives the majority logic decoder for the codes now called Reed-Muller codes.
- [Binary codes with specified minimum distance](https://doi.org/10.1109/tit.1960.1057584) - Morris Plotkin, 1960, article, IEEE Transactions on Information Theory. Proves an upper bound on the size of a binary code whose minimum distance is more than half its length.
- [New generalizations of the Reed-Muller codes. I: Primitive codes](https://doi.org/10.1109/tit.1968.1054127) - Tadao Kasami, Shu Lin and others, 1968, article, IEEE Transactions on Information Theory. The source of the minimum distance of the generalized Reed-Muller codes, as later papers cite it.
- [Deep-space communications and coding: A marriage made in heaven](https://doi.org/10.1007/bfb0036046) - James L. Massey, 1992, chapter, Advanced Methods for Satellite and Deep Space Communications. Describes the codes of Mariner 1969 and Pioneer 9, and the machine that computed the fast Hadamard transform.
- [Reed-Muller codes achieve capacity on erasure channels](https://doi.org/10.1109/tit.2017.2673829) - Shrinivas Kudekar, Santhosh Kumar and others, 2017, article, IEEE Transactions on Information Theory. Proves that Reed-Muller codes reach the capacity of the binary erasure channel under maximum a posteriori decoding.

### 10. Weight enumerators and the MacWilliams identity

[Read the chapter online](https://math3.tamnd.com/read/d5/macwilliams/).

Key ideas: weight distribution, weight enumerator, additive character of a finite field, MacWilliams identity, Krawtchouk polynomial, Pless power moments, Gleason's theorem on weight enumerators, linear programming bound.

- [The Theory of Error-Correcting Codes](https://doi.org/10.1016/s0924-6509(08)x7030-8) - F. J. MacWilliams and N. J. A. Sloane, 1977, book, North-Holland. The standard reference on algebraic codes, with weight enumerators, designs from codes, Reed-Muller codes and tables of the best codes.
- [Fundamentals of Error-Correcting Codes](https://doi.org/10.1017/cbo9780511807077) - W. Cary Huffman and Vera Pless, 2003, book, Cambridge University Press. A textbook of coding theory from linear codes to self-dual codes, weight enumerators, designs and the bounds.
- [A theorem on the distribution of weights in a systematic code](https://doi.org/10.1002/j.1538-7305.1963.tb04003.x) - Jessie MacWilliams, 1963, article, Bell System Technical Journal. Proves that the weight distribution of a linear code determines the weight distribution of its dual code.
- [Power moment identities on weight distributions in error correcting codes](https://doi.org/10.1016/s0019-9958(63)90189-x) - Vera Pless, 1963, article, Information and Control. Proves the power moment identities that relate the weight distribution of a linear code to the distribution of its dual.
- **Weight polynomials of self-dual codes and the MacWilliams identities** - Andrew M. Gleason, 1971, paper, Actes du Congrès International des Mathématiciens (Nice, 1970), Tome 3. The source of the theorem that the weight enumerator of a binary self-dual code with weights divisible by 4 is a polynomial in two fixed polynomials of degrees 8 and 24.
- [An upper bound for self-dual codes](https://doi.org/10.1016/s0019-9958(73)90273-8) - Colin L. Mallows and Neil J. A. Sloane, 1973, article, Information and Control. Proves the upper bound 4⌊n/24⌋ + 4 on the minimum distance of a binary self-dual code with all weights divisible by 4, with the invariant theory of weight enumerators.
- [New upper bounds on the rate of a code via the Delsarte-MacWilliams inequalities](https://doi.org/10.1109/tit.1977.1055688) - Robert J. McEliece, Eugene R. Rodemich and others, 1977, article, IEEE Transactions on Information Theory. Uses the linear programming inequalities of Delsarte and MacWilliams to get the best asymptotic upper bounds on the rate of a binary code that were known in 1977.
- [Bounds for binary codes of length less than 25](https://doi.org/10.1109/TIT.1978.1055827) - M. R. Best, A. E. Brouwer and others, 1978, article, IEEE Transactions on Information Theory. Tables of bounds for the largest binary codes of length at most 24 and of the largest constant weight codes. It proves that a binary code of length 9 and minimum distance 4 has at most 20 words.
- [Self-Dual Codes](https://arxiv.org/abs/math/0208001) - Eric M. Rains and Neil J. A. Sloane, 2002, preprint (free). A long survey of self-dual codes. It proves Gleason's theorem for many families, gives the bounds of Mallows and Sloane, and has tables of the largest minimum distances.
- [The automorphism group of a self-dual \[72, 36, 16\] code has order at most 2](https://arxiv.org/abs/2612.10610) - Jae-Hyun Baek and Jon-Lark Kim, 2026, preprint (free). A preprint of December 2026 on the symmetries of an extremal self-dual code of length 72. It says that the existence of such a code is an open problem.
- [Comments on the recent improvements of the MRRW bounds](https://arxiv.org/abs/2609.01860) - Alexander Barg, 2026, preprint (free). A preprint that explains the improvements of August 2026 of the asymptotic upper bounds of McEliece, Rodemich, Rumsey and Welch for binary codes, and gives their history.
- **An algebraic approach to the association schemes of coding theory** - Philippe Delsarte, 1973, report, N.V. Philips' Gloeilampenfabrieken, Eindhoven. The thesis of the author. It treats codes as subsets of association schemes, and bounds their size with linear inequalities for the distances.
- [Small binary codes: Table of general binary codes](https://aeb.win.tue.nl/codes/binary-1.html) - Andries E. Brouwer, 2026, web page (free). A table of the best known lower and upper bounds for the largest binary codes with even minimum distance from 4 to 16 and lengths from 6.

### 11. Designs from codes: the Assmus-Mattson theorem

[Read the chapter online](https://math3.tamnd.com/read/d5/assmus-mattson/).

Key ideas: support of a codeword, t-design, Steiner system, Fisher's inequality, Assmus-Mattson theorem, Witt design.

- [The Theory of Error-Correcting Codes](https://doi.org/10.1016/s0924-6509(08)x7030-8) - F. J. MacWilliams and N. J. A. Sloane, 1977, book, North-Holland. The standard reference on algebraic codes, with weight enumerators, designs from codes, Reed-Muller codes and tables of the best codes.
- [Fundamentals of Error-Correcting Codes](https://doi.org/10.1017/cbo9780511807077) - W. Cary Huffman and Vera Pless, 2003, book, Cambridge University Press. A textbook of coding theory from linear codes to self-dual codes, weight enumerators, designs and the bounds.
- [The Nonexistence of Certain Finite Projective Planes](https://doi.org/10.4153/CJM-1949-009-2) - Richard Hubert Bruck and Herbert John Ryser, 1949, article (free), Canadian Journal of Mathematics. Proves that if n is 1 or 2 modulo 4 and a projective plane of order n exists, then n is a sum of two squares. So there is no plane of order 6, 14, 21 or 22.
- [Non-trivial t-designs without repeated blocks exist for all t](https://doi.org/10.1016/0012-365x(87)90061-6) - Luc Teirlinck, 1987, article (free), Discrete Mathematics. Proves the statement of its title: nontrivial t-designs with different blocks exist for every t.
- [The Non-Existence of Finite Projective Planes of Order 10](https://doi.org/10.4153/cjm-1989-049-4) - Clement W. H. Lam, Larry Thiel and others, 1989, article (free), Canadian Journal of Mathematics. Reports the computer search, based on the code of a putative projective plane of order 10, that shows that no such plane exists.
- [Another Simple Proof for the Existence of the Small Witt Design](https://arxiv.org/abs/1304.0096) - Hans Havlicek and Hanfried Lenz, 2001, article (free), Elemente der Mathematik. A construction of the Steiner system S(5, 6, 12) from the projective plane of order 3 without one point. The introduction gives the history and the groups of the Witt designs.
- [A SAT-based Resolution of Lam's Problem](https://doi.org/10.1609/aaai.v35i5.16483) - Curtis Bright, Kevin K. H. Cheung and others, 2021, article (free), Proceedings of the AAAI Conference on Artificial Intelligence. Repeats the main part of the search for a projective plane of order 10 with SAT solvers, which give certificates of nonexistence that another program can check.
- [Über Steinersche Systeme](https://doi.org/10.1007/bf02948948) - Ernst Witt, 1938, article, Abhandlungen aus dem Mathematischen Seminar der Universität Hamburg. The source of the uniqueness of the Steiner systems with the Mathieu groups as automorphism groups. The volume is dated 1938, and the publisher gives December 1937.
- [An examination of the different possible solutions of a problem in incomplete blocks](https://doi.org/10.1111/j.1469-1809.1940.tb02237.x) - Ronald A. Fisher, 1940, article, Annals of Eugenics. The paper with the inequality that a 2-design has at least as many blocks as points.
- [New 5-designs](https://doi.org/10.1016/s0021-9800(69)80115-8) - Edward F. Assmus Jr. and Harold F. Mattson Jr., 1969, article, Journal of Combinatorial Theory. Proves that the supports of the codewords of a fixed weight form a t-design when the dual code has few nonzero weights, and finds new 5-designs this way.
- [A new combinatorial approach to M24](https://doi.org/10.1017/s0305004100052075) - Robert T. Curtis, 1976, article, Mathematical Proceedings of the Cambridge Philosophical Society. Introduces the Miracle Octad Generator, a picture of the words of weight 8 of the extended Golay code on a grid of 4 by 6 cells.
- [The Search for a Finite Projective Plane of Order 10](https://doi.org/10.1080/00029890.1991.12000759) - Clement W. H. Lam, 1991, article, The American Mathematical Monthly. The story of the computer search that showed that no projective plane of order 10 exists. The search reduces the question to codes and ran for several years on a supercomputer.
- [The existence of designs](https://arxiv.org/abs/1401.3665) - Peter Keevash, 2014, preprint (free). Proves that designs exist when the divisibility conditions hold and the number of points is large, which answers a question of Steiner from 1853.

### 12. Expander codes and linear-time decoding

[Read the chapter online](https://math3.tamnd.com/read/d5/expander-codes/).

Key ideas: Tanner graph, low-density parity-check code, bipartite expander, unique neighbour, expander code, bit flipping algorithm.

- [Expander graphs and their applications](https://doi.org/10.1090/s0273-0979-06-01126-8) - Shlomo Hoory, Nathan Linial and others, 2006, article (free), Bulletin of the American Mathematical Society. A survey of expander graphs. Section 10 treats lossless expanders, and Section 12 treats codes from expanders and their decoding in linear time.
- [Spatially coupled ensembles universally achieve capacity under belief propagation](https://doi.org/10.1109/tit.2013.2280915) - Shrinivas Kudekar, Tom Richardson and others, 2013, article (free), IEEE Transactions on Information Theory. Proves that spatially coupled low-density parity-check codes achieve the capacity of all binary memoryless symmetric channels under belief propagation, with one choice of the codes for all channels of the same capacity.
- [Low-density parity-check codes](https://doi.org/10.1109/tit.1962.1057683) - Robert G. Gallager, 1962, article, IEEE Transactions on Information Theory. Defines low-density parity-check codes from sparse check matrices and gives iterative decoders for them.
- [A recursive approach to low complexity codes](https://doi.org/10.1109/tit.1981.1056404) - R. Michael Tanner, 1981, article, IEEE Transactions on Information Theory. Builds long codes from short codes placed on the vertices of a bipartite graph, the codes on graphs that carry his name.
- [Ramanujan graphs](https://doi.org/10.1007/bf02126799) - Alexander Lubotzky, Ralph Phillips and others, 1988, article, Combinatorica. Constructs infinite families of regular graphs of degree p + 1, for primes p that leave the remainder 1 modulo 4, whose nontrivial eigenvalues have size at most 2 sqrt(p).
- [Expander codes](https://doi.org/10.1109/18.556667) - Michael Sipser and Daniel A. Spielman, 1996, article, IEEE Transactions on Information Theory. Proves that codes defined by expander graphs have linear minimum distance and can be decoded in linear time by flipping bits.
- [Linear-time encodable and decodable error-correcting codes](https://doi.org/10.1109/18.556668) - Daniel A. Spielman, 1996, article, IEEE Transactions on Information Theory. Gives asymptotically good codes that can be encoded and decoded in time linear in the length.
- [On expander codes](https://doi.org/10.1109/18.910593) - Gilles Zémor, 2001, article, IEEE Transactions on Information Theory. Gives a simpler analysis of expander codes on the edges of a regular graph, with a better decoding radius.
- [Randomness conductors and constant-degree lossless expanders](https://doi.org/10.1145/509907.510003) - Michael Capalbo, Omer Reingold and others, 2002, paper, Proceedings of the 34th Annual ACM Symposium on Theory of Computing (STOC). Constructs explicit bipartite graphs of constant left degree in which small sets have almost as many neighbours as edges, the lossless expanders.
- [Concatenated codes: serial and parallel](https://doi.org/10.1109/tit.2005.846392) - Alexander Barg and Gilles Zémor, 2005, article, IEEE Transactions on Information Theory. Studies concatenated codes and codes on bipartite graphs. Lemma 2 restates the decoding theorem of Zémor (2001) for codes on the edges of a bipartite graph.
- [A generalized adjusted min-sum decoder for 5G LDPC codes: algorithm and implementation](https://arxiv.org/abs/2310.15801) - Yuqing Ren, Hassan Harb and others, 2023, preprint (free). A decoder in hardware for the low-density parity-check codes of 5G. The introduction names the standards that use such codes, and the text describes the irregular graphs of 5G.

### 13. List decoding: the Sudan and Guruswami-Sudan algorithms

[Read the chapter online](https://math3.tamnd.com/read/d5/list-decoding/).

Key ideas: decoding radius, list decoding, Johnson bound, list decoding capacity, weighted degree, Sudan's algorithm, Hasse derivative, multiplicity at a point and 1 more.

- [Introduction to Coding Theory](https://doi.org/10.1017/cbo9780511808968) - Ron M. Roth, 2006, book, Cambridge University Press. A graduate textbook of coding theory with Reed-Solomon codes, their decoders, list decoding, concatenated codes and codes on graphs.
- [Random Reed-Solomon codes achieve list-decoding capacity with linear-sized alphabets](https://doi.org/10.19086/aic.2025.8) - Omar Alrabiah, Zeyu Guo and others, 2025, article (free), Advances in Combinatorics. Proves that Reed-Solomon codes with random points over a field of size linear in the length have short lists up to capacity.
- [A new upper bound for error-correcting codes](https://doi.org/10.1109/tit.1962.1057714) - Selmer M. Johnson, 1962, article, IEEE Transactions on Information Theory. Gives an upper bound on the size of a binary code with given minimum distance by counting codewords near a word, the source of the Johnson bound.
- [A hard-core predicate for all one-way functions](https://doi.org/10.1145/73007.73010) - Oded Goldreich and Leonid A. Levin, 1989, paper, Proceedings of the 21st Annual ACM Symposium on Theory of Computing (STOC 1989). Contains an algorithm that lists all linear functions near a given Boolean function, a list decoder for the Hadamard code.
- [Decoding of Reed Solomon Codes beyond the Error-Correction Bound](https://doi.org/10.1006/jcom.1997.0439) - Madhu Sudan, 1997, article, Journal of Complexity. Decodes Reed-Solomon codes of low rate beyond half the minimum distance by finding a polynomial in two variables that vanishes on the received points.
- [Improved decoding of Reed-Solomon and algebraic-geometry codes](https://doi.org/10.1109/18.782097) - Venkatesan Guruswami and Madhu Sudan, 1999, article, IEEE Transactions on Information Theory. Decodes a Reed-Solomon code of rate R from a fraction 1 - √R of errors in polynomial time, by interpolation with multiplicities and factoring.
- [Efficient decoding of Reed-Solomon codes beyond half the minimum distance](https://doi.org/10.1109/18.817522) - Ron M. Roth and Gitit Ruckenstein, 2000, article, IEEE Transactions on Information Theory. Finds the factors y - f(x) of a polynomial in two variables coefficient by coefficient, and speeds up Sudan's algorithm.
- [Algebraic soft-decision decoding of Reed-Solomon codes](https://doi.org/10.1109/tit.2003.819332) - Ralf Koetter and Alexander Vardy, 2003, article, IEEE Transactions on Information Theory. Gives the points different multiplicities in the Guruswami-Sudan algorithm, from the probabilities of the letters.
- [Correcting Errors Beyond the Guruswami-Sudan Radius in Polynomial Time](https://doi.org/10.1109/sfcs.2005.29) - Farzad Parvaresh and Alexander Vardy, 2005, paper, 46th Annual IEEE Symposium on Foundations of Computer Science (FOCS'05). Gives codes related to Reed-Solomon codes that can be list decoded beyond the radius of the Guruswami-Sudan algorithm for low rates.
- [Explicit Codes Achieving List Decoding Capacity: Error-Correction With Optimal Redundancy](https://doi.org/10.1109/tit.2007.911222) - Venkatesan Guruswami and Atri Rudra, 2008, article, IEEE Transactions on Information Theory. Proves that folded Reed-Solomon codes can be list decoded from a fraction 1 - R - ε of errors in polynomial time, for large alphabets.
- **List decoding for noisy channels** - Peter Elias, 1957, report (free), Research Laboratory of Electronics, Massachusetts Institute of Technology. One of the two reports that introduced list decoding, where the decoder returns a short list of codewords.
- [Algorithmic List Decoding of Reed-Solomon Codes up to Capacity](https://arxiv.org/abs/2609.08005) - Joshua Brakensiek, Yeyuan Chen and others, 2026, preprint (free). A preprint of September 2026 with a deterministic polynomial-time list decoder for Reed-Solomon codes of constant rate over prime fields, near the fraction 1 - R of errors.
- [Advances in List Decoding of Polynomial Codes](https://arxiv.org/abs/2603.03841) - Mrinal Kumar and Noga Ron-Zewi, 2026, preprint (free). A survey of list decoding of codes from polynomials up to capacity. Its last section lists explicit capacity-achieving codes over a small fixed alphabet as an open problem.
- **List decoding** - John M. Wozencraft, 1958, report, Research Laboratory of Electronics, Massachusetts Institute of Technology. Introduced list decoding, independently of the report of Elias.

## Courses

- [15-859V Introduction to Coding Theory](https://www.cs.cmu.edu/~venkatg/teaching/codingtheory/) - Carnegie Mellon University, Venkatesan Guruswami, Spring 2010, notes, problems (free). Lecture notes and three problem sets on bounds, the MacWilliams identities and LP bound, Reed-Solomon, BCH and Reed-Muller codes, expander codes and list decoding up to folded Reed-Solomon codes.
- [CS250/EE387 Algebraic Error Correcting Codes](https://web.stanford.edu/class/archive/cs/cs250/cs250.1254/index.html) - Stanford University, Mary Wootters, Winter 2025, notes, problems, solutions, video (free). Lecture videos, notes for each class, problem sets and solved in-class exercises on linear codes, bounds, Reed-Solomon, BCH and Reed-Muller codes, Welch-Berlekamp decoding and list decoding.

## People

The people whose works this volume cites most, and the people chosen for it.

- [Ernst Witt](https://mathshistory.st-andrews.ac.uk/Biographies/Witt/) - 1911 to 1991, Algebra and quadratic forms. Proved that a finite division ring is commutative, built the theory of quadratic forms over any field, and defined the Witt vectors for fields of characteristic p. Volumes: [A2](../volumes/A2-advanced-linear-algebra.md), [A4](../volumes/A4-rings.md), [A6](../volumes/A6-modules.md), [A9](../volumes/A9-lie-algebras.md), [A15](../volumes/A15-finite-group-theory.md), [T5](../volumes/T5-local-fields.md), [D5](../volumes/D5-coding-theory.md), [D7](../volumes/D7-extremal-combinatorics.md). Cited works: 6.
- [Évariste Galois](https://mathshistory.st-andrews.ac.uk/Biographies/Galois/) - 1811 to 1832, Algebra. Linked the solution of equations by radicals to groups of permutations, and studied the finite fields and periodic continued fractions that the volumes treat. Volumes: [F12](../volumes/F12-history-of-mathematics.md), [A5](../volumes/A5-galois-theory.md), [A15](../volumes/A15-finite-group-theory.md), [T1](../volumes/T1-elementary-number-theory.md), [D5](../volumes/D5-coding-theory.md). Cited works: 3.
- **Neil J. A. Sloane** - Volumes: [G26](../volumes/G26-convex-geometry.md), [D2](../volumes/D2-combinatorics.md), [D5](../volumes/D5-coding-theory.md). Cited works: 7.
- **Alexander Vardy** - Volumes: [D5](../volumes/D5-coding-theory.md). Cited works: 3.
- **Elwyn R. Berlekamp** - Volumes: [A4](../volumes/A4-rings.md), [D5](../volumes/D5-coding-theory.md), [D7](../volumes/D7-extremal-combinatorics.md), [D11](../volumes/D11-olympiad-combinatorics.md), [P5](../volumes/P5-information-theory.md). Cited works: 7.
- **Madhu Sudan** - Volumes: [D5](../volumes/D5-coding-theory.md), [D9](../volumes/D9-boolean-functions.md), [D14](../volumes/D14-computational-complexity.md), [P19](../volumes/P19-modern-coding-theory.md), [C7](../volumes/C7-combinatorial-optimization.md). Cited works: 10.
- **Robert J. McEliece** - Volumes: [D5](../volumes/D5-coding-theory.md), [C9](../volumes/C9-cryptography.md). Cited works: 3.
- **Venkatesan Guruswami** - Volumes: [D5](../volumes/D5-coding-theory.md), [P19](../volumes/P19-modern-coding-theory.md), [C7](../volumes/C7-combinatorial-optimization.md). Cited works: 5.
- **Vera Pless** - Volumes: [D5](../volumes/D5-coding-theory.md). Cited works: 3.
- **W. Wesley Peterson** - Volumes: [D5](../volumes/D5-coding-theory.md), [D12](../volumes/D12-algorithms.md). Cited works: 4.
- **Alexander Barg** - Volumes: [D5](../volumes/D5-coding-theory.md), [P5](../volumes/P5-information-theory.md). Cited works: 3.
- **Avi Wigderson** - Volumes: [G17](../volumes/G17-geometric-group-theory.md), [D5](../volumes/D5-coding-theory.md), [D14](../volumes/D14-computational-complexity.md), [D15](../volumes/D15-randomized-algorithms.md), [C9](../volumes/C9-cryptography.md). Cited works: 8.

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [The automorphism group of a self-dual \[72, 36, 16\] code has order at most 2](https://arxiv.org/abs/2612.10610) - Jae-Hyun Baek and Jon-Lark Kim, 2026, preprint (free). A preprint of December 2026 on the symmetries of an extremal self-dual code of length 72. It says that the existence of such a code is an open problem.
- [Comments on the recent improvements of the MRRW bounds](https://arxiv.org/abs/2609.01860) - Alexander Barg, 2026, preprint (free). A preprint that explains the improvements of August 2026 of the asymptotic upper bounds of McEliece, Rodemich, Rumsey and Welch for binary codes, and gives their history.
- [Algorithmic List Decoding of Reed-Solomon Codes up to Capacity](https://arxiv.org/abs/2609.08005) - Joshua Brakensiek, Yeyuan Chen and others, 2026, preprint (free). A preprint of September 2026 with a deterministic polynomial-time list decoder for Reed-Solomon codes of constant rate over prime fields, near the fraction 1 - R of errors.
- [Small binary codes: Table of general binary codes](https://aeb.win.tue.nl/codes/binary-1.html) - Andries E. Brouwer, 2026, web page (free). A table of the best known lower and upper bounds for the largest binary codes with even minimum distance from 4 to 16 and lengths from 6.
- [Error correction feature](https://www.qrcode.com/en/about/error_correction.html) - DENSO WAVE, 2026, web page (free), DENSO WAVE. The four levels of error correction of QR codes, with an example of 100 letters of data and 100 check letters. The year is that of access.
- [Advances in List Decoding of Polynomial Codes](https://arxiv.org/abs/2603.03841) - Mrinal Kumar and Noga Ron-Zewi, 2026, preprint (free). A survey of list decoding of codes from polynomials up to capacity. Its last section lists explicit capacity-achieving codes over a small fixed alphabet as an open problem.
- [Random Reed-Solomon codes achieve list-decoding capacity with linear-sized alphabets](https://doi.org/10.19086/aic.2025.8) - Omar Alrabiah, Zeyu Guo and others, 2025, article (free), Advances in Combinatorics. Proves that Reed-Solomon codes with random points over a field of size linear in the length have short lists up to capacity.
- [On the minimum distance, minimum weight codewords, and the dimension of projective Reed-Muller codes](https://arxiv.org/abs/2309.10196) - Sudhir R. Ghorpade and Rati Ludhani, 2024, article (free), Advances in Mathematics of Communications. [doi](https://doi.org/10.3934/amc.2023035). Section 2 states the dimension and the minimum distance of the generalized Reed-Muller codes with their history.
- [A History of Channel Coding in Aeronautical Mobile Telemetry and Deep-Space Telemetry](https://doi.org/10.3390/e26080694) - Michael Rice, 2024, article (free), Entropy. Section 3 describes the code of length 32 on the Mariner spacecraft, with its generator matrix and its decoder.
- [TM Synchronization and Channel Coding](https://public.ccsds.org/Pubs/131x0b5.pdf) - Consultative Committee for Space Data Systems, 2023, report (free), CCSDS Secretariat, National Aeronautics and Space Administration. The channel codes for telemetry from spacecraft, with convolutional codes, Reed-Solomon codes of length 255 and their concatenation.
- [A generalized adjusted min-sum decoder for 5G LDPC codes: algorithm and implementation](https://arxiv.org/abs/2310.15801) - Yuqing Ren, Hassan Harb and others, 2023, preprint (free). A decoder in hardware for the low-density parity-check codes of 5G. The introduction names the standards that use such codes, and the text describes the irregular graphs of 5G.
- [A SAT-based Resolution of Lam's Problem](https://doi.org/10.1609/aaai.v35i5.16483) - Curtis Bright, Kevin K. H. Cheung and others, 2021, article (free), Proceedings of the AAAI Conference on Artificial Intelligence. Repeats the main part of the search for a projective plane of order 10 with SAT solvers, which give certificates of nonexistence that another program can check.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/InformationTheory/Hamming.lean`, `Mathlib/FieldTheory/Finite`; linear and algebraic codes have little support and are new work in math3-lean.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `90b7cc1`, 1 January 2027, release v0.1.98. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
