# C6 Signal Processing

This page in Vietnamese: [Tiếng Việt](../vi/volumes/C6-signal-processing.md).

[Awesome Math 3.0](../README.md) / [Computation and applications](../shelves/C-computation-and-applications.md) / C6

Undergraduate, year 4. Status: released. Size: 350 pages.

## Read it

- [Read online](https://math3.tamnd.com/read/c6/) - The handbook volume on the website, chapter by chapter.
- [PDF](https://github.com/tamnd/math3-handbook/releases/latest/download/C6-signal-processing.pdf) - The handbook volume as one PDF, from the latest release.
- [EPUB](https://github.com/tamnd/math3-handbook/releases/latest/download/C6-signal-processing.epub) - The handbook volume as an e-book, from the latest release.
- [PDF in Vietnamese](https://github.com/tamnd/math3-handbook/releases/latest/download/C6-signal-processing-vi.pdf) - The Vietnamese edition as one PDF.
- [EPUB in Vietnamese](https://github.com/tamnd/math3-handbook/releases/latest/download/C6-signal-processing-vi.epub) - The Vietnamese edition as an e-book.

## Before and after

Read first: [N8 Fourier Analysis](../volumes/N8-fourier-analysis.md), [C3 Numerical Linear Algebra](../volumes/C3-numerical-linear-algebra.md), [P1 Probability](../volumes/P1-probability.md), [C4 Optimization](../volumes/C4-optimization.md).

## Why read it

Sound, images and radio are functions sampled at discrete points. This volume teaches how to sample, filter and compress them, from the sampling theorem and the fast Fourier transform to wavelets and compressed sensing.

**Milestone.** Exact recovery of sparse vectors by ℓ1 minimization when the measurement matrix has the restricted isometry property (Candès, Romberg and Tao; Donoho; 2006).

## Start here

The books that most chapters of this volume cite.

- **Discrete-time signal processing** - Alan V. Oppenheim and Ronald W. Schafer, 2010, book, Pearson. Systems, sampling, the z-transform, filter design and the fast Fourier transform; the main source of C6, Chapters 1 to 5.
- [A wavelet tour of signal processing: the sparse way](https://doi.org/10.1016/B978-0-12-374370-1.X0001-8) - Stéphane Mallat, 2009, book, Academic Press. Time-frequency analysis, frames, wavelet bases, approximation, denoising and sparse representations; the main source of C6, Chapters 6 to 9.
- [A mathematical introduction to compressive sensing](https://doi.org/10.1007/978-0-8176-4948-7) - Simon Foucart and Holger Rauhut, 2013, book, Birkhäuser. Basis pursuit, greedy methods, the restricted isometry property and random matrices; the main source of C6, Chapters 9 and 10.
- **Matrix Computations** - Gene H. Golub and Charles F. Van Loan, 2013, book, Johns Hopkins University Press. Section 1.3 treats block matrices and Section 1.5 locality of memory; Chapter 3 treats LU factorization, and Section 4.3 banded systems.
- [Ten lectures on wavelets](https://doi.org/10.1137/1.9781611970104) - Ingrid Daubechies, 1992, book, Society for Industrial and Applied Mathematics. Frames, the Balian-Low theorem and orthonormal wavelets with compact support; further reading for C6, Chapters 6 and 7.

## Chapters

### 1. Linear time-invariant systems

[Read the chapter online](https://math3.tamnd.com/read/c6/lti-systems/).

Key ideas: linear time-invariant system, unit impulse, impulse response, convolution of sequences, causal system, finite impulse response, infinite impulse response, bounded-input bounded-output stable and 6 more.

- [Extrapolation, Interpolation, and Smoothing of Stationary Time Series](https://doi.org/10.7551/mitpress/2946.001.0001) - Norbert Wiener, 1949, book, MIT Press. Circulated in 1942 as a classified memorandum. It treats the prediction and the filtering of a time series in noise with Fourier methods and statistics.
- [A wavelet tour of signal processing: the sparse way](https://doi.org/10.1016/B978-0-12-374370-1.X0001-8) - Stéphane Mallat, 2009, book, Academic Press. Time-frequency analysis, frames, wavelet bases, approximation, denoising and sparse representations; the main source of C6, Chapters 6 to 9.
- **Discrete-time signal processing** - Alan V. Oppenheim and Ronald W. Schafer, 2010, book, Pearson. Systems, sampling, the z-transform, filter design and the fast Fourier transform; the main source of C6, Chapters 1 to 5.
- [On binary sequences](https://doi.org/10.1090/s0002-9939-1961-0125026-2) - R. Turyn and J. Storer, 1961, article (free), Proceedings of the American Mathematical Society. Proves that a Barker code of odd length has length at most 13.
- [Wieferich pairs and Barker sequences, II](https://doi.org/10.1112/S1461157013000223) - Peter Borwein and Michael J. Mossinghoff, 2014, article (free), LMS Journal of Computation and Mathematics. Lists the known Barker sequences and shows that the length of a further one is a number of 34 digits or larger than 4 times 10 to the power 33.
- [Group synchronizing of binary digital systems](https://openlibrary.org/books/OL14104994M) - R. H. Barker, 1953, chapter, Communication Theory. Paper of a symposium on communication theory held in London in September 1952. The source of the Barker codes, sequences of signs with small autocorrelation.
- [An introduction to matched filters](https://doi.org/10.1109/tit.1960.1057571) - G. Turin, 1960, article, IRE Transactions on Information Theory. A tutorial paper. It defines the matched filter, shows where it arises, and treats its properties and ways to build it.
- [The circulant Hadamard conjecture](https://github.com/openai/math/blob/main/preprints/The-circulant-Hadamard-conjecture-September-23-2026/paper.pdf) - OpenAI, 2026, report (free), OpenAI. Claims that circulant Hadamard matrices exist only for the orders 1 and 4, and that Barker codes of length larger than 1 exist only for the lengths 2, 3, 4, 5, 7, 11 and 13. Not refereed.

### 2. The sampling theorem

[Read the chapter online](https://math3.tamnd.com/read/c6/sampling/).

Key ideas: folding frequency, anti-aliasing filter, oversampling, zero-order hold, uniform quantizer, quantization error, dither, sigma-delta modulation and 4 more.

- [A wavelet tour of signal processing: the sparse way](https://doi.org/10.1016/B978-0-12-374370-1.X0001-8) - Stéphane Mallat, 2009, book, Academic Press. Time-frequency analysis, frames, wavelet bases, approximation, denoising and sparse representations; the main source of C6, Chapters 6 to 9.
- **Discrete-time signal processing** - Alan V. Oppenheim and Ronald W. Schafer, 2010, book, Pearson. Systems, sampling, the z-transform, filter design and the fast Fourier transform; the main source of C6, Chapters 1 to 5.
- [On the functions which are represented by the expansions of the interpolation-theory](https://zenodo.org/records/1428702) - E. T. Whittaker, 1915, article (free), Proceedings of the Royal Society of Edinburgh. [doi](https://doi.org/10.1017/S0370164600017806). Introduces the cardinal function of a table of values at equally spaced points, the series of the sampling theorem.
- [Necessary density conditions for sampling and interpolation of certain entire functions](https://doi.org/10.1007/BF02395039) - H. J. Landau, 1967, article (free), Acta Mathematica. Lower bounds for the density of points whose samples determine, with stability, every function with a spectrum in a given set.
- [Reconstruction algorithms in irregular sampling](https://doi.org/10.1090/S0025-5718-1992-1134729-0) - Karlheinz Gröchenig, 1992, article (free), Mathematics of Computation. An iteration that finds a band-limited function from samples at uneven times, with estimates for its speed.
- [Approximating a bandlimited function using very coarsely quantized data: a family of stable sigma-delta modulators of arbitrary order](https://doi.org/10.4007/annals.2003.158.679) - Ingrid Daubechies and Ronald DeVore, 2003, article (free), Annals of Mathematics. Error bounds for sigma-delta converters of every order, with stability of the states.
- [On the transmission capacity of 'ether' and wire in electric communications](https://ufn.ru/en/articles/2006/7/g/) - V. A. Kotel'nikov, 2006, article (free), Physics-Uspekhi. [doi](https://doi.org/10.1070/PU2006v049n07ABEH006160). English translation of a paper in Russian of 1933, prepared for the First All-Union Congress on the Technical Reconstruction of Communication Facilities. Proves sampling theorems for functions with a bounded band of frequencies.
- [Spectra of quantized signals](https://doi.org/10.1002/j.1538-7305.1948.tb01340.x) - W. R. Bennett, 1948, article, Bell System Technical Journal. The spectrum of the error when a signal is rounded in magnitude and sampled in time.
- [Communication in the presence of noise](https://doi.org/10.1109/JRPROC.1949.232969) - Claude E. Shannon, 1949, article, Proceedings of the IRE. Theorem 1 is the sampling theorem, which Shannon calls common knowledge in the communication art. The paper names the Nyquist interval and derives the capacity of a channel with white noise.

### 3. The discrete Fourier transform and the FFT

[Read the chapter online](https://math3.tamnd.com/read/c6/discrete-fourier-transform/).

Key ideas: frequency bin, spectral leakage, window function, Kaiser window, mixed-radix fast Fourier transform, Bluestein's algorithm, overlap-add method, Toeplitz matrix and 4 more.

- [Accuracy and Stability of Numerical Algorithms](https://doi.org/10.1137/1.9780898718027) - Nicholas J. Higham, 2002, book, SIAM. Chapter 9 analyses Gaussian elimination with partial pivoting; Chapter 28 collects test matrices, the Hilbert matrix among them.
- **Discrete-time signal processing** - Alan V. Oppenheim and Ronald W. Schafer, 2010, book, Pearson. Systems, sampling, the z-transform, filter design and the fast Fourier transform; the main source of C6, Chapters 1 to 5.
- **Matrix Computations** - Gene H. Golub and Charles F. Van Loan, 2013, book, Johns Hopkins University Press. Section 1.3 treats block matrices and Section 1.5 locality of memory; Chapter 3 treats LU factorization, and Section 4.3 banded systems.
- [Numerical Fourier Analysis](https://doi.org/10.1007/978-3-031-35005-4) - Gerlind Plonka, Daniel Potts and others, 2023, book, Springer. A book on discrete and fast Fourier transforms, their rounding errors, and transforms for uneven samples.

### 4. Filters

[Read the chapter online](https://math3.tamnd.com/read/c6/filters/).

Key ideas: passband, low-pass filter, ideal low-pass filter, linear-phase filter, window design method, equiripple filter, alternation theorem on a compact set, wide-sense stationary sequence and 3 more.

- [Extrapolation, Interpolation, and Smoothing of Stationary Time Series](https://doi.org/10.7551/mitpress/2946.001.0001) - Norbert Wiener, 1949, book, MIT Press. Circulated in 1942 as a classified memorandum. It treats the prediction and the filtering of a time series in noise with Fourier methods and statistics.
- **Discrete-time signal processing** - Alan V. Oppenheim and Ronald W. Schafer, 2010, book, Pearson. Systems, sampling, the z-transform, filter design and the fast Fourier transform; the main source of C6, Chapters 1 to 5.
- **Matrix Computations** - Gene H. Golub and Charles F. Van Loan, 2013, book, Johns Hopkins University Press. Section 1.3 treats block matrices and Section 1.5 locality of memory; Chapter 3 treats LU factorization, and Section 4.3 banded systems.
- **Sur le calcul effectif des polynomes d'approximation de Tchebichef** - Eugène Remes, 1934, article (free), Comptes rendus hebdomadaires des séances de l'Académie des sciences. In French. The exchange algorithm that computes the polynomial of best uniform approximation by solving for a levelled error on n + 2 points and moving the points to the extremes of the error.
- [Adaptive switching circuits](https://doi.org/10.7551/mitpress/4943.003.0012) - Bernard Widrow and Marcian E. Hoff, 1960, article, 1960 IRE WESCON Convention Record. Part 4 of the record, published by the IRE in New York. The DOI is the one of the reprint in the book Neurocomputing of the MIT Press. The source of the least mean squares method.
- [Chebyshev approximation for nonrecursive digital filters with linear phase](https://doi.org/10.1109/TCT.1972.1083419) - Thomas W. Parks and James H. McClellan, 1972, article, IEEE Transactions on Circuit Theory. The design of filters with linear phase as a weighted uniform approximation, solved by an exchange method.
- [On the use of the I0-sinh window for spectrum analysis](https://doi.org/10.1109/TASSP.1980.1163349) - James F. Kaiser and Ronald W. Schafer, 1980, article, IEEE Transactions on Acoustics, Speech, and Signal Processing. The window with the Bessel function I_0 and rules for its parameter in the analysis of spectra.

### 5. The z-transform

[Read the chapter online](https://math3.tamnd.com/read/c6/z-transform/).

Key ideas: z-transform, region of convergence, transfer function, Schur-Cohn test, digital resonator, notch filter, all-pass filter, Fejér-Riesz theorem and 4 more.

- **Discrete-time signal processing** - Alan V. Oppenheim and Ronald W. Schafer, 2010, book, Pearson. Systems, sampling, the z-transform, filter design and the fast Fourier transform; the main source of C6, Chapters 1 to 5.
- [Über trigonometrische Polynome](https://doi.org/10.1515/crll.1916.146.53) - Leopold Fejér, 1916, article, Journal für die reine und angewandte Mathematik. Nonnegative trigonometric polynomials as squares of moduli, the number of factors, and sharp bounds for coefficients; the general proof is credited to F. Riesz.
- [Über ein Problem des Herrn Carathéodory](https://doi.org/10.1515/crll.1916.146.83) - Friedrich Riesz, 1916, article, Journal für die reine und angewandte Mathematik. Applies the factor of a nonnegative trigonometric polynomial to power series with a positive real part.
- [Über Potenzreihen, die im Innern des Einheitskreises beschränkt sind](https://doi.org/10.1515/crll.1917.147.205) - Issai Schur, 1917, article, Journal für die reine und angewandte Mathematik. The algorithm that takes one parameter from a bounded power series in each step; a second part appeared in volume 148.
- [Über die Anzahl der Wurzeln einer algebraischen Gleichung in einem Kreise](https://doi.org/10.1007/bf01215894) - A. Cohn, 1922, article, Mathematische Zeitschrift. The number of roots of an algebraic equation in a circle.
- **On the theory of filter amplifiers** - S. Butterworth, 1930, article, Experimental Wireless and the Wireless Engineer. The maximally flat filter as a chain of stages with quadratic factors; issue of October 1930.

### 6. Time-frequency analysis and the uncertainty principle

[Read the chapter online](https://math3.tamnd.com/read/c6/time-frequency/).

Key ideas: spectrogram, constant overlap-add, Griffin-Lim algorithm, frame of a Hilbert space, dual frame, Gabor frame, Balian-Low theorem, modified discrete cosine transform and 4 more.

- [Ten lectures on wavelets](https://doi.org/10.1137/1.9781611970104) - Ingrid Daubechies, 1992, book, Society for Industrial and Applied Mathematics. Frames, the Balian-Low theorem and orthonormal wavelets with compact support; further reading for C6, Chapters 6 and 7.
- [Foundations of time-frequency analysis](https://doi.org/10.1007/978-1-4612-0003-1) - Karlheinz Gröchenig, 2001, book, Birkhäuser. The short-time Fourier transform, Gabor frames and the Wigner distribution; further reading for C6, Chapter 6.
- [A wavelet tour of signal processing: the sparse way](https://doi.org/10.1016/B978-0-12-374370-1.X0001-8) - Stéphane Mallat, 2009, book, Academic Press. Time-frequency analysis, frames, wavelet bases, approximation, denoising and sparse representations; the main source of C6, Chapters 6 to 9.
- **Discrete-time signal processing** - Alan V. Oppenheim and Ronald W. Schafer, 2010, book, Pearson. Systems, sampling, the z-transform, filter design and the fast Fourier transform; the main source of C6, Chapters 1 to 5.
- [A class of nonharmonic Fourier series](https://doi.org/10.1090/S0002-9947-1952-0047179-6) - R. J. Duffin and A. C. Schaeffer, 1952, article (free), Transactions of the American Mathematical Society. Defines frames of a Hilbert space.
- [On the quantum correction for thermodynamic equilibrium](https://doi.org/10.1103/PhysRev.40.749) - Eugene Wigner, 1932, article, Physical Review. Defines the distribution on the phase plane that has his name.
- [Theory of communication. Part 1: The analysis of information](https://doi.org/10.1049/ji-3-2.1946.0074) - Dennis Gabor, 1946, article, Journal of the Institution of Electrical Engineers. Part III: Radio and Communication Engineering. Proposes to expand a signal in Gaussian elementary signals on a lattice of cells in the plane of time and frequency.
- [When is the Wigner quasi-probability density non-negative?](https://doi.org/10.1016/0034-4877(74)90007-X) - R. L. Hudson, 1974, article, Reports on Mathematical Physics. Proves that the Wigner distribution of a function is nonnegative only for Gaussians.
- **Un principe d'incertitude fort en théorie du signal ou en mécanique quantique** - Roger Balian, 1981, article, Comptes rendus de l'Académie des sciences. Série II. In French. States that an orthonormal basis of time-frequency atoms on a lattice of cells of area 1 has a window with an infinite spread in time or in frequency.
- [Signal estimation from modified short-time Fourier transform](https://doi.org/10.1109/TASSP.1984.1164317) - Daniel W. Griffin and Jae S. Lim, 1984, article, IEEE Transactions on Acoustics, Speech, and Signal Processing. Finds the signal whose short-time transform is nearest to a given table, and an iteration for given magnitudes.
- [Complete sets of wave packets](https://doi.org/10.1142/9789811219207_0005) - Francis E. Low, 1985, paper, A Passion for Physics: Essays in Honor of Geoffrey Chew. Finds the theorem of Balian independently.
- [Painless nonorthogonal expansions](https://doi.org/10.1063/1.527388) - Ingrid Daubechies, A. Grossmann and others, 1986, article, Journal of Mathematical Physics. Constructs tight frames of moved and modulated windows with compact support, and frames of wavelets.
- [Analysis/synthesis filter bank design based on time domain aliasing cancellation](https://doi.org/10.1109/TASSP.1986.1164954) - John P. Princen and Alan Bernard Bradley, 1986, article, IEEE Transactions on Acoustics, Speech, and Signal Processing. Cosine transforms of overlapping blocks whose aliasing terms cancel when neighboring blocks are added.
- [Heisenberg proof of the Balian-Low theorem](https://doi.org/10.1007/BF00397840) - Guy Battle, 1988, article, Letters in Mathematical Physics. Proves the theorem of Balian and Low for orthonormal bases with the operators of position and momentum.
- [Differentiation and the Balian-Low theorem](https://doi.org/10.1007/s00041-001-4016-5) - John J. Benedetto, Christopher Heil and others, 1994, article, Journal of Fourier Analysis and Applications. A survey of Gabor systems and of the Balian-Low theorem, with proofs for orthonormal bases and for exact frames.
- [Theory and applications of the notion of complex signal](https://www.rand.org/pubs/translations/T92.html) - Jean Ville, 1958, report (free), The RAND Corporation, Santa Monica. English translation of a French paper of 1948. Defines a distribution of the energy of a signal over time and frequency, and the instantaneous frequency by the complex (analytic) signal.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith). Also LieAlgebra.loopAlgebra and LieAlgebra.LoopAlgebra.twoCocycleOfBilinear (Mathlib/Algebra/Lie/Loop.lean) and LieAlgebra.Extension.ofTwoCocycle (Mathlib/Algebra/Lie/Extension.lean). Also the files Defs.lean, FundamentalTheorem.lean and NewtonIdentities.lean in Mathlib/RingTheory/MvPolynomial/Symmetric. Also SkewPolynomial with the lemmas C_mul_X_eq_monomial, monomial_zero_left and X_mul_monomial (Mathlib/Algebra/SkewPolynomial/Basic.lean). Also FreeAlgebra.lift (Mathlib/Algebra/FreeAlgebra.lean), Algebra.TensorProduct.tmul_mul_tmul (Mathlib/RingTheory/TensorProduct/Basic.lean), Matrix.aeval_self_charpoly (Mathlib/LinearAlgebra/Matrix/Charpoly/Basic.lean) and ExteriorAlgebra (Mathlib/LinearAlgebra/ExteriorAlgebra/Basic.lean).

### 7. Wavelets and multiresolution analysis

[Read the chapter online](https://math3.tamnd.com/read/c6/wavelets/).

Key ideas: Haar wavelet, wavelet, multiresolution analysis, scaling function, refinement equation, conjugate mirror filter, filter bank, fast wavelet transform and 5 more.

- [Ten lectures on wavelets](https://doi.org/10.1137/1.9781611970104) - Ingrid Daubechies, 1992, book, Society for Industrial and Applied Mathematics. Frames, the Balian-Low theorem and orthonormal wavelets with compact support; further reading for C6, Chapters 6 and 7.
- [A wavelet tour of signal processing: the sparse way](https://doi.org/10.1016/B978-0-12-374370-1.X0001-8) - Stéphane Mallat, 2009, book, Academic Press. Time-frequency analysis, frames, wavelet bases, approximation, denoising and sparse representations; the main source of C6, Chapters 6 to 9.
- [Ondelettes, analyses multirésolutions et filtres miroirs en quadrature](https://doi.org/10.1016/S0294-1449(16)30286-4) - Albert Cohen, 1990, article (free), Annales de l'Institut Henri Poincaré. Analyse non linéaire. In French. Finds which conjugate mirror filters belong to a multiresolution analysis.
- [The lifting scheme: a custom-design construction of biorthogonal wavelets](https://doi.org/10.1006/acha.1996.0015) - Wim Sweldens, 1996, article (free), Applied and Computational Harmonic Analysis. Builds biorthogonal wavelets from simple steps that are easy to undo.
- [Zur Theorie der orthogonalen Funktionensysteme](https://doi.org/10.1007/BF01456326) - Alfred Haar, 1910, article, Mathematische Annalen. In German. Haar's thesis. Its third part builds the orthonormal system of step functions on [0, 1] that now carries his name, and shows that the expansion of each continuous function in it converges uniformly.
- [Orthonormal bases of compactly supported wavelets](https://doi.org/10.1002/cpa.3160410705) - Ingrid Daubechies, 1988, article, Communications on Pure and Applied Mathematics. Constructs orthonormal wavelets with compact support and any number of vanishing moments.
- [A theory for multiresolution signal decomposition: the wavelet representation](https://doi.org/10.1109/34.192463) - Stéphane G. Mallat, 1989, article, IEEE Transactions on Pattern Analysis and Machine Intelligence. Defines multiresolution analyses, computes the coefficients with filters and a change of the sampling rate, and transforms images.
- [Biorthogonal bases of compactly supported wavelets](https://doi.org/10.1002/cpa.3160450502) - Albert Cohen, Ingrid Daubechies and others, 1992, article, Communications on Pure and Applied Mathematics. Constructs pairs of symmetric wavelets with compact support from two filter pairs.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith). Also LieAlgebra.loopAlgebra and LieAlgebra.LoopAlgebra.twoCocycleOfBilinear (Mathlib/Algebra/Lie/Loop.lean) and LieAlgebra.Extension.ofTwoCocycle (Mathlib/Algebra/Lie/Extension.lean). Also the files Defs.lean, FundamentalTheorem.lean and NewtonIdentities.lean in Mathlib/RingTheory/MvPolynomial/Symmetric. Also SkewPolynomial with the lemmas C_mul_X_eq_monomial, monomial_zero_left and X_mul_monomial (Mathlib/Algebra/SkewPolynomial/Basic.lean). Also FreeAlgebra.lift (Mathlib/Algebra/FreeAlgebra.lean), Algebra.TensorProduct.tmul_mul_tmul (Mathlib/RingTheory/TensorProduct/Basic.lean), Matrix.aeval_self_charpoly (Mathlib/LinearAlgebra/Matrix/Charpoly/Basic.lean) and ExteriorAlgebra (Mathlib/LinearAlgebra/ExteriorAlgebra/Basic.lean).

### 8. Image processing

[Read the chapter online](https://math3.tamnd.com/read/c6/image-processing/).

Key ideas: digital image, pixel, separable filter, Gaussian filter, scale space, edge detection, histogram equalization, median filter and 8 more.

- [The mathematics of computerized tomography](https://doi.org/10.1137/1.9780898719284) - Frank Natterer, 2001, book, SIAM. The Radon transform, its inversion, sampling and the algorithms; the main source of C6, Section 8.8.
- [A wavelet tour of signal processing: the sparse way](https://doi.org/10.1016/B978-0-12-374370-1.X0001-8) - Stéphane Mallat, 2009, book, Academic Press. Time-frequency analysis, frames, wavelet bases, approximation, denoising and sparse representations; the main source of C6, Chapters 6 to 9.
- [Representation of a function by its line integrals, with some radiological applications](https://doi.org/10.1063/1.1729798) - A. M. Cormack, 1963, article, Journal of Applied Physics. Recovers the density in a section from the weakening of rays along lines.
- [Three-dimensional reconstruction from radiographs and electron micrographs: application of convolutions instead of Fourier transforms](https://doi.org/10.1073/pnas.68.9.2236) - G. N. Ramachandran and A. V. Lakshminarayanan, 1971, article, Proceedings of the National Academy of Sciences. Filtered back-projection with the kernel of the ramp filter on a band.
- [Computerized transverse axial scanning (tomography): Part 1. Description of system](https://doi.org/10.1259/0007-1285-46-552-1016) - G. N. Hounsfield, 1973, article, The British Journal of Radiology. Describes the first scanner for sections of the head.
- [Discrete cosine transform](https://doi.org/10.1109/T-C.1974.223784) - N. Ahmed, T. Natarajan and others, 1974, article, IEEE Transactions on Computers. Introduces the discrete cosine transform of type II and compares it with the Karhunen-Loève transform.
- [Theory of edge detection](https://doi.org/10.1098/rspb.1980.0020) - D. Marr and E. Hildreth, 1980, article, Proceedings of the Royal Society of London. Series B. Finds edges at the zeros of the Laplacian of an image smoothed with a Gaussian.
- [A computational approach to edge detection](https://doi.org/10.1109/TPAMI.1986.4767851) - John Canny, 1986, article, IEEE Transactions on Pattern Analysis and Machine Intelligence. Edge detection by smoothing, maxima of the gradient across the edge and two thresholds.
- [On the determination of functions from their integral values along certain manifolds](https://doi.org/10.1109/TMI.1986.4307775) - Johann Radon, 1986, article, IEEE Transactions on Medical Imaging. English translation of the paper of 1917, with the inversion formula for the integrals of a function over the lines of the plane.
- [Scale-space filtering](https://doi.org/10.1016/B978-0-08-051581-6.50036-2) - Andrew P. Witkin, 1987, chapter, Readings in Computer Vision. Reprint of the paper of 1983 that follows the inflection points of a signal through all widths of a Gaussian.
- [Nonlinear total variation based noise removal algorithms](https://doi.org/10.1016/0167-2789(92)90242-F) - Leonid I. Rudin, Stanley Osher and others, 1992, article, Physica D. Removes noise by the least total variation under constraints on the noise.
- [The JPEG still picture compression standard](https://doi.org/10.1109/30.125072) - Gregory K. Wallace, 1992, article, IEEE Transactions on Consumer Electronics. Describes the JPEG standard, with the example table of steps and the order of the coefficients in the file.
- [An algorithm for total variation minimization and applications](https://doi.org/10.1023/B:JMIV.0000011325.36760.1e) - Antonin Chambolle, 2004, article, Journal of Mathematical Imaging and Vision. Solves total variation denoising by a projection onto a convex set, computed from the dual problem.
- [Fast gradient-based algorithms for constrained total variation image denoising and deblurring problems](https://doi.org/10.1109/TIP.2009.2028250) - Amir Beck and Marc Teboulle, 2009, article, IEEE Transactions on Image Processing. The accelerated projected gradient method for the dual problem of total variation denoising.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith). Also LieAlgebra.loopAlgebra and LieAlgebra.LoopAlgebra.twoCocycleOfBilinear (Mathlib/Algebra/Lie/Loop.lean) and LieAlgebra.Extension.ofTwoCocycle (Mathlib/Algebra/Lie/Extension.lean). Also the files Defs.lean, FundamentalTheorem.lean and NewtonIdentities.lean in Mathlib/RingTheory/MvPolynomial/Symmetric. Also SkewPolynomial with the lemmas C_mul_X_eq_monomial, monomial_zero_left and X_mul_monomial (Mathlib/Algebra/SkewPolynomial/Basic.lean). Also FreeAlgebra.lift (Mathlib/Algebra/FreeAlgebra.lean), Algebra.TensorProduct.tmul_mul_tmul (Mathlib/RingTheory/TensorProduct/Basic.lean), Matrix.aeval_self_charpoly (Mathlib/LinearAlgebra/Matrix/Charpoly/Basic.lean) and ExteriorAlgebra (Mathlib/LinearAlgebra/ExteriorAlgebra/Basic.lean).

### 9. Sparse representations

[Read the chapter online](https://math3.tamnd.com/read/c6/sparse-representations/).

Key ideas: sparse vector, best k-term approximation, wavelet thresholding, redundant dictionary, spark of a matrix, mutual coherence, Welch bound, orthogonal matching pursuit and 3 more.

- [A wavelet tour of signal processing: the sparse way](https://doi.org/10.1016/B978-0-12-374370-1.X0001-8) - Stéphane Mallat, 2009, book, Academic Press. Time-frequency analysis, frames, wavelet bases, approximation, denoising and sparse representations; the main source of C6, Chapters 6 to 9.
- [Sparse and redundant representations: from theory to applications in signal and image processing](https://doi.org/10.1007/978-1-4419-7011-4) - Michael Elad, 2010, book, Springer. Sparse solutions of linear systems, greedy methods and basis pursuit with their guarantees, dictionary learning, and applications to pictures.
- [A mathematical introduction to compressive sensing](https://doi.org/10.1007/978-0-8176-4948-7) - Simon Foucart and Holger Rauhut, 2013, book, Birkhäuser. Basis pursuit, greedy methods, the restricted isometry property and random matrices; the main source of C6, Chapters 9 and 10.
- [Reducibility among combinatorial problems](https://doi.org/10.1007/978-1-4684-2001-2_9) - Richard M. Karp, 1972, paper, Complexity of Computer Computations. Shows that 21 combinatorial problems, among them the chromatic number, the Hamiltonian cycle and the clique, are NP-complete, by reductions from satisfiability.
- [Lower bounds on the maximum cross correlation of signals](https://doi.org/10.1109/TIT.1974.1055219) - Lloyd R. Welch, 1974, article, IEEE Transactions on Information Theory. Proves lower bounds for the largest inner product of two vectors in a finite family of unit vectors.
- [Uncertainty principles and signal recovery](https://doi.org/10.1137/0149053) - David L. Donoho and Philip B. Stark, 1989, article, SIAM Journal on Applied Mathematics. Proves uncertainty principles for the sizes of supports, among them the inequality for finite cyclic groups, and applies them to the recovery of sparse signals.
- [Matching pursuits with time-frequency dictionaries](https://doi.org/10.1109/78.258082) - Stéphane G. Mallat and Zhifeng Zhang, 1993, article, IEEE Transactions on Signal Processing. Introduces matching pursuit, the greedy decomposition of a signal in a redundant dictionary, with dictionaries of modulated windows.
- [Orthogonal matching pursuit: recursive function approximation with applications to wavelet decomposition](https://doi.org/10.1109/ACSSC.1993.342465) - Y. C. Pati, R. Rezaiifar and others, 1993, paper, Proceedings of the 27th Asilomar Conference on Signals, Systems and Computers. Adds to matching pursuit the orthogonal projection on all chosen vectors in each step.
- [Ideal spatial adaptation by wavelet shrinkage](https://doi.org/10.1093/biomet/81.3.425) - David L. Donoho and Iain M. Johnstone, 1994, article, Biometrika. Proves that thresholding of wavelet coefficients is worse than an oracle by a logarithmic factor at most.
- [Sparse approximate solutions to linear systems](https://doi.org/10.1137/S0097539792240406) - Balas K. Natarajan, 1995, article, SIAM Journal on Computing. Proves that it is NP-hard to find the approximate solution of a linear system with the fewest nonzero entries, and studies a greedy method.
- [Regression shrinkage and selection via the lasso](https://doi.org/10.1111/j.2517-6161.1996.tb02080.x) - Robert Tibshirani, 1996, article, Journal of the Royal Statistical Society, Series B. Defines the lasso, least squares with a bound on the 1-norm of the coefficients, and shows that it sets some coefficients to zero and so selects variables.
- [Atomic decomposition by basis pursuit](https://doi.org/10.1137/S1064827596304010) - Scott Shaobing Chen, David L. Donoho and others, 1998, article, SIAM Journal on Scientific Computing. Introduces basis pursuit, the representation with the smallest 1-norm in a redundant dictionary, and computes it by linear programming.
- [Method of optimal directions for frame design](https://doi.org/10.1109/ICASSP.1999.760624) - Kjersti Engan, Sven Ole Aase and others, 1999, paper, Proceedings of the 1999 IEEE International Conference on Acoustics, Speech, and Signal Processing, volume 5. Learns a dictionary from data by alternating sparse coding and a least squares update of all columns.
- [Uncertainty principles and ideal atomic decomposition](https://doi.org/10.1109/18.959265) - David L. Donoho and Xiaoming Huo, 2001, article, IEEE Transactions on Information Theory. Proves for pairs of bases, such as spikes and sinusoids, that minimization of the 1-norm finds sufficiently sparse representations.
- [A generalized uncertainty principle and sparse representation in pairs of bases](https://doi.org/10.1109/TIT.2002.801410) - Michael Elad and Alfred M. Bruckstein, 2002, article, IEEE Transactions on Information Theory. Proves the uncertainty principle for the numbers of nonzero coefficients of a vector in two orthonormal bases, and unique sparse representations in their union.
- [Optimally sparse representation in general (nonorthogonal) dictionaries via l1 minimization](https://doi.org/10.1073/pnas.0437847100) - David L. Donoho and Michael Elad, 2003, article, Proceedings of the National Academy of Sciences of the United States of America. Defines the spark of a matrix and proves that minimization of the 1-norm finds sufficiently sparse representations in general dictionaries.
- [Sparse representations in unions of bases](https://doi.org/10.1109/TIT.2003.820031) - Rémi Gribonval and Morten Nielsen, 2003, article, IEEE Transactions on Information Theory. Gives conditions for unique sparse representations in general dictionaries and in unions of orthonormal bases.
- [Greed is good: algorithmic results for sparse approximation](https://doi.org/10.1109/TIT.2004.834793) - Joel A. Tropp, 2004, article, IEEE Transactions on Information Theory. Gives the exact recovery condition for orthogonal matching pursuit and basis pursuit, and derives a condition on the coherence from it.
- [K-SVD: an algorithm for designing overcomplete dictionaries for sparse representation](https://doi.org/10.1109/TSP.2006.881199) - Michal Aharon, Michael Elad and others, 2006, article, IEEE Transactions on Signal Processing. Learns a dictionary from data by sparse coding and an update of one column at a time with a singular value decomposition.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith). Also LieAlgebra.loopAlgebra and LieAlgebra.LoopAlgebra.twoCocycleOfBilinear (Mathlib/Algebra/Lie/Loop.lean) and LieAlgebra.Extension.ofTwoCocycle (Mathlib/Algebra/Lie/Extension.lean). Also the files Defs.lean, FundamentalTheorem.lean and NewtonIdentities.lean in Mathlib/RingTheory/MvPolynomial/Symmetric. Also SkewPolynomial with the lemmas C_mul_X_eq_monomial, monomial_zero_left and X_mul_monomial (Mathlib/Algebra/SkewPolynomial/Basic.lean). Also FreeAlgebra.lift (Mathlib/Algebra/FreeAlgebra.lean), Algebra.TensorProduct.tmul_mul_tmul (Mathlib/RingTheory/TensorProduct/Basic.lean), Matrix.aeval_self_charpoly (Mathlib/LinearAlgebra/Matrix/Charpoly/Basic.lean) and ExteriorAlgebra (Mathlib/LinearAlgebra/ExteriorAlgebra/Basic.lean).

### 10. Compressed sensing

[Read the chapter online](https://math3.tamnd.com/read/c6/compressed-sensing/).

Key ideas: compressed sensing, measurement matrix, null space property, restricted isometry constant, restricted isometry property, Prony's method, iterative hard thresholding, phase transition of sparse recovery.

- [A mathematical introduction to compressive sensing](https://doi.org/10.1007/978-0-8176-4948-7) - Simon Foucart and Holger Rauhut, 2013, book, Birkhäuser. Basis pursuit, greedy methods, the restricted isometry property and random matrices; the main source of C6, Chapters 9 and 10.
- [The restricted isometry property of subsampled Fourier matrices](https://arxiv.org/abs/1507.01768) - Ishay Haviv and Oded Regev, 2016, paper (free), Proceedings of the Twenty-Seventh Annual ACM-SIAM Symposium on Discrete Algorithms (SODA). [doi](https://doi.org/10.1137/1.9781611974331.ch22). Proves the restricted isometry property of order k for a number of random rows of the Fourier matrix of the order k (log k)^2 log N.
- **Essai expérimental et analytique sur les lois de la dilatabilité des fluides élastiques et sur celles de la force expansive de la vapeur de l'eau et de la vapeur de l'alcool, à différentes températures** - Gaspard Riche de Prony, 1795, article, Journal de l'École polytechnique. Fits a sum of exponentials to measurements at equal steps, by way of a linear recurrence. The catalogue of the Bibliothèque nationale de France lists a separate print of 53 pages.
- [Uncertainty principles and signal recovery](https://doi.org/10.1137/0149053) - David L. Donoho and Philip B. Stark, 1989, article, SIAM Journal on Applied Mathematics. Proves uncertainty principles for the sizes of supports, among them the inequality for finite cyclic groups, and applies them to the recovery of sparse signals.
- [Database-friendly random projections: Johnson-Lindenstrauss with binary coins](https://doi.org/10.1016/S0022-0000(03)00025-4) - Dimitris Achlioptas, 2003, article, Journal of Computer and System Sciences. Proves that a matrix of random signs, or of entries that are 0 with probability 2/3, gives the same bound as a Gaussian matrix in the lemma of Johnson and Lindenstrauss.
- [Decoding by linear programming](https://doi.org/10.1109/TIT.2005.858979) - Emmanuel J. Candès and Terence Tao, 2005, article, IEEE Transactions on Information Theory. Introduces the restricted isometry constants and proves exact recovery by the 1-norm from them.
- [Robust uncertainty principles: exact signal reconstruction from highly incomplete frequency information](https://doi.org/10.1109/TIT.2005.862083) - Emmanuel J. Candès, Justin Romberg and others, 2006, article, IEEE Transactions on Information Theory. Recovers sparse signals from a few random Fourier coefficients, and shows a phantom that total variation recovers from data on 22 lines.
- [Compressed sensing](https://doi.org/10.1109/TIT.2006.871582) - David L. Donoho, 2006, article, IEEE Transactions on Information Theory. Names the subject, and bounds the number of measurements that a class of compressible objects needs.
- [Sparse MRI: the application of compressed sensing for rapid MR imaging](https://doi.org/10.1002/mrm.21391) - Michael Lustig, David Donoho and others, 2007, article, Magnetic Resonance in Medicine. Reconstructs magnetic resonance images from few Fourier data with wavelets and total variation.
- [A simple proof of the restricted isometry property for random matrices](https://doi.org/10.1007/s00365-007-9003-x) - Richard Baraniuk, Mark Davenport and others, 2008, article, Constructive Approximation. Proves the restricted isometry property of random matrices from a tail bound for one vector, a net and the union bound.
- [The restricted isometry property and its implications for compressed sensing](https://doi.org/10.1016/j.crma.2008.03.014) - Emmanuel J. Candès, 2008, article, Comptes Rendus. Mathématique. Proves stable recovery by the 1-norm when the isometry constant of order 2k is less than the square root of 2 minus 1.
- [On sparse reconstruction from Fourier and Gaussian measurements](https://doi.org/10.1002/cpa.20227) - Mark Rudelson and Roman Vershynin, 2008, article, Communications on Pure and Applied Mathematics. Proves the restricted isometry property for random rows of the Fourier matrix, and gives bounds for Gaussian matrices.
- [Iterative hard thresholding for compressed sensing](https://doi.org/10.1016/j.acha.2009.04.002) - Thomas Blumensath and Mike E. Davies, 2009, article, Applied and Computational Harmonic Analysis. Bounds the error of iterative hard thresholding by the restricted isometry constant of order 3k.
- [Compressed sensing and best k-term approximation](https://doi.org/10.1090/S0894-0347-08-00610-3) - Albert Cohen, Wolfgang Dahmen and others, 2009, article, Journal of the American Mathematical Society. Compares the error of a decoder with the error of the best k-term approximation, and treats the null space property in general.
- [Observed universality of phase transitions in high-dimensional geometry, with implications for modern data analysis and signal processing](https://doi.org/10.1098/rsta.2009.0152) - David Donoho and Jared Tanner, 2009, article, Philosophical Transactions of the Royal Society A. Compares the border between success and failure for many random matrices with the one that the geometry of polytopes gives.
- [Sparse representation of a polytope and recovery of sparse signals and low-rank matrices](https://doi.org/10.1109/TIT.2013.2288639) - T. Tony Cai and Anru Zhang, 2014, article, IEEE Transactions on Information Theory. Proves recovery for isometry constants of order 2k below 1 divided by the square root of 2, and shows that the bound is sharp.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith). Also LieAlgebra.loopAlgebra and LieAlgebra.LoopAlgebra.twoCocycleOfBilinear (Mathlib/Algebra/Lie/Loop.lean) and LieAlgebra.Extension.ofTwoCocycle (Mathlib/Algebra/Lie/Extension.lean). Also the files Defs.lean, FundamentalTheorem.lean and NewtonIdentities.lean in Mathlib/RingTheory/MvPolynomial/Symmetric. Also SkewPolynomial with the lemmas C_mul_X_eq_monomial, monomial_zero_left and X_mul_monomial (Mathlib/Algebra/SkewPolynomial/Basic.lean). Also FreeAlgebra.lift (Mathlib/Algebra/FreeAlgebra.lean), Algebra.TensorProduct.tmul_mul_tmul (Mathlib/RingTheory/TensorProduct/Basic.lean), Matrix.aeval_self_charpoly (Mathlib/LinearAlgebra/Matrix/Charpoly/Basic.lean) and ExteriorAlgebra (Mathlib/LinearAlgebra/ExteriorAlgebra/Basic.lean).

## Courses

- [6.341 Discrete-Time Signal Processing](https://ocw.mit.edu/courses/6-341-discrete-time-signal-processing-fall-2005/) - MIT OpenCourseWare, Alan V. Oppenheim, Fall 2005, exams, notes, problems, solutions (free). Lecture notes on sampling rate conversion, IIR and FIR filter design, multirate systems, the DFT and FFT algorithms, spectral analysis and short-time Fourier analysis, with problem sets and exams with solutions.
- [6.003 Signals and Systems](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/) - MIT OpenCourseWare, Dennis Freeman, Fall 2011, exams, notes, problems, solutions, video (free). Video lectures and notes on discrete and continuous time systems, convolution, frequency response, the Z and Laplace transforms, Fourier series and transforms and sampling, with problem sets and exams with solutions.
- [EE261 The Fourier Transform and its Applications](https://see.stanford.edu/Course/EE261) - Stanford Engineering Everywhere, Brad G. Osgood, exams, notes, problems, solutions, video (free). Thirty video lectures by Osgood on Fourier series, the Fourier transform, distributions, sampling and the discrete Fourier transform, with a course reader and problem sets and exams with solutions.

## People

The people whose works this volume cites most, and the people chosen for it.

- [Issai Schur](https://mathshistory.st-andrews.ac.uk/Biographies/Schur/) - 1875 to 1941, Group representations and matrix theory. Founded the theory of projective representations, gave character theory a new base with Schur's lemma, and proved that a unitary change of basis makes a matrix triangular. Volumes: [A2](../volumes/A2-advanced-linear-algebra.md), [A3](../volumes/A3-groups.md), [A6](../volumes/A6-modules.md), [A8](../volumes/A8-representations-of-finite-groups.md), [A10](../volumes/A10-homological-algebra.md), [A15](../volumes/A15-finite-group-theory.md), [A17](../volumes/A17-matrix-analysis.md), [N7](../volumes/N7-functional-analysis.md) and 11 more. Cited works: 14.
- [David L. Donoho](https://mathshistory.st-andrews.ac.uk/Biographies/Donoho/) - Born 1957, Statistics and signal processing. Introduced wavelet shrinkage with Johnstone, basis pursuit with Chen and Saunders, and compressed sensing, and found phase transitions for sparse recovery with Tanner. Volumes: [N8](../volumes/N8-fourier-analysis.md), [D9](../volumes/D9-boolean-functions.md), [P7](../volumes/P7-mathematical-statistics.md), [P8](../volumes/P8-high-dimensional-probability.md), [C6](../volumes/C6-signal-processing.md). Cited works: 9.
- [Ingrid Daubechies](https://mathshistory.st-andrews.ac.uk/Biographies/Daubechies/) - Born 1954, Wavelets and signal processing. Constructed orthonormal bases of compactly supported wavelets, wrote Ten Lectures on Wavelets, and gave with Defrise and De Mol the iterative thresholding algorithm for sparse inverse problems. Volumes: [C4](../volumes/C4-optimization.md), [C6](../volumes/C6-signal-processing.md). Cited works: 6.
- **Michael Elad** - Volumes: [C6](../volumes/C6-signal-processing.md). Cited works: 4.
- **Albert Cohen** - Volumes: [C6](../volumes/C6-signal-processing.md). Cited works: 3.
- [Emmanuel J. Candès](https://candes.su.domains/) - Compressed sensing and statistics. Proved with Romberg and Tao that sparse signals can be recovered exactly from few measurements, gave the restricted isometry property, and proved with Recht that convex optimization completes low-rank matrices. Volumes: [P7](../volumes/P7-mathematical-statistics.md), [P8](../volumes/P8-high-dimensional-probability.md), [P18](../volumes/P18-distribution-free-inference.md), [C4](../volumes/C4-optimization.md), [C5](../volumes/C5-data-analysis.md), [C6](../volumes/C6-signal-processing.md). Cited works: 10.
- **Ronald DeVore** - Volumes: [P8](../volumes/P8-high-dimensional-probability.md), [C6](../volumes/C6-signal-processing.md). Cited works: 3.
- **Stéphane G. Mallat** - Volumes: [C6](../volumes/C6-signal-processing.md). Cited works: 3.
- **Alfred M. Bruckstein** - Volumes: [C6](../volumes/C6-signal-processing.md). Cited works: 2.
- **Karlheinz Gröchenig** - Volumes: [C6](../volumes/C6-signal-processing.md). Cited works: 2.
- **Ronald W. Schafer** - Volumes: [C6](../volumes/C6-signal-processing.md). Cited works: 2.
- [Terence Tao](https://www.math.ucla.edu/~tao/) - Born 1975, Harmonic analysis, partial differential equations and combinatorics. Writes textbooks and lecture notes on real analysis, measure theory and harmonic analysis that the analysis volumes cite, and works on dispersive equations and additive combinatorics. Volumes: [S20](../volumes/S20-sequences-and-series.md), [F1](../volumes/F1-proofs.md), [F4](../volumes/F4-formal-mathematics.md), [F8](../volumes/F8-model-theory.md), [F22](../volumes/F22-proof-mining.md), [F24](../volumes/F24-large-scale-formalization.md), [A2](../volumes/A2-advanced-linear-algebra.md), [A24](../volumes/A24-asymptotic-group-theory.md) and 20 more. Cited works: 29.

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith). Also LieAlgebra.loopAlgebra and LieAlgebra.LoopAlgebra.twoCocycleOfBilinear (Mathlib/Algebra/Lie/Loop.lean) and LieAlgebra.Extension.ofTwoCocycle (Mathlib/Algebra/Lie/Extension.lean). Also the files Defs.lean, FundamentalTheorem.lean and NewtonIdentities.lean in Mathlib/RingTheory/MvPolynomial/Symmetric. Also SkewPolynomial with the lemmas C_mul_X_eq_monomial, monomial_zero_left and X_mul_monomial (Mathlib/Algebra/SkewPolynomial/Basic.lean). Also FreeAlgebra.lift (Mathlib/Algebra/FreeAlgebra.lean), Algebra.TensorProduct.tmul_mul_tmul (Mathlib/RingTheory/TensorProduct/Basic.lean), Matrix.aeval_self_charpoly (Mathlib/LinearAlgebra/Matrix/Charpoly/Basic.lean) and ExteriorAlgebra (Mathlib/LinearAlgebra/ExteriorAlgebra/Basic.lean).
- [The circulant Hadamard conjecture](https://github.com/openai/math/blob/main/preprints/The-circulant-Hadamard-conjecture-September-23-2026/paper.pdf) - OpenAI, 2026, report (free), OpenAI. Claims that circulant Hadamard matrices exist only for the orders 1 and 4, and that Barker codes of length larger than 1 exist only for the lengths 2, 3, 4, 5, 7, 11 and 13. Not refereed.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/Fourier` (`ZMod.lean` for the discrete Fourier transform, `FourierTransform.lean`, `PoissonSummation.lean`, `AddCircle.lean`); no sampling theorem or wavelets.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `90b7cc1`, 1 January 2027, release v0.1.98. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
